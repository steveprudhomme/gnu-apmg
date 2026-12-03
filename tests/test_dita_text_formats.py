"""Source-level tests; no claim about man/Info reader rendering."""
# SPDX-FileCopyrightText: 2026 GNU APMG contributors
# SPDX-License-Identifier: GPL-3.0-only
import argparse
import contextlib
import importlib
import io
from pathlib import Path
import re
import tempfile
import unittest
from unittest.mock import patch
import xml.etree.ElementTree as ET

from scripts.dita_text_formats import build_text_formats, roff_escape
from photosemantique.user_text import BilingualParser

ROOT = Path(__file__).resolve().parents[1]


class TextFormatTests(unittest.TestCase):
    def fixture(self, folder, body=None):
        source = folder / 'dita'
        source.mkdir()
        (source / 'manual.ditamap').write_text('''<map xml:lang="en-CA"><title>A @{manual}</title>
<topichead navtitle="Learn"><topicref href="one.dita"/><topicref href="two.dita"/></topichead></map>''', encoding='utf-8')
        (source / 'one.dita').write_text('''<reference id="one"><title>One</title><refbody>
<section id="gnu-apmg-scan" outputclass="command"><title>scan</title>
<p>Syntax @{x} and @bye.</p><codeblock>.SH INJECTED
'apostrophe
\\bad
@node Fake
{braces}</codeblock><p>   .dot</p><p>'quote</p>
<p conref="two.dita#two/reuse"/><p><xref href="two.dita#two/reuse">Read, reuse</xref></p>
<p><xref href="https://example.test/a,b">Outside</xref></p>
<fig><title>Example</title><image href="picture.svg"><alt>Essential image description</alt></image>
<p>The image has three stages.</p></fig></section></refbody></reference>''', encoding='utf-8')
        (source / 'two.dita').write_text(body or '''<concept id="two"><title>Two</title><conbody>
<p id="reuse">Shared text <codeph>Save / Enregistrer</codeph>.</p></conbody></concept>''', encoding='utf-8')
        return source

    def test_hierarchy_links_escapes_and_plain_image(self):
        with tempfile.TemporaryDirectory() as d:
            folder = Path(d); source = self.fixture(folder)
            result = build_text_formats(source, Path('manual.ditamap'), folder/'out', '0.4.0a1')
            text = result['texi'].read_text(encoding='utf-8')
            self.assertIn('@node Top', text)
            self.assertIn('* Group-1:: Learn', text)
            self.assertIn('@node one, two, , Group-1', text)
            self.assertIn('@node two, , one, Group-1', text)
            self.assertIn('@anchor{two-reuse}', text)
            self.assertIn('@ref{two-reuse,,Read@comma{} reuse}', text)
            self.assertIn('@uref{https://example.test/a@comma{}b,Outside}', text)
            self.assertIn('@@@{manual@}', text)
            self.assertIn('@@node Fake', text)
            self.assertIn('Shared text @code{Save / Enregistrer}', text)
            self.assertIn('Essential image description', text)
            self.assertIn('The image has three stages.', text)
            self.assertEqual([p.name for p in result['man_pages']], ['gnu-apmg-scan.1'])
            man = result['man_pages'][0].read_text(encoding='utf-8')
            self.assertIn('\n.nh\n.ad l\n', man)
            self.assertIn(r'\&.SH INJECTED', man)
            self.assertIn(r"\&'apostrophe", man)
            self.assertIn(r'\ebad', man)
            self.assertNotIn('\n.SH INJECTED', man)
            self.assertIn('Essential image description', man)
            self.assertIn('Shared text Save / Enregistrer', man)
            self.assertFalse(list((folder/'out').rglob('*.info')))

    def test_reused_figure_keeps_essential_text_and_type(self):
        with tempfile.TemporaryDirectory() as d:
            folder=Path(d);source=self.fixture(folder)
            first=source/'one.dita'
            first.write_text(first.read_text(encoding='utf-8').replace(
                '<p conref="two.dita#two/reuse"/>',
                '<p conref="two.dita#two/reuse"/><fig conref="two.dita#two/shared-figure"/>'),encoding='utf-8')
            second=source/'two.dita'
            second.write_text(second.read_text(encoding='utf-8').replace('</conbody>',
                '<fig id="shared-figure"><title>Shared workflow</title><image href="picture.svg">'
                '<alt>Shared figure alternative</alt></image><p>Shared essential description.</p></fig></conbody>'),encoding='utf-8')
            result=build_text_formats(source,Path('manual.ditamap'),folder/'out','test')
            texi=result['texi'].read_text(encoding='utf-8')
            self.assertEqual(texi.count('Shared essential description.'),2)
            self.assertIn('Shared figure alternative',result['man_pages'][0].read_text(encoding='utf-8'))

    def test_review_labels_match_actual_interface(self):
        template=(ROOT/'photosemantique/templates/review.html').read_text(encoding='utf-8')
        labels=('Valider ces mots-clés / Confirm these keywords',
                'Rejeter la proposition / Reject the suggestion',
                'Exporter mes décisions / Export my decisions')
        for lang in ('fr-CA','en-CA'):
            topic=ET.parse(ROOT/'docs/dita'/lang/'review.dita').getroot()
            text=' '.join(topic.itertext())
            for label in labels:
                self.assertIn(label,template)
                self.assertIn(label,text)

    def test_powershell_parameters_match_documentation(self):
        for lang in ('fr-CA','en-CA'):
            doc=ET.parse(ROOT/'docs/dita'/lang/'commands.dita').getroot()
            for section in doc.findall(".//section[@outputclass='command']"):
                title=section.findtext('title')
                if not title.startswith('& '):continue
                script=ROOT/'scripts'/title.removeprefix('& .\\scripts\\')
                self.assertTrue(script.is_file(),title)
                source=script.read_text(encoding='utf-8-sig')
                # The public wrappers put their parameter block before this assignment.
                declaration=source.split("$ErrorActionPreference",1)[0]
                parameters=set(re.findall(r'\]\s*\$([A-Za-z]+)',declaration))
                documented={e.text.lstrip('-') for e in section.findall('.//strow/stentry/codeph')}
                self.assertEqual(documented,parameters,title)

    def test_roff_line_guards(self):
        self.assertEqual(roff_escape(".a\n'b\n\\c"), "\\&.a\n\\&'b\n\\ec")
        self.assertTrue(roff_escape('  .request').startswith(r'\&'))

    def test_conref_cycle_and_type_mismatch(self):
        bodies = [
            '<concept id="two"><title>Two</title><conbody><p id="reuse" conref="#two/reuse"/></conbody></concept>',
            '<concept id="two"><title>Two</title><conbody><section id="reuse"/></conbody></concept>',
        ]
        for body in bodies:
            with self.subTest(body=body), tempfile.TemporaryDirectory() as d:
                source = self.fixture(Path(d), body)
                with self.assertRaises(ValueError):
                    build_text_formats(source, Path('manual.ditamap'), Path(d)/'out', 'test')
                self.assertFalse((Path(d)/'out').exists())

    def test_missing_alt_unknown_element_and_unsafe_source(self):
        for old, new in [('<alt>Essential image description</alt>', ''),
                         ('<p>Syntax', '<unsupported>Syntax'),
                         ('</p><codeblock>', '</unsupported><codeblock>')]:
            if old.startswith('</p>'):continue
            with self.subTest(old=old), tempfile.TemporaryDirectory() as d:
                source = self.fixture(Path(d)); file = source/'one.dita'
                text = file.read_text(encoding='utf-8').replace(old,new)
                if new.startswith('<unsupported>'):text=text.replace('</p><codeblock>','</unsupported><codeblock>',1)
                file.write_text(text,encoding='utf-8')
                with self.assertRaises(ValueError):build_text_formats(source,Path('manual.ditamap'),Path(d)/'out','test')
        with tempfile.TemporaryDirectory() as d:
            source = self.fixture(Path(d))
            (source/'one.dita').write_text('<!DOCTYPE reference [<!ENTITY x "x">]><reference/>',encoding='utf-8')
            with self.assertRaises(ValueError):build_text_formats(source,Path('manual.ditamap'),Path(d)/'out','test')

    def test_powershell_defaults_are_values_not_declaration_attributes(self):
        for lang in ('fr-CA','en-CA'):
            doc=ET.parse(ROOT/'docs/dita'/lang/'commands.dita').getroot()
            for section in doc.findall(".//section[@outputclass='command']"):
                title=section.findtext('title','')
                if not title.startswith('& '):continue
                table=section.find('simpletable')
                self.assertEqual(table.get('relcolwidth'),'2* 3*',title)
                script=ROOT/'scripts'/title.rsplit('\\',1)[-1]
                header=script.read_text(encoding='utf-8-sig').split('$ErrorActionPreference',1)[0]
                mandatory=set(re.findall(r'Mandatory=\$true\)\](?:\[[^\]]+\])*\$([A-Za-z]+)',header))
                defaults=dict(re.findall(r"\]\s*\$([A-Za-z]+)\s*=\s*('[^']*'|[0-9]+)",header))
                for row in table.findall('strow'):
                    name=row.findtext('stentry/codeph').lstrip('-')
                    description=''.join(row[1].itertext())
                    self.assertNotRegex(description,r'\$|ValidateSet|Mandatory=|\]\[',title)
                    self.assertNotRegex(description,r"'[^']+','",title)
                    if name in mandatory:
                        self.assertNotRegex(description,r'(?i)défaut|default',name)
                    value=defaults.get(name)
                    if value and value!="''":
                        self.assertIn(value.strip("'"),description,title+' '+name)
                if script.name=='Invoke-AnalysisTools.ps1':
                    action=table.find("strow/stentry/codeph[.='-Action']")
                    self.assertIsNotNone(action)
                    for value in ('PrepareEvaluation','EvaluationPage','Score','BuildSearch','Search'):
                        self.assertIn(value,''.join(table.itertext()))

    def test_map_path_containment(self):
        with tempfile.TemporaryDirectory() as d:
            source = self.fixture(Path(d))
            (Path(d)/'outside.dita').write_text('<concept id="outside"/>',encoding='utf-8')
            path=source/'manual.ditamap';path.write_text('<map><topicref href="../outside.dita"/></map>',encoding='utf-8')
            with self.assertRaises(ValueError):build_text_formats(source,path,Path(d)/'out','test')

    def test_real_bilingual_maps_and_command_ids(self):
        ids=[]
        for language in ('fr-CA','en-CA'):
            with tempfile.TemporaryDirectory() as d:
                result=build_text_formats(ROOT/'docs/dita',Path('manual.'+language+'.ditamap'),Path(d), '0.4.0a1')
                names={p.name for p in result['man_pages']}
                ids.append(names)
                self.assertIn('gnu-apmg.1',names)
                self.assertIn('gnu-apmg-phase2-prepare.1',names)
                self.assertIn('gnu-apmg-digikam-lab-compare.1',names)
                self.assertIn('gnu-apmg-build-manual.1',names)
                self.assertEqual(len(names),43)
                self.assertIn('gnu-apmg-manual-artifacts.1',names)
                text=result['texi'].read_text(encoding='utf-8')
                self.assertNotIn('conref=',text)
                self.assertIn('review-procedure',text)
        self.assertEqual(ids[0],ids[1])

    def test_all_python_commands_and_options_are_documented(self):
        class Captured(BaseException):pass
        captured=[]
        def capture(parser,*a,**k):
            captured.append(parser);raise Captured()
        docs=[ET.parse(ROOT/'docs/dita'/lang/'commands.dita').getroot() for lang in ('fr-CA','en-CA')]
        for module in ('cli','phase2','review','xmp_export','evaluation','search','taxonomy','digikam_lab'):
            with patch.object(BilingualParser,'parse_args',capture):
                try:importlib.import_module('photosemantique.'+module).main()
                except Captured:pass
            parser=captured[-1]
            sub=next((a for a in parser._actions if isinstance(a,argparse._SubParsersAction)),None)
            choice=next((a for a in parser._actions if a.dest=='command' and a.choices and not isinstance(a,argparse._SubParsersAction)),None)
            commands=list(sub.choices.items()) if sub else [(c,parser) for c in choice.choices] if choice else [('',parser)]
            if module=='cli':commands=[('',parser),*commands]
            for command,cp in commands:
                name='gnu-apmg'+('' if module=='cli' else '-'+module.replace('_','-'))+('-'+command if command else '')
                for doc in docs:
                    section=doc.find(f".//section[@id='{name}']")
                    self.assertIsNotNone(section,name)
                    options=' '.join(''.join(e.itertext()) for e in section.findall('.//strow/stentry/codeph'))
                    for a in cp._actions:
                        for option in a.option_strings:self.assertIn(option,options,name)
                    example=section.find("codeblock[@outputclass='example']").text
                    # Examples contain single-quoted Windows paths, with no embedded quotes.
                    tokens=[a or b for a,b in re.findall(r"'([^']*)'|([^\s']+)",example)]
                    offset=tokens.index('photosemantique'+('' if module=='cli' else '.'+module))+1
                    with contextlib.redirect_stdout(io.StringIO()):
                        try:parser.parse_args(tokens[offset:])
                        except SystemExit as exc:self.assertEqual(exc.code,0,name)


if __name__ == '__main__':unittest.main()
