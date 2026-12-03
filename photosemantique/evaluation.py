"""Explicit human references and conservative, local Phase 2 quality metrics."""
# SPDX-FileCopyrightText: 2026 GNU APMG contributors
# SPDX-License-Identifier: GPL-3.0-only
import argparse
from collections import defaultdict
import json
from pathlib import Path
import unicodedata

from .analysis_corpus import load, new_private_output, save_new


def normalize(text):
    return ' '.join(unicodedata.normalize('NFC', text).split())


def edit_distance(reference, prediction):
    if len(reference)*len(prediction) > 4_000_000:
        raise ValueError('Text too large for bounded edit-distance evaluation')
    previous = list(range(len(prediction)+1))
    for i, left in enumerate(reference, 1):
        current = [i]
        for j, right in enumerate(prediction, 1):
            current.append(min(current[-1]+1, previous[j]+1, previous[j-1]+(left != right)))
        previous = current
    return previous[-1]


def predictions(rows):
    grouped = defaultdict(list)
    for row in rows:
        grouped[row['photo_id']].append(row)
    result = {}
    for photo, items in sorted(grouped.items()):
        for origin in ('model', 'ocr'):
            runs = {(r['tool_name'], r['tool_version'], r['model_digest'], r.get('prompt_digest'),
                     r['derivative_sha256']) for r in items if r['origin'] == origin}
            if len(runs) > 1:
                raise ValueError('Multiple runs for one photo: evaluate each run separately')
        descriptions = [r['literal'] for r in items if r['type'] == 'description']
        if len(descriptions) > 1:
            raise ValueError('Multiple descriptions for one photo')
        result[photo] = {'vision_available': any(r['origin']=='model' for r in items),
            'ocr_available': any(r['type']=='text' for r in items),
            'objects': sorted({normalize(r['literal']).casefold() for r in items if r['type']=='object'}),
            'ocr_text': normalize(' '.join(r['literal'] for r in items if r['type']=='text')),
            'description': descriptions[0] if descriptions else None}
    return result


def template(paths, output):
    corpus = load(paths)
    predicted = predictions(corpus['rows'])
    data = {'format': 1, 'corpus_digest': corpus['digest'], 'sources': corpus['sources'],
        'annotation_actor': '',
        'instructions': 'Human references only. null means unannotated; [] or empty text means verified absence. Do not copy predictions as truth.',
        'photos': [{'photo_id': photo, 'objects': None, 'ocr_text': None,
                    'description_adequate': None, 'description_hallucination': None}
                   for photo in predicted]}
    output = new_private_output(paths, output)
    save_new(output, data)
    # Predictions are deliberately absent from the reference template to reduce anchoring.
    return {'photos': len(predicted), 'human_annotations': 0}


def ratio(numerator, denominator):
    return numerator/denominator if denominator else None


def evaluate(paths, references, output):
    corpus = load(paths)
    references = Path(references)
    if references.stat().st_size > 25_000_000:
        raise ValueError('Reference file too large')
    data = json.loads(references.read_text(encoding='utf-8'))
    if data.get('format') != 1 or data.get('corpus_digest') != corpus['digest']:
        raise ValueError('References do not match this observation snapshot')
    pred = predictions(corpus['rows'])
    entries = data.get('photos')
    if not isinstance(entries, list) or len(entries) != len(pred):
        raise ValueError('Reference cohort must match exactly')
    seen = set()
    counts = dict(tp=0, fp=0, fn=0, objects_evaluated=0, objects_missing_prediction=0,
                  ocr_evaluated=0, ocr_missing_prediction=0, char_errors=0, reference_chars=0,
                  word_errors=0, reference_words=0, descriptions_adequacy_rated=0,
                  descriptions_adequate=0, descriptions_hallucination_rated=0, descriptions_hallucinated=0)
    per_photo = []
    per_label = {}
    annotated = False
    for entry in entries:
        fields = {'photo_id','objects','ocr_text','description_adequate','description_hallucination'}
        if not isinstance(entry, dict) or set(entry)!=fields or entry.get('photo_id') not in pred or entry['photo_id'] in seen:
            raise ValueError('Unknown/duplicate photo reference')
        photo = entry['photo_id']; seen.add(photo); p = pred[photo]
        detail = {'photo_id': photo}
        objects = entry.get('objects')
        if objects is not None:
            annotated = True
            if not isinstance(objects, list) or len(objects)>100 or any(not isinstance(s,str) or not normalize(s) or len(s)>100 for s in objects):
                raise ValueError('Invalid object reference')
            if not p['vision_available']:
                counts['objects_missing_prediction'] += 1
            else:
                expected = {normalize(s).casefold() for s in objects}; actual = set(p['objects'])
                for label in expected | actual:
                    bucket = per_label.setdefault(label, {'tp':0,'fp':0,'fn':0})
                    bucket['tp'] += int(label in expected and label in actual)
                    bucket['fp'] += int(label not in expected)
                    bucket['fn'] += int(label not in actual)
                for key, values in (('tp', expected & actual), ('fp', actual-expected), ('fn', expected-actual)):
                    counts[key] += len(values); detail[key] = len(values)
                counts['objects_evaluated'] += 1
        text = entry.get('ocr_text')
        if text is not None:
            annotated = True
            if not isinstance(text, str) or len(text)>8000:
                raise ValueError('Invalid OCR reference')
            if not p['ocr_available']:
                counts['ocr_missing_prediction'] += 1
            else:
                ref = normalize(text); actual = p['ocr_text']
                ce = edit_distance(ref, actual); we = edit_distance(ref.split(), actual.split())
                counts['char_errors'] += ce; counts['reference_chars'] += len(ref)
                counts['word_errors'] += we; counts['reference_words'] += len(ref.split())
                counts['ocr_evaluated'] += 1
                detail.update(char_errors=ce, reference_chars=len(ref), word_errors=we, reference_words=len(ref.split()))
        for field, rated, positive in (
            ('description_adequate','descriptions_adequacy_rated','descriptions_adequate'),
            ('description_hallucination','descriptions_hallucination_rated','descriptions_hallucinated')):
            value = entry.get(field)
            if value is not None:
                annotated = True
                if type(value) is not bool or p['description'] is None:
                    raise ValueError('Description rating requires boolean and an existing description')
                counts[rated] += 1; counts[positive] += int(value)
        per_photo.append(detail)
    actor = data.get('annotation_actor')
    if annotated and (not isinstance(actor, str) or not actor.strip() or len(actor)>200):
        raise ValueError('Declare an annotation actor; this is not authentication')
    tp, fp, fn = (counts[k] for k in ('tp','fp','fn'))
    report = {'format': 1, 'corpus_digest': corpus['digest'], 'sources': corpus['sources'],
        'annotation_actor': actor, 'cohort_photos': len(pred), 'counts': counts,
        'metrics': {'object_precision': ratio(tp,tp+fp), 'object_recall': ratio(tp,tp+fn),
                    'object_f1': ratio(2*tp,2*tp+fp+fn),
                    'ocr_cer': ratio(counts['char_errors'],counts['reference_chars']),
                    'ocr_wer': ratio(counts['word_errors'],counts['reference_words']),
                    'description_adequacy_rate': ratio(counts['descriptions_adequate'],counts['descriptions_adequacy_rated']),
                    'description_hallucination_rate': ratio(counts['descriptions_hallucinated'],counts['descriptions_hallucination_rated'])},
        'human_validation_promoted': False,
        'normalization': 'NFC and collapsed whitespace; objects additionally casefold, no synonyms; OCR case-sensitive; text order is JSONL order',
        'limitations': 'Only photos represented in supplied observations. Missing predictions excluded from scores and counted separately. Empty OCR output has no observation and cannot be distinguished from failed/not-run OCR. No detection/bounding-box metric. Undefined denominators are null. CER/WER can exceed 1.',
        'models': sorted({(r['tool_name'],r['tool_version'],r['model_digest']) for r in corpus['rows']}),
        'per_label': dict(sorted(per_label.items())), 'per_photo': per_photo}
    destination = new_private_output([*paths, references], output)
    save_new(destination, report)
    return {k: report[k] for k in ('cohort_photos','counts','metrics','human_validation_promoted')}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('command', choices=('template','score'))
    parser.add_argument('--observations', type=Path, nargs='+', required=True)
    parser.add_argument('--references', type=Path)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    try:
        if args.command == 'score' and args.references is None:
            raise ValueError('--references is required for scoring')
        result = template(args.observations,args.output) if args.command=='template' else evaluate(args.observations,args.references,args.output)
        print(json.dumps(result, ensure_ascii=False, allow_nan=False))
    except (OSError, ValueError) as error:
        parser.exit(1, f'Evaluation refused: {error}\n')


if __name__ == '__main__':
    main()
