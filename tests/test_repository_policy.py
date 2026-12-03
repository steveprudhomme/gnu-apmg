# Tests structurels du blueprint sans photographie réelle.
# SPDX-FileCopyrightText: 2026 PhotoSémantique contributors
# SPDX-License-Identifier: GPL-3.0-only
import json
import subprocess
import sys
from pathlib import Path
from contextlib import closing
import unittest

ROOT = Path(__file__).resolve().parents[1]

class RepositoryPolicyTests(unittest.TestCase):
    def test_structure(self):
        result = subprocess.run([sys.executable, "-X", "utf8", str(ROOT / "scripts/check_repository.py")], cwd=ROOT, capture_output=True, text=True, encoding="utf-8")
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_notice_is_up_to_date(self):
        result = subprocess.run([sys.executable, "-X", "utf8", str(ROOT / "scripts/generate_notice.py"), "--check"], cwd=ROOT, capture_output=True, text=True, encoding="utf-8")
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_bundled_components_have_licenses_and_no_runtime_software(self):
        components = json.loads((ROOT / "third_party/manifest.json").read_text(encoding="utf-8"))["components"]
        self.assertTrue(components)
        bundled=[c for c in components if c['bundled'] and c.get('kind')!='data']
        self.assertEqual([c['kind'] for c in bundled],['documentation-resource'])
        for component in bundled:
            self.assertTrue(component['license'] and component['source'])
            for path in component['notices']:self.assertTrue((ROOT/path).is_file())
        self.assertTrue(all(c['license'] and c['source'] for c in components if c.get('kind') == 'data'))

if __name__ == "__main__": unittest.main()
