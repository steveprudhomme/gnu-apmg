"""Check DITA links; optionally validate with local OASIS DTDs and PowerShell."""
# SPDX-FileCopyrightText: 2026 GNU APMG contributors
# SPDX-License-Identifier: GPL-3.0-only
import argparse
from pathlib import Path
import shutil
import subprocess
from urllib.parse import unquote, urlparse
import xml.etree.ElementTree as ET


def inspect(source):
    source=Path(source).resolve(strict=True)
    documents={};errors=[]
    for file in sorted([*source.rglob('*.dita'),*source.rglob('*.ditamap')]):
        data=file.read_bytes()
        if len(data)>2_000_000 or b'<!ENTITY' in data.upper():
            raise ValueError('Oversized source or internal entity refused')
        if b'<!DOCTYPE' not in data.upper():raise ValueError('Missing DTD declaration')
        root=ET.fromstring(data)
        documents[file]=root
        if root.tag not in ('map','concept','task','reference'):errors.append(f'{file.name}: unsupported root')
        if not root.get('{http://www.w3.org/XML/1998/namespace}lang','').startswith(('fr','en')):
            errors.append(f'{file.name}: missing French/English language')
    if not documents:raise ValueError('No DITA sources')
    for file,root in documents.items():
        for node in root.iter():
            href=node.get('href') or node.get('conref')
            if not href or node.get('scope')=='external' or urlparse(href).scheme:continue
            location,_,fragment=href.partition('#')
            target=(file.parent/unquote(location)).resolve() if location else file
            if not target.is_relative_to(source) or not target.is_file():
                errors.append(f'{file.relative_to(source)}: missing or external target {href}')
            elif fragment and target in documents:
                ids={e.get('id') for e in documents[target].iter() if e.get('id')}
                if any(part not in ids for part in fragment.split('/')):
                    errors.append(f'{file.relative_to(source)}: missing target ID {href}')
    if errors:raise ValueError('\n'.join(errors))
    fr={p.relative_to(source/'fr-CA'):r for p,r in documents.items() if p.is_relative_to(source/'fr-CA')}
    en={p.relative_to(source/'en-CA'):r for p,r in documents.items() if p.is_relative_to(source/'en-CA')}
    if fr or en:
        if set(fr)!=set(en):raise ValueError('DITA language partners differ')
        for name in fr:
            left=[''.join(n.itertext()) for n in fr[name].iter('codeblock')]
            right=[''.join(n.itertext()) for n in en[name].iter('codeblock')]
            if left!=right:raise ValueError('DITA command examples differ: '+str(name))
    return {'files':len(documents),'links':'checked','dtd_validation':'not_run'}


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--source',type=Path,default=Path(__file__).resolve().parents[1]/'docs/dita')
    parser.add_argument('--grammars',type=Path)
    args=parser.parse_args()
    try:
        result=inspect(args.source)
        if args.grammars:
            shell=shutil.which('pwsh') or shutil.which('powershell')
            if not shell:raise ValueError('PowerShell required for DTD validation')
            script=Path(__file__).with_name('Test-Dita.ps1')
            run=subprocess.run([shell,'-NoProfile','-File',str(script),'-Source',str(args.source.resolve()),
                '-Grammars',str(args.grammars.resolve(strict=True))],capture_output=True,text=True,timeout=180)
            if run.returncode:raise ValueError(run.stderr or run.stdout)
            result['dtd_validation']='passed'
        print(result)
    except (OSError,ValueError,ET.ParseError,subprocess.TimeoutExpired) as error:
        parser.exit(1,f'Validation refusée / Validation refused: {error}\n')


if __name__=='__main__':main()
