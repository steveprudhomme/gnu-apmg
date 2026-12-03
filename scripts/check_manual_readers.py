"""Run real local manual readers; visual PDF review remains a separate step."""
# SPDX-FileCopyrightText: 2026 GNU APMG contributors
# SPDX-License-Identifier: GPL-3.0-only
import argparse
import json
import os
from pathlib import Path
import subprocess


def run(args,cwd=None):
    result=subprocess.run(list(map(str,args)),cwd=cwd,capture_output=True,encoding='utf-8',errors='replace',timeout=120)
    if result.returncode:raise ValueError('Reader failed: '+str(args[0])+'\n'+result.stderr[-2000:])
    return result


def unix(path):
    path=Path(path).resolve()
    if not path.drive: return str(path)
    return '/mnt/'+path.drive[0].lower()+'/'+path.as_posix()[3:]


def check(root,emacs,distro):
    from pypdf import PdfReader
    root=Path(root).resolve(strict=True)
    report={'visual_review':'Separate manual review required','languages':{}}
    for language,suffix in [('fr-CA','fr'),('en-CA','en')]:
        pdf=PdfReader(root/language/'pdf'/('gnu-apmg-manual-'+suffix+'.pdf'))
        text='\n'.join(page.extract_text() or '' for page in pdf.pages)
        if 'Apache FOP' not in pdf.metadata.producer:raise ValueError('Unexpected PDF producer')
        if not pdf.outline or not all(page.extract_text() for page in pdf.pages):raise ValueError('Missing PDF navigation or text')
        needle='Réaliser un premier inventaire' if suffix=='fr' else 'Complete a first inventory'
        if needle not in text:raise ValueError('Missing accented or procedure text')
        links=[]
        for page_index,page in enumerate(pdf.pages):
            for ref in page.get('/Annots',[]):
                annotation=ref.get_object()
                dest=annotation.get('/Dest')
                if dest is None and annotation.get('/A',{}).get('/S')=='/GoTo':dest=annotation['/A']['/D']
                if dest is None:continue
                if isinstance(dest,str):dest=pdf.named_destinations[dest].dest_array
                page_ref=dest[0]
                target=next((i for i,p in enumerate(pdf.pages) if p.indirect_reference==page_ref),None)
                if target is None:raise ValueError('Unresolved internal PDF link')
                links.append({'from_page':page_index+1,'to_page':target+1})
        if not links:raise ValueError('No internal PDF link')
        pages=sorted((root/language/'man').glob('*.1'));warnings=[]
        if not pages:raise ValueError('No man pages')
        prefix=['wsl.exe','-d',distro,'--'] if distro else []
        for page in pages:
            result=run(prefix+['groff','-Tutf8','-Kutf8','-man',unix(page) if distro else str(page)])
            if not result.stdout.strip():raise ValueError('Empty man page')
            if result.stderr.strip():warnings.append({'page':page.name,'diagnostic':result.stderr.strip().split(': warning')[-1]})
            viewed=run(prefix+['env','MANPAGER=cat','PAGER=cat','LANG=C.UTF-8','man','-l',unix(page) if distro else str(page)])
            if not viewed.stdout.strip():raise ValueError('Empty man reader output')
        chosen=pages[0]
        report['languages'][language]={'pdf_pages':len(pdf.pages),'pdf_producer':pdf.metadata.producer,
            'outline_entries':len(pdf.outline),'internal_links':len(links),'sample_resolved_link':links[0],
            'procedure_text':needle,'roff_rendered':len(pages),'man_pages_opened':len(pages),
            'sample_man_page':chosen.name,'man_warnings':warnings}
    # Native Emacs may decode non-ASCII command-line paths using a legacy code page.
    repository=Path(__file__).resolve().parents[1]
    run([emacs,'--batch','-Q','-l','scripts/verify_manual_readers.el',os.path.relpath(root,repository)],cwd=repository)
    report['info_and_offline_html']=json.loads((root/'reader-checks.json').read_text(encoding='utf-8'))
    (root/'verification.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    return report


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('publication',type=Path)
    parser.add_argument('--emacs',default='emacs')
    parser.add_argument('--wsl-distro',default='')
    args=parser.parse_args()
    print(json.dumps(check(args.publication,args.emacs,args.wsl_distro),ensure_ascii=False,indent=2))


if __name__=='__main__':main()
