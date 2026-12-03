"""Check local links, paired pages and useful image descriptions without network access."""
# SPDX-FileCopyrightText: 2026 GNU APMG contributors
# SPDX-License-Identifier: GPL-3.0-only
import argparse
import json
import os
from pathlib import Path
import re
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]
INLINE = {'AGENTS.md','ROADMAP.md','CHANGELOG.md','.github/ISSUE_TEMPLATE/first_issue.md',
          '.github/pull_request_template.md'}
GENERATED = {'docs/ontology/IPTC-CATALOGUE.md','docs/ontology/GETTY-SELECTION.md'}
REDIRECTS = {'docs/tutorial/evaluation-recherche.en.md'}
PAIRS = {'docs/tutorial/evaluation-recherche.md':'docs/tutorial/evaluation-search.en.md'}
PAIRS.update({v:k for k,v in list(PAIRS.items())})


def markdown_files(root):
    result=[]
    for folder, dirs, files in os.walk(root):
        dirs[:]=[d for d in dirs if d not in {'.git','build','dist','node_modules','__pycache__'}
                 and not d.startswith(('.venv','.pytest')) and not d.endswith('.egg-info')]
        result.extend(Path(folder)/name for name in files if name.endswith('.md'))
    return sorted(result)


def stripped(text):
    return re.sub(r'^```[^\n]*\n.*?^```\s*$', '', text, flags=re.M|re.S)


def partner(path):
    if path in PAIRS:return PAIRS[path]
    if path.endswith('.en.md'):return path[:-6]+'.md'
    return path[:-3]+'.en.md'


def inspect(root=ROOT):
    root=Path(root).resolve()
    errors=[]; pages=[]; warnings=[]
    for path in markdown_files(root):
        rel=path.relative_to(root).as_posix()
        text=path.read_text(encoding='utf-8-sig')
        archive=rel.startswith('docs/archive/')
        generated=rel in GENERATED
        mode='historical' if archive else 'generated' if generated else 'redirect' if rel in REDIRECTS else 'inline' if rel in INLINE else 'paired'
        other=partner(rel) if mode=='paired' else None
        if other and not (root/other).is_file():errors.append(f'{rel}: missing translation {other}')
        prose=stripped(text)
        for image,caption,target in re.findall(r'(!?)\[([^\]]*)\]\(([^)]+)\)',prose):
            if image and not caption.strip():errors.append(f'{rel}: useful image needs an alt description')
            if not caption.strip():errors.append(f'{rel}: link needs a readable label')
            target=target.strip().split(' "',1)[0].strip('<>')
            if not target or target.startswith(('#','http:','https:','mailto:','data:','codex:')):continue
            local=unquote(target.split('#',1)[0])
            if not local:continue
            resolved=(path.parent/local).resolve()
            # Historical source documents may name old local paths: record the exception.
            if not resolved.is_file() and not resolved.is_dir() and not archive:
                errors.append(f'{rel}: broken local link {target}')
        long_sentences=0
        if not archive and not generated:
            for line in prose.splitlines():
                if not line.strip() or line.lstrip().startswith(('#','|','>')):continue
                simple=re.sub(r'`[^`]*`|https?://\S+','',line)
                simple=re.sub(r'!?\[([^\]]+)\]\([^)]+\)',r'\1',simple)
                limit=20 if re.match(r'^\s*\d+\. ',simple) else 25
                for sentence in re.split(r'(?<=[.!?])\s+',simple):
                    # Paired inline passages are counted in each language, not as one sentence.
                    for language in sentence.split(' / '):
                        if len(re.findall(r"\b[\w’'-]+\b",language))>limit:long_sentences+=1
            if long_sentences:warnings.append({'path':rel,'long_sentence_candidates':long_sentences})
        pages.append({'path':rel,'mode':mode,'partner':other,'long_sentence_candidates':long_sentences})
    checked=set()
    for page in pages:
        other=page['partner']
        if not other or not (root/other).is_file():continue
        pair=tuple(sorted((page['path'],other)))
        if pair in checked:continue
        checked.add(pair)
        def commands(path):
            text=(root/path).read_text(encoding='utf-8-sig')
            return re.findall(r'^```(?:powershell|bash|sh|python|console)\s*\n(.*?)^```',text,flags=re.M|re.S)
        if commands(pair[0])!=commands(pair[1]):errors.append(f'{pair[0]}: command examples differ from {pair[1]}')
    return {'pages':pages,'errors':errors,'warnings':warnings,
            'command_pairs_checked':len(checked),
            'limits':'Offline links only; anchors, reading level, STE vocabulary and WCAG conformity require further review.'}


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--json',action='store_true')
    args=parser.parse_args()
    result=inspect()
    if args.json:print(json.dumps(result,ensure_ascii=False,indent=2))
    else:
        print(f"Pages : {len(result['pages'])}. Erreurs / Errors: {len(result['errors'])}. Avertissements / Warnings: {len(result['warnings'])}.")
        for error in result['errors']:print(error)
        print('Phrases longues : repérage seulement. / Long sentences: screening only.')
    return int(bool(result['errors']))


if __name__=='__main__':raise SystemExit(main())
