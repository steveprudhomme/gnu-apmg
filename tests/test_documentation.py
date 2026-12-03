"""Meaningful documentation regressions: broken links, parity and TeX safety."""
# SPDX-FileCopyrightText: 2026 GNU APMG contributors
# SPDX-License-Identifier: GPL-3.0-only
from pathlib import Path
import tempfile
import unittest
import hashlib
import io
from unittest.mock import patch
from zipfile import ZipFile

from scripts.check_documentation import inspect
from scripts.export_manual_tex import tex, Manual
from scripts.validate_dita import inspect as inspect_dita
from scripts.fetch_dita_grammars import extract
from scripts.manual_artifacts import file_hash


class DocumentationTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root=Path(self.tmp.name)

    def write(self,name,text):
        path=self.root/name;path.parent.mkdir(parents=True,exist_ok=True)
        path.write_text(text,encoding='utf-8');return path

    def test_missing_translation_and_broken_image_detected(self):
        self.write('guide.md','# Guide\n\n![](missing.svg)\n')
        errors=inspect(self.root)['errors']
        self.assertTrue(any('translation' in e for e in errors))
        self.assertTrue(any('alt description' in e for e in errors))
        self.assertTrue(any('broken local link' in e for e in errors))

    def test_translated_commands_must_preserve_arguments(self):
        self.write('guide.md','# Guide\n\n```powershell\npython tool.py --safe\n```\n')
        self.write('guide.en.md','# Guide\n\n```powershell\npython tool.py --unsafe\n```\n')
        self.assertTrue(any('examples differ' in e for e in inspect(self.root)['errors']))
        self.write('guide.en.md','# Guide\n\n```powershell\npython tool.py --safe\n```\n')
        self.assertEqual(inspect(self.root)['errors'],[])

    def test_tex_special_characters_are_not_executable(self):
        escaped=tex(r'\input{private.txt} & 100%')
        self.assertNotIn(r'\input{',escaped)
        self.assertIn(r'\textbackslash{}',escaped)
        self.assertIn(r'\&',escaped)
        self.assertIn(r'\%',escaped)

    def test_dita_reference_cannot_leave_source_directory(self):
        self.write('a.dita','''<!DOCTYPE concept PUBLIC "-//OASIS//DTD DITA Concept//EN" "concept.dtd"><concept id="a" xml:lang="fr-CA"><title>Test</title><conbody><p conref="../private.dita#b"/></conbody></concept>''')
        with self.assertRaises(ValueError):inspect_dita(self.root)

    def test_verbatim_delimiter_injection_refused(self):
        self.write('a.dita','''<concept id="a"><title>Test</title><conbody><codeblock>\\end{Verbatim}</codeblock></conbody></concept>''')
        manual=Manual(self.root)
        root=manual.documents[(self.root/'a.dita').resolve()]
        with self.assertRaises(ValueError):manual.node(root.find('.//codeblock'),self.root/'a.dita')

    def test_reused_content_cycle_refused(self):
        path=self.write('a.dita','''<concept id="a"><title>Test</title><conbody><p id="loop" conref="#a/loop"/></conbody></concept>''')
        manual=Manual(self.root)
        path=path.resolve()
        with self.assertRaises(ValueError):manual.node(manual.documents[path].find('.//p'),path)

    def test_unverified_and_path_escaping_grammar_archives_refused(self):
        with self.assertRaises(ValueError):extract(b'not an official archive',self.root/'out')
        buf=io.BytesIO()
        with ZipFile(buf,'w') as z:z.writestr('../outside.txt','synthetic')
        data=buf.getvalue()
        with patch('scripts.fetch_dita_grammars.SHA256',hashlib.sha256(data).hexdigest()):
            with self.assertRaises(ValueError):extract(data,self.root/'out')
        self.assertFalse((self.root/'out').exists())
        self.assertFalse((self.root/'outside.txt').exists())

    def test_manual_source_hashes_ignore_line_endings_but_pdf_hashes_do_not(self):
        a=self.root/'a.tex';b=self.root/'b.tex'
        a.write_bytes(b'line one\r\nline two\r\n');b.write_bytes(b'line one\nline two\n')
        self.assertEqual(file_hash(a),file_hash(b))
        c=self.root/'a.pdf';d=self.root/'b.pdf'
        c.write_bytes(a.read_bytes());d.write_bytes(b.read_bytes())
        self.assertNotEqual(file_hash(c),file_hash(d))
