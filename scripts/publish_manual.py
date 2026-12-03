"""Publish both DITA manuals to PDF2/FOP, HTML5, roff and GNU Info in a fresh directory."""
# SPDX-FileCopyrightText: 2026 GNU APMG contributors
# SPDX-License-Identifier: GPL-3.0-only
import argparse
from datetime import datetime, timezone
import hashlib
from html.parser import HTMLParser
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tomllib
from urllib.parse import unquote, urlparse

ROOT=Path(__file__).resolve().parents[1]
DEFAULT_CONFIG=ROOT.parent/'outils-locaux/manual-publication/toolchain.json'


class Runner:
    def __init__(self, dita_home, backend='native', distro='Ubuntu', makeinfo='makeinfo'):
        self.dita_home=Path(dita_home).resolve(strict=True)
        self.backend=backend;self.distro=distro;self.makeinfo=makeinfo

    def path(self,path):
        path=Path(path).resolve()
        if self.backend!='wsl':return str(path)
        if not re.fullmatch(r'[A-Za-z]:',path.drive):raise ValueError('WSL publication requires a local Windows drive')
        return '/mnt/'+path.drive[0].lower()+'/'+path.as_posix()[3:]

    def run(self,args,log=None,timeout=600):
        command=['wsl.exe','-d',self.distro,'--',*map(str,args)] if self.backend=='wsl' else list(map(str,args))
        run=subprocess.run(command,capture_output=True,encoding='utf-8',errors='replace',timeout=timeout)
        output=run.stdout+run.stderr
        if log:
            Path(log).parent.mkdir(parents=True,exist_ok=True)
            Path(log).write_text(output,encoding='utf-8',newline='\n')
        if run.returncode:raise ValueError(f'Publication tool failed ({run.returncode}); inspect its local log')
        return output

    def dita(self,args,log=None):
        if self.backend=='wsl' or os.name!='nt':
            command=['bash',self.path(self.dita_home/'bin/dita'),*args]
        else:
            command=[str(self.dita_home/'bin/dita.bat'),*args]
        return self.run(command,log)

    def preflight(self):
        version=self.dita(['--version']).strip()
        java=self.run(['java','-version']).strip()
        match=re.search(r'version "(\d+)',java)
        if not match or int(match.group(1))<17:raise ValueError('Java 17 or later is required')
        texinfo=self.run([self.makeinfo,'--version']).splitlines()[0]
        types=self.dita(['transtypes']).splitlines()
        if not {'pdf2','html5'}<=set(types):raise ValueError('DITA-OT PDF2 and HTML5 transformations are required')
        fop=list(self.dita_home.glob('plugins/org.dita.pdf2.fop/lib/*fop*.jar'))
        if not fop:raise ValueError('Apache FOP plug-in is missing')
        return {'dita_ot':version,'java':java.splitlines()[0],'texinfo':texinfo,
                'fop_jars':[p.name for p in fop],'backend':self.backend}


class Links(HTMLParser):
    def __init__(self):super().__init__();self.links=[];self.ids=set()
    def handle_starttag(self,tag,attrs):
        attrs=dict(attrs)
        if 'id' in attrs:self.ids.add(attrs['id'])
        for field in ('href','src'):
            if field in attrs:self.links.append((tag,attrs[field]))


def check_html(folder):
    folder=Path(folder).resolve();documents={}
    for path in folder.rglob('*.html'):
        parser=Links();parser.feed(path.read_text(encoding='utf-8'));documents[path.resolve()]=parser
    entry=folder/'index.html'
    if entry not in documents:raise ValueError('HTML5 entry point index.html is missing')
    broken=[];remote_resources=[]
    for path,parser in documents.items():
        for tag,href in parser.links:
            parsed=urlparse(href)
            if parsed.scheme or parsed.netloc:
                if tag in ('img','script','link','iframe'):remote_resources.append(href)
                continue
            target=(path.parent/unquote(parsed.path)).resolve() if parsed.path else path
            if not target.is_relative_to(folder) or not target.is_file():broken.append(href)
            elif parsed.fragment and target in documents and unquote(parsed.fragment) not in documents[target].ids:
                broken.append(href)
    if broken or remote_resources:raise ValueError(f'HTML5 is incomplete: {len(broken)} local links; {len(remote_resources)} remote resources')
    # Every topic must be reachable from the entry point; resources may be shared.
    visited=set();pending=[entry]
    while pending:
        current=pending.pop()
        if current in visited:continue
        visited.add(current)
        for _,href in documents[current].links:
            parsed=urlparse(href)
            if parsed.scheme or parsed.netloc:continue
            target=(current.parent/unquote(parsed.path)).resolve() if parsed.path else current
            if target in documents and target not in visited:pending.append(target)
    if set(documents)-visited:raise ValueError('Some HTML topics are unreachable from index.html')
    return {'entry':'index.html','pages':len(documents),'reachable_pages':len(visited),'broken_local_links':0,'remote_resources':0}


def source_hashes(folder):
    paths=sorted(p for p in Path(folder).rglob('*') if p.is_file() and p.suffix!='.md')
    def content(path):
        return path.read_text(encoding='utf-8').encode('utf-8') if path.suffix in ('.dita','.ditamap','.xml','.svg','.xsl','.ditaval') else path.read_bytes()
    return {p.relative_to(folder).as_posix():hashlib.sha256(content(p)).hexdigest() for p in paths}


def save(path,data):
    Path(path).write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')


def publish(output, runner, source=None, grammars=None):
    source=Path(source or ROOT/'docs/dita').resolve(strict=True)
    output=Path(output).resolve()
    if output.exists():raise ValueError('Use a new output directory; existing publication is preserved')
    if output==source or output.is_relative_to(source) or source.is_relative_to(output):
        raise ValueError('Output must be separate from DITA sources')
    if __package__:
        from .validate_dita import inspect
    else:
        from validate_dita import inspect
    xml=inspect(source)
    dtd={'status':'not_run','reason':'Official grammar directory or PowerShell reader unavailable'}
    if grammars and Path(grammars).is_dir() and (shutil.which('pwsh') or shutil.which('powershell')):
        check=subprocess.run([sys.executable,'-X','utf8',str(ROOT/'scripts/validate_dita.py'),
            '--source',str(source),'--grammars',str(grammars)],capture_output=True,text=True,timeout=180)
        if check.returncode:raise ValueError('Official DITA DTD validation failed')
        dtd={'status':'passed','grammar':'Official OASIS DITA 1.3 Technical Content'}
    tools=runner.preflight()
    before=source_hashes(source)
    version=tomllib.loads((ROOT/'pyproject.toml').read_text(encoding='utf-8'))['project']['version']
    output.mkdir(parents=True,exist_ok=False)
    report={'version':version,'status':'building','created_at':datetime.now(timezone.utc).isoformat(),
            'tools':tools,'xml':xml,'dtd_validation':dtd,'sources':before,'languages':{},
            'latex_used':False,'reader_checks':'Performed separately; never inferred from generation'}
    save(output/'publication.json',report)
    stage='initialization'
    try:
        if __package__:
            from .dita_text_formats import build_text_formats
        else:
            from dita_text_formats import build_text_formats
        for lang,suffix in [('fr-CA','fr'),('en-CA','en')]:
            language=output/lang;language.mkdir()
            result={};report['languages'][lang]=result
            dita_map=source/('manual.'+lang+'.ditamap')
            for kind in ('pdf','html5'):
                stage=lang+'/'+kind
                destination=language/kind;destination.mkdir()
                args=['--input='+runner.path(dita_map),'--format='+('pdf2' if kind=='pdf' else 'html5'),
                      '--output='+runner.path(destination),'--temp='+runner.path(output/'_work'/lang/kind),
                      '--processing-mode=strict']
                if kind=='pdf':
                    args.extend(['--pdf.formatter=fop','--args.output.base=gnu-apmg-manual-'+suffix,
                                 '--args.bookmark.style=EXPANDED'])
                else:args.extend(['--args.xhtml.toc=index','--nav-toc=full'])
                runner.dita(args,output/'logs'/(lang+'-'+kind+'.log'))
                if kind=='pdf':
                    target=destination/('gnu-apmg-manual-'+suffix+'.pdf')
                    if not target.is_file() or not target.read_bytes().startswith(b'%PDF-'):
                        raise ValueError('PDF2/FOP did not produce the expected PDF')
                    result[kind]={'status':'generated','path':target.relative_to(output).as_posix(),
                                  'processor':'DITA-OT PDF2 / Apache FOP'}
                else:
                    # Preserve the upstream notices for copied DITA-OT style sheets.
                    notices=ROOT/'third_party/manual-publication'
                    shutil.copyfile(notices/'DITA-OT-LICENSE',destination/'LICENSE')
                    shutil.copyfile(notices/'DITA-OT-NOTICES.txt',destination/'NOTICES.txt')
                    result[kind]={'status':'generated','path':(destination/'index.html').relative_to(output).as_posix(),
                                  'checks':check_html(destination)}
            stage=lang+'/text'
            generated=build_text_formats(source,dita_map,language,version)
            texi=Path(generated['texi']);man_pages=[Path(p) for p in generated['man_pages']]
            if not man_pages or any(not p.is_file() for p in man_pages):raise ValueError('Incomplete man output')
            result['man']={'status':'generated','path':(language/'man').relative_to(output).as_posix(),
                           'pages':len(man_pages)}
            info=language/'info'/('gnu-apmg-'+suffix+'.info')
            runner.run([runner.makeinfo,'--info','--no-split','--output='+runner.path(info),runner.path(texi)],
                output/'logs'/(lang+'-info.log'))
            if not info.is_file() or 'Node: Top' not in info.read_text(encoding='utf-8'):
                raise ValueError('GNU Info output has no Top node')
            result['info']={'status':'generated','path':info.relative_to(output).as_posix(),
                            'texinfo_intermediate':texi.relative_to(output).as_posix()}
            save(output/'publication.json',report)
        if source_hashes(source)!=before:raise ValueError('DITA sources changed during publication')
        report['status']='completed';report['completed_at']=datetime.now(timezone.utc).isoformat()
        # Record final output integrity. Logs and build temporaries remain local diagnostics.
        report['outputs']={p.relative_to(output).as_posix():hashlib.sha256(p.read_bytes()).hexdigest()
                           for lang in report['languages'] for p in (output/lang).rglob('*') if p.is_file()}
        save(output/'publication.json',report)
    except Exception as error:
        report['status']='failed';report['failed_stage']=stage;report['error_type']=type(error).__name__
        save(output/'publication.json',report)
        raise
    return report


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output',type=Path,required=True)
    parser.add_argument('--config',type=Path,default=DEFAULT_CONFIG)
    parser.add_argument('--dita-home',type=Path)
    parser.add_argument('--backend',choices=('native','wsl'))
    parser.add_argument('--wsl-distro')
    parser.add_argument('--makeinfo')
    parser.add_argument('--grammars',type=Path)
    args=parser.parse_args()
    try:
        config=json.loads(args.config.read_text(encoding='utf-8')) if args.config.is_file() else {}
        home=args.dita_home or config.get('dita_home') or os.environ.get('DITA_HOME')
        if not home:raise ValueError('Configure DITA-OT first; see the publication guide')
        runner=Runner(home,args.backend or config.get('backend','native'),
                      args.wsl_distro or config.get('wsl_distro','Ubuntu'),args.makeinfo or config.get('makeinfo','makeinfo'))
        result=publish(args.output,runner,grammars=args.grammars or config.get('grammars'))
        print(json.dumps({'status':result['status'],'languages':result['languages'],'latex_used':False},ensure_ascii=False,indent=2))
    except (OSError,ValueError,subprocess.TimeoutExpired) as error:
        parser.exit(1,'Publication refusée / Publication refused: '+str(error)+'\n')


if __name__=='__main__':main()
