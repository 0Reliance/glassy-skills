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


def write_template(root: Path, name: str):
    folder = root / "templates" / name
    folder.mkdir(parents=True)
    (folder / "README.md").write_text(f"""# {name.replace('-', ' ').title()}

A place for a thing.

**For:** you have a desk
that keeps filling up.

**You end with:** a note.

## Works with

Our cloud and a Glassy you run, the same way. Nothing here needs a Glassy you run.

## Without AI

Do it by hand.
""")
    (folder / "prompt.md").write_text("Prompt.\n")
    (folder / "TESTED.md").write_text("""# Tested

## Gate decision

**Decision and date:** AGENT RUN, PASS WITH NOTES, 2026-11-29: run on a test Glassy.
Not yet used by a person on their own data.
""")


def write_agent_skill(root: Path, name: str):
    folder = root / "agent-skills" / name
    folder.mkdir(parents=True)
    (folder / "SKILL.md").write_text(f"""---
name: {name}
description: Use when the person asks for a monthly review.
---

# {name}

**Works with:** our cloud and a Glassy you run. Some steps need more.
""")
    (folder / "TESTED.md").write_text("""# Tested

**Decision and date:** NOT RUN. Written and checked.

## Studio run, 2026-11-29 (test Glassy)
- Finding: something small.
- Not run: the full review.
""")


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
    def test_templates_and_agent_skills_are_listed_with_their_evidence(self):
        write_card(self.root, "personal-knowledge", "one-card")
        write_template(self.root, "tidy-desk")
        write_agent_skill(self.root, "review-helper")
        self.assertEqual(build_catalog.main([str(self.root)]), 0)
        data = json.loads((self.root / "catalog.json").read_text())
        self.assertEqual(data["card_count"], 1)
        self.assertEqual(data["template_count"], 1)
        template = data["templates"][0]
        self.assertEqual(template["path"], "templates/tidy-desk/README.md")
        self.assertEqual(template["status"], "AGENT RUN, PASS WITH NOTES, 2026-11-29")
        self.assertTrue(template["not_yet_used_by_a_person"])
        self.assertIn("you have a desk", template["use_when"])
        self.assertTrue(template["works_with"].startswith("Our cloud and a Glassy you run"))
        self.assertEqual(data["agent_skill_count"], 1)
        skill = data["agent_skills"][0]
        self.assertEqual(skill["status"], "NOT RUN")
        self.assertIn("Not run: the full review", skill["evidence_note"])
        self.assertTrue(skill["use_when"].startswith("the person asks"))
        llms = (self.root / "llms.txt").read_text()
        self.assertIn("- Path: templates/tidy-desk/README.md", llms)
        self.assertIn("- Path: agent-skills/review-helper/SKILL.md", llms)
        self.assertIn("No person has yet used a template", llms)
        self.assertIn("templates/tidy-desk/README.md", (self.root / "INDEX.md").read_text())
        self.assertEqual(build_catalog.missing_collection_entries(self.root), [])
        self.assertEqual(build_catalog.main([str(self.root), "--check"]), 0)

    def test_new_template_or_agent_skill_folder_not_in_catalog_is_reported(self):
        write_card(self.root, "personal-knowledge", "one-card")
        write_template(self.root, "tidy-desk")
        build_catalog.main([str(self.root)])
        self.assertEqual(build_catalog.missing_collection_entries(self.root), [])
        write_template(self.root, "late-arrival")
        write_agent_skill(self.root, "review-helper")
        problems = build_catalog.missing_collection_entries(self.root)
        self.assertIn("templates/late-arrival/README.md missing from catalog.json", problems)
        self.assertIn("templates/late-arrival/README.md missing from llms.txt", problems)
        self.assertIn("agent-skills/review-helper/SKILL.md missing from catalog.json", problems)
        self.assertEqual(build_catalog.main([str(self.root), "--check"]), 1)

    def test_template_folder_without_readme_fails(self):
        write_card(self.root, "personal-knowledge", "one-card")
        (self.root / "templates" / "empty-one").mkdir(parents=True)
        self.assertEqual(build_catalog.main([str(self.root)]), 1)

    def test_promise_extraction_and_fallback(self):
        self.assertEqual(build_catalog.extract_promise("**Promise** — \"A result.\"\n"), "A result.")
        self.assertEqual(build_catalog.extract_promise("## Promise\nA result.\n"), "A result.")
        self.assertIsNone(build_catalog.extract_promise("No promise heading."))


if __name__ == "__main__":
    unittest.main()
