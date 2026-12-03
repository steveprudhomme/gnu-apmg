"""Export this project's validated DITA subset into reviewable LaTeX sources."""
# SPDX-FileCopyrightText: 2026 GNU APMG contributors
# SPDX-License-Identifier: GPL-3.0-only
import argparse
from pathlib import Path
import re
import tomllib
from urllib.parse import unquote, urlparse
import xml.etree.ElementTree as ET

ROOT=Path(__file__).resolve().parents[1]
ESCAPES={'\\':r'\textbackslash{}','&':r'\&','%':r'\%','$':r'\$','#':r'\#','_':r'\_',
         '{':r'\{','}':r'\}','~':r'\textasciitilde{}','^':r'\textasciicircum{}',
         '≠':r'$\ne$','→':r'$\rightarrow$'}


def tex(text):
    text=text.replace('\u00a0',' ').replace('\u202f',' ').replace('—','-').replace('–','-').replace('‑','-')
    return ''.join(ESCAPES.get(c,c) for c in text)


class Manual:
    def __init__(self, folder):
        self.folder=Path(folder).resolve(strict=True)
        self.documents={}
        for file in self.folder.rglob('*.dita'):
            data=file.read_bytes()
            if len(data)>2_000_000 or b'<!ENTITY' in data.upper():raise ValueError('Unsafe DITA source')
            self.documents[file.resolve()]=ET.fromstring(data)

    def target(self, href, current):
        location,_,fragment=href.partition('#')
        path=(current.parent/unquote(location)).resolve() if location else current
        if path not in self.documents:raise ValueError('Unknown local topic')
        root=self.documents[path]
        if fragment:
            name=fragment.split('/')[-1]
            root=next((n for n in root.iter() if n.get('id')==name),None)
            if root is None:raise ValueError('Unknown reused element')
        return path,root

    def content(self,node,current,seen=()):
        if node.get('conref'):
            marker=(str(current),node.get('conref'))
            if marker in seen:raise ValueError('Content reuse cycle')
            path,target=self.target(node.get('conref'),current)
            return self.content(target,path,(*seen,marker))
        return tex(node.text or '')+''.join(self.node(child,current,seen)+tex(child.tail or '') for child in node)

    def node(self,node,current,seen=()):
        name=node.tag
        if name=='codeblock':
            literal=''.join(node.itertext())
            if r'\end{Verbatim}' in literal:raise ValueError('Unsafe verbatim delimiter')
            return '\n\\begin{Verbatim}[breaklines=true,breakanywhere=true,fontsize=\\footnotesize,frame=single]\n'+literal+'\n\\end{Verbatim}\n'
        if name=='simpletable':
            rows=list(node)
            columns=len(rows[0])
            if columns not in (2,3,4):raise ValueError('Unsupported table width')
            width=(1/columns)-0.035
            spec=''.join('>{\\raggedright\\arraybackslash}p{'+str(width)+'\\linewidth}' for _ in range(columns))
            result='\n\\begin{longtable}{'+spec+'}\n'
            for row in rows:
                cells=[self.content(cell,current,seen) for cell in row]
                if row.tag=='sthead':cells=['\\textbf{'+c+'}' for c in cells]
                result+=' & '.join(cells)+r' \\ \hline'+'\n'
                if row.tag=='sthead':result+='\\endhead\n'
            return result+'\\end{longtable}\n'
        if name=='link':
            href=node.get('href','')
            text=self.content(node,current,seen).strip()
            if urlparse(href).scheme:return '\\href{'+tex(href)+'}{'+text+'}\\par\n'
            path,target=self.target(href,current)
            return '\\hyperref[topic-'+tex(self.documents[path].get('id'))+']{'+text+'}\\par\n'
        text=self.content(node,current,seen)
        if name in ('p','shortdesc'):return text.strip()+'\\par\n'
        if name=='codeph':return '\\texttt{'+text.strip()+'}'
        if name=='title':return '\\Needspace{6\\baselineskip}\\subsection{'+text.strip()+'}\n'
        if name=='steps':return '\n\\begin{enumerate}\n'+text+'\\end{enumerate}\n'
        if name=='step':return '\\item '+text+'\n'
        if name=='cmd':return '\\textbf{'+text.strip()+'}\\par\n'
        if name=='stepresult':return '\\begin{quote}'+text.strip()+'\\end{quote}\n'
        if name in ('taskbody','conbody','refbody','prereq','context','info','result','section','related-links','linktext'):
            return text
        raise ValueError('Unsupported DITA element: '+name)

    def export(self,map_file,version):
        map_file=Path(map_file).resolve(strict=True)
        root=ET.parse(map_file).getroot()
        language=root.get('{http://www.w3.org/XML/1998/namespace}lang','')
        if language not in ('fr-CA','en-CA'):raise ValueError('Unsupported manual language')
        french=language=='fr-CA'
        title='Manuel utilisateur' if french else 'User manual'
        subtitle='Décrire et retrouver vos photos en local' if french else 'Describe and find your photos locally'
        notice=('Préversion expérimentale. Les exemples sont fictifs. Les photos originales restent inchangées.' if french else
                'Experimental pre-release. Examples are fictional. Original photos stay unchanged.')
        pending=('La validité DITA ne prouve pas l’accessibilité du PDF. L’essai avec un débutant reste à faire.' if french else
                 'DITA validity does not prove PDF accessibility. A beginner trial remains pending.')
        words=['Photos','Propositions','Décisions humaines','Copies + XMP'] if french else ['Photos','Suggestions','Human decisions','Copies + XMP']
        diagram='\\begin{center}\n'+r'\fbox{\parbox{0.9\linewidth}{\centering '+tex('  ->  '.join(words))+'}}\n\\end{center}\n'
        preamble=r'''\documentclass[11pt,letterpaper]{article}
\usepackage[margin=22mm]{geometry}
\usepackage{fontspec}
\setmainfont{TeX Gyre Heros}
\setmonofont{Latin Modern Mono}
\usepackage{longtable,array,fvextra,xcolor}
\usepackage{titlesec,fancyhdr,hyperref,needspace}
\definecolor{navy}{HTML}{18314A}
\definecolor{teal}{HTML}{17674E}
\definecolor{blue}{HTML}{115C9D}
\hypersetup{colorlinks=true,linkcolor=blue,urlcolor=blue,pdfauthor={GNU APMG contributors}}
\titleformat{\section}{\Large\bfseries\color{navy}}{\thesection}{0.7em}{}
\titleformat{\subsection}{\large\bfseries\color{teal}}{\thesubsection}{0.7em}{}
\setlength{\parindent}{0pt}
\setlength{\parskip}{5pt}
\setlength{\headheight}{16pt}
\renewcommand{\arraystretch}{1.25}
\linespread{1.1}
\emergencystretch=3em
\pagestyle{fancy}\fancyhf{}
\fancyhead[L]{GNU APMG}\fancyhead[R]{VERSION}
\fancyfoot[C]{\thepage}
\begin{document}
'''.replace('VERSION',tex(version))
        metadata='\\hypersetup{pdftitle={GNU APMG - '+title+'},pdflang={'+language+'}}\n'
        preamble=preamble.replace('\\begin{document}',metadata+'\\begin{document}')
        body=['\\begin{titlepage}\n\\vspace*{20mm}\n{\\Huge\\bfseries\\color{navy} GNU APMG}\\par\n',
            '{\\LARGE '+title+'}\\par\n{\\large '+tex(subtitle)+'}\\par\n',
            '\\vspace{10mm}\n'+tex('Version '+version+' - 2026-12-03')+'\\par\n',
            '\\vspace{8mm}\n'+tex(notice)+'\\par\n',diagram,
            tex('Le schéma suit le parcours d’une photo : analyser, choisir, puis exporter sur des copies.' if french else
                'The diagram follows a photo: analyze, choose, then export on copies.')+'\\par\n',
            '\\vfill\n'+tex(pending)+'\\par\n\\end{titlepage}\n',
            '\\renewcommand{\\contentsname}{'+('Trouver une tâche' if french else 'Find a task')+'}\n\\tableofcontents\\clearpage\n']
        for reference in root.iter('topicref'):
            path,topic=self.target(reference.attrib['href'],map_file)
            topic_title=tex(topic.findtext('title'))
            body.append('\\Needspace{8\\baselineskip}\\section{'+topic_title+'}\\label{topic-'+tex(topic.get('id'))+'}\n')
            body.extend(self.node(n,path) for n in topic if n.tag!='title')
        raw=preamble+''.join(body)+'\n\\end{document}\n'
        lines=[];verbatim=False
        for line in raw.splitlines():
            if line.startswith('\\begin{Verbatim}'):verbatim=True
            lines.append(line if verbatim else line.rstrip())
            if line=='\\end{Verbatim}':verbatim=False
        return '\n'.join(lines)+'\n'


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output',type=Path,default=ROOT/'docs/manual/latex')
    parser.add_argument('--check',action='store_true')
    args=parser.parse_args()
    version=tomllib.loads((ROOT/'pyproject.toml').read_text(encoding='utf-8'))['project']['version']
    manual=Manual(ROOT/'docs/dita')
    for lang,suffix in [('fr-CA','fr'),('en-CA','en')]:
        rendered=manual.export(ROOT/'docs/dita'/('manual.'+lang+'.ditamap'),version)
        path=args.output/('gnu-apmg-manual-'+suffix+'.tex')
        if args.check:
            if not path.is_file() or path.read_text(encoding='utf-8')!=rendered:raise SystemExit('LaTeX désynchronisé / LaTeX out of sync: '+str(path))
        else:
            path.parent.mkdir(parents=True,exist_ok=True)
            path.write_text(rendered,encoding='utf-8')
    print('Sources LaTeX synchronisées / LaTeX sources synchronized.')


if __name__=='__main__':main()
