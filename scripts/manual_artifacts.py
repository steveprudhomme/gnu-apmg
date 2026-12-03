"""Verify public DITA-derived manuals and package a completed local publication."""
# SPDX-FileCopyrightText: 2026 GNU APMG contributors
# SPDX-License-Identifier: GPL-3.0-only
import argparse
import hashlib
import json
from pathlib import Path
import shutil
import tomllib
from zipfile import ZipFile,ZIP_DEFLATED
if __package__:
    from .publish_manual import source_hashes
else:
    from publish_manual import source_hashes

ROOT=Path(__file__).resolve().parents[1]


def file_hash(path):
    data=path.read_bytes() if path.suffix in ('.pdf','.zip') else path.read_text(encoding='utf-8').encode('utf-8')
    return hashlib.sha256(data).hexdigest()


def version():
    return tomllib.loads((ROOT/'pyproject.toml').read_text(encoding='utf-8'))['project']['version']


def package(publication):
    publication=Path(publication).resolve(strict=True)
    report=json.loads((publication/'publication.json').read_text(encoding='utf-8'))
    if report['status']!='completed' or report['version']!=version():raise ValueError('Incomplete or outdated publication')
    if report['sources']!=source_hashes(ROOT/'docs/dita'):raise ValueError('DITA sources changed after publication')
    for name,digest in report['outputs'].items():
        path=(publication/name).resolve(strict=True)
        if not path.is_relative_to(publication) or path.parts[len(publication.parts)] not in ('fr-CA','en-CA'):
            raise ValueError('Unexpected output path')
        if hashlib.sha256(path.read_bytes()).hexdigest()!=digest:raise ValueError('Changed output: '+name)
    folder=ROOT/'output/manual';folder.mkdir(exist_ok=True,parents=True)
    target=folder/('gnu-apmg-manuals-'+version()+'.zip')
    with ZipFile(target,'w',ZIP_DEFLATED) as archive:
        for name in sorted(report['outputs']):archive.write(publication/name,name)
        archive.write(publication/'publication.json','publication.json')
        archive.write(ROOT/'COPYING','COPYING')
        archive.write(ROOT/'NOTICE','NOTICE')
    for language,suffix in [('fr-CA','fr'),('en-CA','en')]:
        destination=ROOT/'output/pdf'/('gnu-apmg-manual-'+suffix+'.pdf')
        destination.parent.mkdir(exist_ok=True,parents=True)
        shutil.copyfile(publication/language/'pdf'/destination.name,destination)
    return target


def snapshot():
    paths=[p for p in (ROOT/'docs/dita').rglob('*') if p.is_file() and p.suffix!='.md']
    paths += [ROOT/'scripts'/name for name in ('publish_manual.py','dita_text_formats.py','Publish-Manual.ps1','Build-ManualPdf.ps1')]
    paths += list(ROOT.glob('output/pdf/*.pdf'))
    paths += [ROOT/'NOTICE',ROOT/'third_party/manifest.json',ROOT/'third_party/manual-publication/DITA-OT-LICENSE',ROOT/'third_party/manual-publication/DITA-OT-NOTICES.txt']
    archive=ROOT/'output/manual'/('gnu-apmg-manuals-'+version()+'.zip')
    if not archive.is_file():raise ValueError('Missing four-format manual archive')
    paths.append(archive)
    with ZipFile(archive) as bundle:
        report=json.loads(bundle.read('publication.json'))
        if report['sources']!=source_hashes(ROOT/'docs/dita') or report['version']!=version():raise ValueError('Outdated archive')
        for name,digest in report['outputs'].items():
            if hashlib.sha256(bundle.read(name)).hexdigest()!=digest:raise ValueError('Corrupted manual archive')
        for language,suffix in [('fr-CA','fr'),('en-CA','en')]:
            pdf=ROOT/'output/pdf'/('gnu-apmg-manual-'+suffix+'.pdf')
            if pdf.read_bytes()!=bundle.read(language+'/pdf/'+pdf.name):raise ValueError('PDF differs from publication')
    return {'version':version(),'pipeline':'DITA 1.3 -> DITA-OT PDF2/Apache FOP + HTML5 + roff + Texinfo/makeinfo',
            'pdfua_verified':False,'latex_used':False,
            'text_hash_normalization':'UTF-8 with LF line endings; PDF and ZIP hashes use exact bytes',
            'files':{p.relative_to(ROOT).as_posix():file_hash(p) for p in sorted(paths)}}


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write',action='store_true')
    parser.add_argument('--publication',type=Path)
    args=parser.parse_args()
    if args.publication:print(package(args.publication))
    path=ROOT/'output/pdf/manifest.json';data=snapshot()
    if args.write:path.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    elif json.loads(path.read_text(encoding='utf-8'))!=data:raise SystemExit('Manuels désynchronisés / Manuals out of sync')
    print('Sources et manuels vérifiés / Sources and manuals verified.')


if __name__=='__main__':main()
