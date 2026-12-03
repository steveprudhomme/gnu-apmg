"""Publication must reject incomplete outputs and preserve existing files."""
# SPDX-FileCopyrightText: 2026 GNU APMG contributors
# SPDX-License-Identifier: GPL-3.0-only
from pathlib import Path
import tempfile
import unittest
import json
from unittest.mock import patch

from scripts.publish_manual import check_html,publish


class PublicationTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory();self.addCleanup(self.tmp.cleanup)
        self.root=Path(self.tmp.name)

    def html(self,name,text):
        p=self.root/name;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(text,encoding='utf-8');return p

    def test_offline_html_checks_resources_fragments_and_reachability(self):
        self.html('index.html','<a href="topic.html#step">Topic</a>')
        self.html('topic.html','<h1 id="step">Step</h1><img src="diagram.svg">')
        with self.assertRaises(ValueError):check_html(self.root)
        self.html('diagram.svg','<svg/>')
        self.assertEqual(check_html(self.root)['reachable_pages'],2)
        self.html('hidden.html','<p>Unreachable</p>')
        with self.assertRaises(ValueError):check_html(self.root)

    def test_remote_images_are_not_an_offline_publication(self):
        self.html('index.html','<img src="https://example.invalid/private.png">')
        with self.assertRaises(ValueError):check_html(self.root)

    def test_existing_output_is_rejected_without_reading_or_writing_tools(self):
        source=self.root/'source';source.mkdir()
        output=self.root/'output';output.mkdir()
        keep=output/'keep.txt';keep.write_text('existing',encoding='utf-8')
        with self.assertRaises(ValueError):publish(output,object(),source)
        self.assertEqual(keep.read_text(encoding='utf-8'),'existing')

    def test_output_inside_sources_is_rejected(self):
        source=self.root/'source';source.mkdir()
        with self.assertRaises(ValueError):publish(source/'out',object(),source)
        self.assertFalse((source/'out').exists())

    def test_generator_failure_marks_partial_publication_as_failed(self):
        source=self.root/'source';source.mkdir()
        (source/'manual.fr-CA.ditamap').write_text('<map/>',encoding='utf-8')
        output=self.root/'output'
        class FailingRunner:
            def preflight(self):return {'synthetic':True}
            def path(self,path):return str(path)
            def dita(self,args,log):raise ValueError('synthetic generator failure')
        with patch('scripts.validate_dita.inspect',return_value={'errors':[]}):
            with self.assertRaisesRegex(ValueError,'synthetic generator failure'):
                publish(output,FailingRunner(),source)
        report=json.loads((output/'publication.json').read_text(encoding='utf-8'))
        self.assertEqual(report['status'],'failed')
        self.assertEqual(report['failed_stage'],'fr-CA/pdf')
        self.assertNotIn('completed_at',report)
