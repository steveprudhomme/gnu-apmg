"""Generate Texinfo source and section-1 roff manuals from the local DITA subset.

No external packages, network access, Info compiler or man reader is used.
"""
# SPDX-FileCopyrightText: 2026 GNU APMG contributors
# SPDX-License-Identifier: GPL-3.0-only
import argparse
from dataclasses import dataclass, field
from pathlib import Path
import re
from urllib.parse import unquote, urlparse
import xml.etree.ElementTree as ET


def texinfo_escape(value):
    return value.replace('@', '@@').replace('{', '@{').replace('}', '@}')


def roff_escape(value):
    """Keep source text from becoming roff requests or escape sequences."""
    value = value.replace('\\', r'\e')
    return '\n'.join((r'\&' + line if line.lstrip().startswith(('.', "'")) else line)
                     for line in value.split('\n'))


def plain(value):
    return re.sub(r'\s+', ' ', value).strip()


@dataclass
class Entry:
    key: str
    title: str
    path: Path | None = None
    topic: ET.Element | None = None
    parent: str = 'Top'
    depth: int = 1
    children: list = field(default_factory=list)


class Publication:
    def __init__(self, source, map_path):
        self.source = Path(source).resolve(strict=True)
        self.documents = {}
        self.entries = []
        self.targets = {}
        self.keys = {'Top'}
        self.map_path = self.local(Path(map_path).resolve(strict=True))
        self.map = self.read(self.map_path)
        self.title = self.map.findtext('title', 'GNU APMG')
        self.language = self.map.get('{http://www.w3.org/XML/1998/namespace}lang', 'en-CA')
        self.walk_map(self.map, self.map_path, 'Top', 1, ())

    def local(self, path):
        path = path.resolve()
        if not path.is_relative_to(self.source):
            raise ValueError('DITA target outside source: ' + str(path))
        return path

    def read(self, path):
        path = self.local(path)
        if path not in self.documents:
            data = path.read_bytes()
            if len(data) > 2_000_000 or b'<!ENTITY' in data.upper():
                raise ValueError('Unsafe DITA source')
            self.documents[path] = ET.fromstring(data)
        return self.documents[path]

    def target(self, href, current):
        if urlparse(href).scheme or href.startswith('//'):
            raise ValueError('Expected local DITA target')
        location, _, fragment = href.partition('#')
        path = self.local(current.parent / unquote(location)) if location else current
        root = self.read(path)
        node = root
        if fragment:
            parts = fragment.split('/')
            for part in parts:
                node = next((n for n in node.iter() if n.get('id') == part), None)
                if node is None:
                    raise ValueError('Unknown DITA fragment: ' + href)
        return path, node

    def unique(self, value):
        if not re.fullmatch(r'[A-Za-z][A-Za-z0-9_-]*', value):
            raise ValueError('Expected stable ASCII DITA ID: ' + value)
        if value in self.keys:
            raise ValueError('Duplicate publication node: ' + value)
        self.keys.add(value)
        return value

    def walk_map(self, root, path, parent, depth, seen):
        if path in seen:
            raise ValueError('Map cycle')
        for child in root:
            if child.tag not in ('topichead', 'topicref', 'mapref'):
                continue
            if child.get('processing-role') == 'resource-only':
                continue
            href = child.get('href')
            if href and (child.tag == 'mapref' or child.get('format') == 'ditamap'):
                nested_path, nested = self.target(href, path)
                self.walk_map(nested, nested_path, parent, depth, (*seen, path))
                continue
            if href:
                target_path, topic = self.target(href, path)
                key = self.unique(topic.attrib['id'])
                title = plain(topic.findtext('title', key))
                entry = Entry(key, title, target_path, topic, parent, depth)
                for element in topic.iter():
                    if element.get('id'):
                        fragment = element.get('id')
                        anchor = key if element is topic else key + '-' + fragment
                        self.targets[(target_path, fragment)] = anchor
                self.targets.setdefault((target_path, ''), key)
            else:
                key = self.unique('Group-' + str(len(self.entries) + 1))
                entry = Entry(key, child.get('navtitle', key), parent=parent, depth=depth)
            self.entries.append(entry)
            self.walk_map(child, path, key, depth + 1, seen)
        for entry in self.entries:
            entry.children = [e for e in self.entries if e.parent == entry.key]

    def resolve(self, node, path, seen):
        if not node.get('conref'):
            return node, path, seen
        marker = (path, node.get('conref'))
        if marker in seen:
            raise ValueError('Content reuse cycle')
        new_path, target = self.target(node.get('conref'), path)
        if target.tag != node.tag:
            raise ValueError('Content reuse type mismatch')
        return self.resolve(target, new_path, (*seen, marker))

    def render(self, node, path, mode, seen=(), anchors=False):
        original, original_path = node, path
        node, path, seen = self.resolve(node, path, seen)
        escape = texinfo_escape if mode == 'texi' else roff_escape
        tag = node.tag
        def content():
            return escape(node.text or '') + ''.join(
                self.render(c, path, mode, seen, anchors) + escape(c.tail or '') for c in node)
        prefix = ''
        if anchors and original.get('id'):
            anchor = self.targets.get((original_path, original.get('id')))
            if anchor:
                prefix = '\n@anchor{' + anchor + '}\n'
        if tag in ('xref', 'link'):
            href = node.get('href', '')
            label = plain(''.join(node.itertext()))
            if urlparse(href).scheme or node.get('scope') == 'external':
                if mode == 'texi':
                    result = '@uref{' + escape(href).replace(',', '@comma{}') + (',' + escape(label).replace(',', '@comma{}') if label else '') + '}'
                else:
                    result = escape((label + ' <' + href + '>') if label else href)
            else:
                target_path, target = self.target(href, path)
                key = self.targets.get((target_path, target.get('id', '')))
                if not key:
                    raise ValueError('Link target absent from publication map: ' + href)
                label = label or plain(target.findtext('title', target.get('id', key)))
                result = ('@ref{' + key + ',,' + escape(label).replace(',', '@comma{}') + '}' if mode == 'texi' else escape(label))
            return result + ('\n\n' if tag == 'link' else '')
        if tag == 'image':
            alt = node.find('alt')
            if alt is None or not plain(''.join(alt.itertext())):
                raise ValueError('Image needs essential alternative text')
            return '\n' + self.render(alt, path, mode, seen) + '\n'
        if tag == 'codeblock':
            text = escape(''.join(node.itertext()))
            return ('\n@example\n' + text + '\n@end example\n' if mode == 'texi'
                    else '\n.nf\n' + text + '\n.fi\n')
        if tag in ('simpletable',):
            rows = []
            for row in node:
                rows.append(' | '.join(plain(self.render(c, path, mode, seen)) for c in row))
            return '\n\n' + '\n\n'.join(rows) + '\n\n'
        if tag in ('steps', 'ol', 'ul'):
            body = content()
            if mode == 'texi':
                kind = 'itemize @bullet' if tag == 'ul' else 'enumerate'
                return '\n@' + kind + '\n' + body + '\n@end ' + kind.split()[0] + '\n'
            return '\n.RS\n' + body + '\n.RE\n'
        if tag in ('step', 'li'):
            return ('\n@item\n' if mode == 'texi' else '\n.IP \\(bu 2\n') + content() + '\n'
        if tag == 'title':
            title = plain(content())
            return ('\n@subheading ' + title + '\n' if mode == 'texi'
                    else '\n.SS "' + title.replace('"', r'\(dq') + '"\n')
        if tag in ('codeph', 'filepath', 'cmdname', 'option', 'uicontrol', 'b', 'i', 'term'):
            body = content()
            return ('@code{' + body + '}' if mode == 'texi' else body)
        if tag == 'p' and node.get('outputclass') == 'heading':
            text = plain(content())
            return ('\n@subheading ' + text + '\n' if mode == 'texi'
                    else '\n.SH \"' + text.replace('\"', r'\(dq') + '\"\n')
        if tag in ('p', 'shortdesc', 'cmd', 'stepresult', 'note', 'fig', 'desc'):
            return prefix + '\n' + content().strip() + '\n\n'
        if tag in ('taskbody', 'conbody', 'refbody', 'body', 'prereq', 'context', 'info',
                   'result', 'section', 'stentry', 'related-links', 'linktext', 'alt', 'ph', 'figgroup'):
            return prefix + content()
        raise ValueError('Unsupported DITA element: ' + tag)

    def menu(self, entries):
        if not entries:
            return ''
        return '\n@menu\n' + ''.join('* ' + e.key + ':: ' + texinfo_escape(e.title).replace('\n', ' ') + '\n' for e in entries) + '@end menu\n'

    def texinfo(self, version):
        escape = texinfo_escape
        result = ('\\input texinfo\n@documentencoding UTF-8\n@documentlanguage ' + self.language.split('-')[0]
                  + '\n@setfilename gnu-apmg.info\n@settitle ' + escape(self.title)
                  + '\n@copying\nGNU APMG ' + escape(version) + '\n@end copying\n'
                  + '@node Top\n@top ' + escape(self.title) + '\n@insertcopying\n')
        result += self.menu([e for e in self.entries if e.parent == 'Top'])
        for entry in self.entries:
            siblings = [e for e in self.entries if e.parent == entry.parent]
            i = siblings.index(entry)
            nxt = siblings[i + 1].key if i + 1 < len(siblings) else ''
            prev = siblings[i - 1].key if i else ''
            heading = ['chapter', 'section', 'subsection', 'subsubsection'][min(entry.depth, 4) - 1]
            result += f'\n@node {entry.key}, {nxt}, {prev}, {entry.parent}\n@{heading} {escape(entry.title)}\n'
            if entry.topic is not None:
                result += ''.join(self.render(n, entry.path, 'texi', anchors=True) for n in entry.topic if n.tag not in ('title', 'prolog'))
            result += self.menu(entry.children)
        return result + '\n@bye\n'

    def commands(self):
        result = []
        for entry in self.entries:
            if entry.topic is not None:
                for node in entry.topic.iter('section'):
                    if 'command' in node.get('outputclass', '').split():
                        name = node.get('id', '')
                        if not re.fullmatch(r'gnu-apmg(?:-[a-z0-9]+)*', name):
                            raise ValueError('Invalid stable man page ID: ' + name)
                        if any(n == name for n, _, _ in result):
                            raise ValueError('Duplicate command page: ' + name)
                        result.append((name, node, entry.path))
        return result


def build_text_formats(dita_root: Path, map_path: Path, output: Path, version: str) -> dict:
    """Write output/info/gnu-apmg.texi and output/man/<command>.1.

    output denotes one language directory. Resolve relative map paths from
    dita_root. All editorial text and command selection come from mapped DITA.
    Validate and render everything before writing any result.
    """
    if any(c in version for c in '\n\r\x00'):
        raise ValueError('Version must be one line')
    source = Path(dita_root).resolve(strict=True)
    map_path = Path(map_path)
    if not map_path.is_absolute():
        map_path = source / map_path
    publication = Publication(source, map_path)
    texi_text = publication.texinfo(version)
    commands = publication.commands()
    pages = []
    for name, node, path in commands:
        header = '.TH "' + name.upper() + '" "1" "" "GNU APMG ' + roff_escape(version).replace('"', r'\(dq') + '"\n'
        body = publication.render(node, path, 'man')
        others = [n + '(1)' for n, _, _ in commands if n != name]
        pages.append((name, header + '.nh\n.ad l\n' + body + '\n.SH "SEE ALSO"\n' + ', '.join(others) + '\n'))
    output = Path(output)
    texi = output / 'info' / 'gnu-apmg.texi'
    texi.parent.mkdir(parents=True, exist_ok=True)
    texi.write_text(texi_text, encoding='utf-8', newline='\n')
    man_pages = []
    for name, text in pages:
        destination = output / 'man' / (name + '.1')
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_text(text, encoding='utf-8', newline='\n')
        man_pages.append(destination)
    return {'texi': texi, 'man_pages': man_pages}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--source', type=Path, required=True)
    parser.add_argument('--map', type=Path, required=True)
    parser.add_argument('--output', type=Path, required=True)
    parser.add_argument('--version', required=True)
    args = parser.parse_args()
    result = build_text_formats(args.source, args.map, args.output, args.version)
    print(result['texi'])
    print(f"{len(result['man_pages'])} man pages")


if __name__ == '__main__':
    main()
