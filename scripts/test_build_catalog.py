import json
import tempfile
import unittest
from pathlib import Path

from scripts import build_catalog


def write_card(root: Path, family: str, name: str):
    path = root / "skills" / family / name / "SKILL.md"
    path.parent.mkdir(parents=True)
    path.write_text(f'''---
name: {name}
description: Complete {name} for a realistic user situation.
metadata:
  family: {family}
  status: draft
  works_with: cloud,self-host
  requires: none
  capabilities: notes
  time_minutes: "10"
  risk: low
  owner: Glassy contributors
  reviewer: unassigned
  last_verified: "2026-11-27"
---
# {name}
''')
    (path.parent / "TESTED.md").write_text("NOT RUN\n")


class CatalogTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)

    def tearDown(self):
        self.tmp.cleanup()

    def test_generates_reconciled_catalogs(self):
        write_card(self.root, "personal-knowledge", "one-card")
        write_card(self.root, "projects-tasks", "another-card")
        self.assertEqual(build_catalog.main([str(self.root)]), 0)
        data = json.loads((self.root / "catalog.json").read_text())
        self.assertEqual(data["card_count"], 2)
        self.assertEqual({c["name"] for c in data["cards"]}, {"one-card", "another-card"})
        self.assertIn("2 workflows", (self.root / "INDEX.md").read_text())
        self.assertIn("draft", (self.root / "llms.txt").read_text())
        self.assertEqual(build_catalog.main([str(self.root), "--check"]), 0)

    def test_check_detects_stale_catalog(self):
        write_card(self.root, "personal-knowledge", "one-card")
        build_catalog.main([str(self.root)])
        (self.root / "INDEX.md").write_text("stale")
        self.assertEqual(build_catalog.main([str(self.root), "--check"]), 1)

    def test_duplicate_names_fail(self):
        write_card(self.root, "personal-knowledge", "same-card")
        write_card(self.root, "learning", "same-card")
        self.assertEqual(build_catalog.main([str(self.root)]), 1)
    def test_promise_extraction_and_fallback(self):
        self.assertEqual(build_catalog.extract_promise("**Promise** — \"A result.\"\n"), "A result.")
        self.assertEqual(build_catalog.extract_promise("## Promise\nA result.\n"), "A result.")
        self.assertIsNone(build_catalog.extract_promise("No promise heading."))


if __name__ == "__main__":
    unittest.main()
