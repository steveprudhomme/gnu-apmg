"""Record and verify the source relationship of public generated manual PDFs."""
# SPDX-FileCopyrightText: 2026 GNU APMG contributors
# SPDX-License-Identifier: GPL-3.0-only
import argparse
import hashlib
import json
from pathlib import Path
import tomllib

ROOT=Path(__file__).resolve().parents[1]


def file_hash(path):
    # Git normalizes source-text line endings. PDF integrity remains byte-exact.
    data=path.read_bytes() if path.suffix=='.pdf' else path.read_text(encoding='utf-8').encode('utf-8')
    return hashlib.sha256(data).hexdigest()


def snapshot():
    paths=[*ROOT.glob('docs/dita/**/*.dita'),*ROOT.glob('docs/dita/*.ditamap'),
           *ROOT.glob('docs/manual/latex/*.tex'),*ROOT.glob('output/pdf/*.pdf'),
           ROOT/'scripts/export_manual_tex.py']
    required=['output/pdf/gnu-apmg-manual-fr.pdf','output/pdf/gnu-apmg-manual-en.pdf']
    for name in required:
        if not (ROOT/name).read_bytes().startswith(b'%PDF-'):raise ValueError('Missing or invalid public PDF')
    files={p.relative_to(ROOT).as_posix():file_hash(p) for p in sorted(paths)}
    return {'version':tomllib.loads((ROOT/'pyproject.toml').read_text(encoding='utf-8'))['project']['version'],
            'pipeline':'DITA 1.3 -> project-subset LaTeX exporter -> XeLaTeX (shell escape disabled)',
            'pdfua_verified':False,'text_hash_normalization':'UTF-8 with LF line endings; PDF hashes use exact bytes',
            'files':files}


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write',action='store_true')
    args=parser.parse_args()
    path=ROOT/'output/pdf/manifest.json'
    data=snapshot()
    if args.write:path.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    elif json.loads(path.read_text(encoding='utf-8'))!=data:raise SystemExit('PDF désynchronisés / PDFs out of sync')
    print('Sources et PDF vérifiés / Sources and PDFs verified.')


if __name__=='__main__':main()
