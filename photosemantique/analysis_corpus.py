"""Bounded immutable snapshots of existing Phase 2 observations."""
# SPDX-FileCopyrightText: 2026 GNU APMG contributors
# SPDX-License-Identifier: GPL-3.0-only
import hashlib
import json
from pathlib import Path

from .inventory import _ensure_output_outside
from .review import read_observations


def fingerprint(value):
    return hashlib.sha256(json.dumps(value, ensure_ascii=False, sort_keys=True,
        separators=(',', ':'), allow_nan=False).encode('utf-8')).hexdigest()


def load(paths):
    paths = [Path(p).resolve(strict=True) for p in paths]
    if not paths or len(set(paths)) != len(paths):
        raise ValueError('Supply distinct observation files')
    before = []
    for path in paths:
        if not path.is_file() or path.stat().st_size > 25_000_000:
            raise ValueError('Invalid/oversized observation file')
        before.append(hashlib.sha256(path.read_bytes()).hexdigest())
    from jsonschema.exceptions import ValidationError
    try:
        rows = read_observations(paths)
    except ValidationError:
        raise ValueError('Observation schema validation failed') from None
    for row in rows:
        if (row['origin']=='ocr') != (row['type']=='text'):
            raise ValueError('Observation type and origin disagree')
    for path, digest in zip(paths, before):
        if hashlib.sha256(path.read_bytes()).hexdigest() != digest:
            raise ValueError('Observations changed while reading')
    return {'rows': rows, 'digest': fingerprint(rows),
            'sources': [{'path': str(p), 'sha256': h} for p, h in zip(paths, before)]}


def new_private_output(paths, output):
    output = Path(output)
    for path in paths:
        output = _ensure_output_outside(Path(path).resolve(strict=True).parent, output, 'Private output')
    if output.exists():
        raise ValueError('Output already exists; choose a new destination')
    return output


def save_new(path, value):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    # Exclusive creation also refuses symlink/hardlink destinations that already exist.
    with path.open('x', encoding='utf-8', newline='\n') as stream:
        json.dump(value, stream, ensure_ascii=False, indent=2, allow_nan=False)
        stream.write('\n')
