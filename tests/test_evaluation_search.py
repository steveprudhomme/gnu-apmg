"""Known synthetic metrics and read-only retrieval, without model execution."""
# SPDX-FileCopyrightText: 2026 GNU APMG contributors
# SPDX-License-Identifier: GPL-3.0-only
import importlib.util
import json
from pathlib import Path
import sqlite3
import tempfile
import unittest

from photosemantique.analysis_corpus import load
from photosemantique.evaluation import template, evaluate, edit_distance
from photosemantique.phase2 import observation
from photosemantique.search import build, query


@unittest.skipUnless(importlib.util.find_spec('jsonschema'), 'Install preparation extra')
class EvaluationSearchTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(prefix='apmg-quality-')
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.inputs = self.root/'inputs'; self.inputs.mkdir()
        self.path = self.inputs/'résultats.jsonl'
        self.manifest = {'photo_id':'sha256:'+'a'*64,'derivative_sha256':'b'*64}
        self.rows = [self.row('object','planeur'),self.row('object','arbre'),
                     self.row('description','Un planeur à l’école'),self.row('text','C-FADC')]
        self.write()
        self.references = self.root/'references'/'truth.json'
        self.report = self.root/'reports'/'score.json'
        self.index = self.root/'index'

    def row(self, kind, text, **kwargs):
        return observation(self.manifest,kind,'ocr' if kind=='text' else 'model',text,
            'PaddleOCR' if kind=='text' else 'Ollama','c'*64,tool_version='synthetic',**kwargs)

    def write(self):
        self.path.write_text(''.join(json.dumps(r,ensure_ascii=False)+'\n' for r in self.rows),encoding='utf-8')

    def truth(self, **kwargs):
        template([self.path],self.references)
        data = json.loads(self.references.read_text(encoding='utf-8'))
        data['annotation_actor'] = 'synthetic tester'
        data['photos'][0].update(kwargs)
        self.references.write_text(json.dumps(data),encoding='utf-8')

    def test_exact_metrics_known_errors_and_no_promotion(self):
        self.truth(objects=['Planeur','automobile'],ocr_text='C-FABC',
                   description_adequate=True,description_hallucination=False)
        result = evaluate([self.path],self.references,self.report)
        self.assertEqual(result['metrics']['object_precision'],0.5)
        self.assertEqual(result['metrics']['object_recall'],0.5)
        self.assertEqual(result['metrics']['object_f1'],0.5)
        self.assertAlmostEqual(result['metrics']['ocr_cer'],1/6)
        self.assertEqual(result['metrics']['ocr_wer'],1)
        self.assertEqual(result['metrics']['description_hallucination_rate'],0)
        self.assertFalse(result['human_validation_promoted'])
        full = json.loads(self.report.read_text(encoding='utf-8'))
        self.assertEqual(full['per_label']['automobile']['fn'],1)

    def test_unannotated_is_not_empty_truth(self):
        template([self.path],self.references)
        result = evaluate([self.path],self.references,self.report)
        self.assertTrue(all(value is None for value in result['metrics'].values()))
        self.assertEqual(result['counts']['ocr_evaluated'],0)
        data = json.loads(self.references.read_text(encoding='utf-8'))
        data['annotation_actor']='synthetic';data['photos'][0]['objects']=[]
        data['photos'][0]['ocr_text']=''
        self.references.write_text(json.dumps(data),encoding='utf-8')
        result = evaluate([self.path],self.references,self.root/'reports'/'empty.json')
        self.assertEqual(result['counts']['fp'],2)
        self.assertEqual(result['counts']['char_errors'],6)
        self.assertIsNone(result['metrics']['ocr_cer'])

    def test_missing_predictions_are_counted_not_scored_as_success(self):
        self.rows = [self.rows[-1]];self.write()
        self.truth(objects=['avion'])
        result = evaluate([self.path],self.references,self.report)
        self.assertEqual(result['counts']['objects_missing_prediction'],1)
        self.assertEqual(result['counts']['objects_evaluated'],0)
        self.assertIsNone(result['metrics']['object_f1'])

    def test_actor_types_cohort_and_source_changes_refused(self):
        self.truth(objects=['planeur'])
        data = json.loads(self.references.read_text(encoding='utf-8'))
        data['annotation_actor']=''
        self.references.write_text(json.dumps(data),encoding='utf-8')
        with self.assertRaises(ValueError):evaluate([self.path],self.references,self.report)
        data['annotation_actor']='tester';data['photos'][0]['description_adequate']=1
        self.references.write_text(json.dumps(data),encoding='utf-8')
        with self.assertRaises(ValueError):evaluate([self.path],self.references,self.report)
        data['photos'][0]['description_adequate']=None
        data['photos'].append(dict(data['photos'][0]))
        self.references.write_text(json.dumps(data),encoding='utf-8')
        with self.assertRaises(ValueError):evaluate([self.path],self.references,self.report)
        self.rows[0]['literal']='nouvelle proposition';self.write()
        with self.assertRaises(ValueError):evaluate([self.path],self.references,self.report)
        self.assertFalse(self.report.exists())

    def test_distinct_runs_and_inconsistent_observations_refused(self):
        self.rows.append(dict(self.rows[0],observation_id='00000000-0000-4000-8000-000000000001',model_digest='d'*64))
        self.write()
        with self.assertRaises(ValueError):template([self.path],self.references)
        self.rows=self.rows[:1];self.rows[0]['origin']='ocr';self.write()
        with self.assertRaises(ValueError):load([self.path])

    def test_edit_distance_and_cost_bound(self):
        self.assertEqual(edit_distance('avion','avoin'),2)
        self.assertEqual(edit_distance([],['a']),1)
        with self.assertRaises(ValueError):edit_distance('a'*3000,'b'*3000)

    def test_search_unicode_types_and_read_only_integrity(self):
        before = self.path.read_bytes()
        self.assertEqual(build([self.path],self.index)['observations'],4)
        index_before = (self.index/'search.sqlite').read_bytes()
        matches = query(self.index,'école')
        self.assertEqual(len(matches),1)
        self.assertEqual(len(query(self.index,'ecole')),1)
        self.assertEqual(len(query(self.index,'planeur',kind='object')),1)
        self.assertEqual(len(query(self.index,'planeur',kind='text')),0)
        self.assertTrue(all(r['status']=='suggested' for r in matches))
        self.assertEqual(matches[0]['model_digest'],'c'*64)
        self.assertEqual(query(self.index,'"; DROP TABLE observations; --'),[])
        self.assertEqual((self.index/'search.sqlite').read_bytes(),index_before)
        self.assertEqual(self.path.read_bytes(),before)

    def test_private_destinations_overwrite_and_queries_guarded(self):
        with self.assertRaises(ValueError):build([self.path],self.inputs/'private')
        (self.root/'git').mkdir();(self.root/'git'/'.git').mkdir()
        with self.assertRaises(ValueError):template([self.path],self.root/'git'/'truth.json')
        build([self.path],self.index)
        with self.assertRaises(ValueError):build([self.path],self.index)
        for text in ('','*','word '*13,'x'*501):
            with self.assertRaises(ValueError):query(self.index,text)
        with self.assertRaises(ValueError):query(self.index,'planeur',limit=0)

    def test_duplicate_rows_deduplicated_and_reorder_changes_snapshot(self):
        before=load([self.path])['digest']
        self.rows.append(dict(self.rows[0]));self.write()
        self.assertEqual(len(load([self.path])['rows']),4)
        self.rows=self.rows[:4][::-1];self.write()
        self.assertNotEqual(load([self.path])['digest'],before)


if __name__ == '__main__':
    unittest.main()
