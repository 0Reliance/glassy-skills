import tempfile
import unittest
from pathlib import Path

from scripts.validate_cards import validate_card


SECTIONS = (
    "Promise", "For", "Works with", "Where in Glassy", "Choose your way", "Before you start",
    "The loop", "You end with", "Customize", "Done when", "Variants", "If it didn't work", "Do not",
)


def card_text(name="capture-without-sorting", requires="none", status="draft"):
    metadata = f"""  status: {status}
  family: personal-knowledge
  works_with: cloud,self-host
  requires: {requires}
  capabilities: notes,search
  time_minutes: \"10\"
  risk: low
  owner: author
  reviewer: reviewer
  last_verified: \"2026-11-27\""""
    body = "\n\n".join(f"## {section}\n\nContent." for section in SECTIONS)
    body = body.replace("## Customize\n\nContent.", "## Customize\n\n- **Access / presentation:** plain text and shorter chunks are available.")
    return f"---\nname: {name}\ndescription: Capture thoughts and find them again. Use when saving notes for later.\n---\n{body}\n", metadata


def write_card(root: Path, name="capture-without-sorting", requires="none", status="draft"):
    card = root / name
    card.mkdir(parents=True)
    text, metadata = card_text(name, requires, status)
    # Insert the metadata mapping after the two standard fields.
    text = text.replace("---\nContent.", "---\nContent.")
    parts = text.split("---\n")
    text = parts[0] + "---\n" + parts[1] + "metadata:\n" + metadata + "\n---\n" + parts[2]
    (card / "SKILL.md").write_text(text, encoding="utf-8")
    return card / "SKILL.md"


class ValidatorTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)

    def tearDown(self):
        self.tmp.cleanup()

    def test_valid_draft_passes(self):
        path = write_card(self.root)
        self.assertEqual(validate_card(path), [])

    def test_invalid_name_and_missing_route_fail(self):
        path = write_card(self.root, name="bad_name")
        text = path.read_text().replace("## Choose your way", "## Removed way")
        path.write_text(text)
        codes = {code for code, _ in validate_card(path)}
        self.assertIn("name-format", codes)
        self.assertIn("section", codes)

        mismatch = write_card(self.root, name="other-name")
        mismatch.write_text(mismatch.read_text().replace("name: other-name", "name: different-name"))
        self.assertIn("name-folder", {code for code, _ in validate_card(mismatch)})

    def test_agent_card_requires_prompt(self):
        path = write_card(self.root, requires="agent")
        codes = {code for code, _ in validate_card(path)}
        self.assertIn("agent-prompt", codes)
        (path.parent / "prompt.md").write_text("Do the loop.\n")
        self.assertNotIn("agent-prompt", {code for code, _ in validate_card(path)})

    def test_internal_and_versioned_body_fails(self):
        path = write_card(self.root)
        path.write_text(path.read_text().replace("## Promise", "## Promise\n\nTested on v2.65.19 with localhost."))
        codes = {code for code, _ in validate_card(path)}
        self.assertIn("generalization", codes)
        self.assertIn("version", codes)

    def test_missing_relative_link_fails(self):
        path = write_card(self.root)
        path.write_text(path.read_text() + "\n[Missing](missing.md)\n")
        self.assertIn("link", {code for code, _ in validate_card(path)})

    def test_invalid_environment_fails(self):
        path = write_card(self.root)
        path.write_text(path.read_text().replace("works_with: cloud,self-host", "works_with: an entire prose sentence"))
        self.assertIn("environment", {code for code, _ in validate_card(path)})

    def test_accessibility_option_required(self):
        path = write_card(self.root)
        path.write_text(path.read_text().replace("- **Access / presentation:** plain text and shorter chunks are available.", "No explicit option."))
        self.assertIn("accessibility", {code for code, _ in validate_card(path)})

    def test_non_draft_requires_evidence(self):
        path = write_card(self.root, status="published")
        self.assertIn("tested", {code for code, _ in validate_card(path)})
        (path.parent / "TESTED.md").write_text("Evidence.\n")
        self.assertNotIn("tested", {code for code, _ in validate_card(path)})


if __name__ == "__main__":
    unittest.main()
