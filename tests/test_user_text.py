"""Public help and errors must remain bilingual without leaking private text."""
# SPDX-FileCopyrightText: 2026 GNU APMG contributors
# SPDX-License-Identifier: GPL-3.0-only
import json
import subprocess
import sys
import unittest

from photosemantique.user_text import error_messages, error_text


class UserTextTests(unittest.TestCase):
    def test_every_cli_help_exits_before_accessing_private_inputs(self):
        for name in ('','phase2','taxonomy','review','xmp_export','evaluation','search','digikam_lab'):
            module = 'photosemantique'+('.'+name if name else '')
            with self.subTest(module=module):
                run = subprocess.run([sys.executable,'-X','utf8','-m',module,'--help'],
                    capture_output=True,encoding='utf-8',timeout=20)
                self.assertEqual(run.returncode,0,run.stderr)
                self.assertIn('Afficher cette aide',run.stdout)
                self.assertIn('Show this help',run.stdout)
                self.assertIn('troubleshooting.en.md',run.stdout)

    def test_invalid_command_has_both_language_explanations(self):
        run = subprocess.run([sys.executable,'-X','utf8','-m','photosemantique','invalid-action'],
            capture_output=True,encoding='utf-8',timeout=20)
        self.assertEqual(run.returncode,2)
        self.assertEqual(run.stdout,'')
        self.assertIn('Commande incomplète',run.stderr)
        self.assertIn('Incomplete or invalid command',run.stderr)

    def test_errors_do_not_echo_private_exception_content(self):
        for error in (ValueError('PRIVATE_MODEL_REPLY_123'),FileNotFoundError('PRIVATE_PATH_123'),
                      PermissionError('PRIVATE_PATH_123'),ImportError('PRIVATE_MODULE_123')):
            messages=error_messages(error)
            self.assertEqual(set(messages),{'message_fr','message_en'})
            self.assertNotIn('PRIVATE_',json.dumps(messages))
            self.assertIn('EN:',error_text(error))

    def test_new_output_guidance_preserves_previous_results(self):
        result=error_messages(ValueError('Output already exists; choose a new run directory'))
        self.assertIn('sans supprimer',result['message_fr'])
        self.assertIn('without deleting',result['message_en'])
