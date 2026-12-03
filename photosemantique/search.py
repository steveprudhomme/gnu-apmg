"""Private SQLite FTS5 search of suggested observations, with provenance."""
# SPDX-FileCopyrightText: 2026 GNU APMG contributors
# SPDX-License-Identifier: GPL-3.0-only
import argparse
from .user_text import BilingualParser, error_messages, error_text
from contextlib import closing
import json
from pathlib import Path
import re
import sqlite3

from .analysis_corpus import load, new_private_output, save_new


def build(paths, output):
    corpus = load(paths)
    output = new_private_output(paths, output)
    output.mkdir(parents=True, exist_ok=False)
    # New dedicated index; never open the inventory or review databases for writing.
    with closing(sqlite3.connect(output/'search.sqlite')) as db:
        with db:
            db.execute('CREATE TABLE metadata (key TEXT PRIMARY KEY, value TEXT NOT NULL)')
            db.executemany('INSERT INTO metadata VALUES (?,?)', [('format','1'),('corpus_digest',corpus['digest'])])
            db.execute("CREATE VIRTUAL TABLE observations USING fts5(photo_id UNINDEXED, observation_id UNINDEXED, kind UNINDEXED, status UNINDEXED, literal, tool_name UNINDEXED, tool_version UNINDEXED, model_digest UNINDEXED, tokenize='unicode61 remove_diacritics 2')")
            db.executemany('INSERT INTO observations VALUES (?,?,?,?,?,?,?,?)',
                [(r['photo_id'],r['observation_id'],r['type'],r['status'],r['literal'],
                  r['tool_name'],r['tool_version'],r['model_digest']) for r in corpus['rows']])
            db.execute("INSERT INTO observations(observations) VALUES ('integrity-check')")
    save_new(output/'sources.json', {'format':1,'corpus_digest':corpus['digest'],
        'sources':corpus['sources'],'observations':len(corpus['rows']),
        'status':'suggested only; keyword decisions are not indexed'})
    return {'observations':len(corpus['rows']),'photos':len({r['photo_id'] for r in corpus['rows']}),
            'validated_facts_indexed':0}


def query(folder, text, *, kind=None, limit=20):
    if not isinstance(text,str) or len(text)>500 or not 1<=limit<=100:
        raise ValueError('Invalid query size or limit')
    words = re.findall(r'\w+', text, flags=re.UNICODE)
    if not words or len(words)>12:
        raise ValueError('Use 1 to 12 search terms')
    if kind not in (None,'object','description','text'):
        raise ValueError('Invalid observation type')
    # Quote every term; operators, punctuation and SQL never become query syntax.
    match = ' AND '.join('"'+word.replace('"','""')+'"' for word in words)
    path = Path(folder)/'search.sqlite'
    if path.is_symlink() or not path.is_file() or not (Path(folder)/'sources.json').is_file():
        raise ValueError('Missing/linked search index')
    with closing(sqlite3.connect(path.resolve(strict=True).as_uri()+'?mode=ro',uri=True)) as db:
        db.row_factory = sqlite3.Row
        version = db.execute("SELECT value FROM metadata WHERE key='format'").fetchone()
        if version is None or version[0]!='1':
            raise ValueError('Unsupported search index')
        rows = db.execute('''SELECT photo_id,observation_id,kind,status,literal,tool_name,tool_version,model_digest,
                bm25(observations) AS rank FROM observations
                WHERE observations MATCH ? AND (? IS NULL OR kind=?)
                ORDER BY rank,photo_id,observation_id LIMIT ?''', (match,kind,kind,limit)).fetchall()
    return [dict(row) for row in rows]


def main():
    parser = BilingualParser(description="Rechercher les propositions sur cet ordinateur / Search suggestions on this computer")
    sub = parser.add_subparsers(dest='command',required=True)
    create = sub.add_parser('build')
    create.add_argument('--observations',type=Path,nargs='+',required=True)
    create.add_argument('--output',type=Path,required=True)
    find = sub.add_parser('query')
    find.add_argument('--index',type=Path,required=True)
    find.add_argument('text')
    find.add_argument('--kind',choices=('object','description','text'))
    find.add_argument('--limit',type=int,default=20)
    args = parser.parse_args()
    try:
        result = build(args.observations,args.output) if args.command=='build' else query(args.index,args.text,kind=args.kind,limit=args.limit)
        print(json.dumps(result,ensure_ascii=False,indent=2))
    except (OSError,ValueError,sqlite3.Error) as error:
        parser.exit(1,error_text(error))


if __name__ == '__main__':
    main()
