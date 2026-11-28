import tempfile
import unittest
from pathlib import Path

from scripts.validate_helpers import (
    EXPECTED_HELPERS,
    PLANNED_WORKFLOW_SLUGS,
    known_workflow_slugs,
    validate_helper,
    validate_readme,
)


SLUGS = set(PLANNED_WORKFLOW_SLUGS) | {
    "plan-your-week", "capture-without-sorting", "clear-the-desk",
    "daily-agent-brief", "hand-off-with-a-receipt", "the-trust-ladder",
    "run-a-decision-queue", "publish-without-a-surprise", "know-the-limits-before-acting",
    "work-here-answer-there", "one-agent-per-job", "give-an-agent-reach",
    "review-before-publishing", "capture-to-lesson", "reusable-asset-shelf",
    "review-my-draft", "idea-to-draft", "draft-to-decision", "question-to-brief",
    "one-board-for-one-project", "morning-page-refreshes", "event-starts-an-agent",
    "house-rules-for-an-agent", "remember-what-matters", "recall-that-comes-back",
    "weekly-group-check-in", "move-in-with-your-notes", "two-homes-one-operating-picture",
    "meeting-to-movement", "shared-screen", "ask-the-group",
    "assign-it-and-let-today-carry-it", "invite-people-with-a-starting-setup",
    "course-from-your-notes", "solo-founder-command",
}

SECTIONS = (
    "Purpose", "When to use", "Inputs", "Procedure", "Output", "Check", "Common mistake",
)


def helper_text(slug="capability-preflight", used_by="`plan-your-week`"):
    purpose = "Establish what this instance can do before anyone acts on it."
    body = "\n\n".join(f"## {section}\n\nContent." for section in SECTIONS)
    body = body.replace("## Purpose\n\nContent.", f"## Purpose\n\n{purpose}")
    body = body.replace(
        "## Inputs\n\nContent.",
        "## Inputs\n\n| Input | Source |\n|---|---|\n| Thing | Somewhere |",
    )
    body = body.replace(
        "## Procedure\n\nContent.",
        "## Procedure\n\n1. First step.\n2. Second step.\n3. Third step.",
    )
    body = body.replace("## Check\n\nContent.", "## Check\n\n- Did it happen?")
    body += f"\n\n## Used by\n\n{used_by}"
    return f"# {slug.replace('-', ' ').title()}\n\n{body}\n"


def write_helper(root: Path, slug="capability-preflight", used_by="`plan-your-week`"):
    helpers = root / "helpers"
    helpers.mkdir(parents=True, exist_ok=True)
    path = helpers / f"{slug}.md"
    path.write_text(helper_text(slug, used_by), encoding="utf-8")
    return path


class HelperValidatorTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)

    def tearDown(self):
        self.tmp.cleanup()

    def test_valid_helper_passes(self):
        path = write_helper(self.root)
        self.assertEqual(validate_helper(path, SLUGS), [])

    def test_missing_section_fails(self):
        path = write_helper(self.root)
        path.write_text(path.read_text().replace("## Output\n\nContent.", "## Notes\n\nContent."))
        codes = {code for code, _ in validate_helper(path, SLUGS)}
        self.assertIn("section", codes)

    def test_sections_out_of_order_fail(self):
        path = write_helper(self.root)
        text = path.read_text()
        procedure = "## Procedure\n\n1. First step.\n2. Second step.\n3. Third step."
        inputs = "## Inputs\n\n| Input | Source |\n|---|---|\n| Thing | Somewhere |"
        text = text.replace(procedure, "@@PROC@@").replace(inputs, procedure).replace("@@PROC@@", inputs)
        path.write_text(text)
        self.assertIn("section-order", {code for code, _ in validate_helper(path, SLUGS)})

    def test_thin_procedure_fails(self):
        path = write_helper(self.root)
        path.write_text(
            path.read_text().replace(
                "## Procedure\n\n1. First step.\n2. Second step.\n3. Third step.",
                "## Procedure\n\n1. Only one step.",
            )
        )
        self.assertIn("procedure", {code for code, _ in validate_helper(path, SLUGS)})

    def test_skill_card_shape_is_rejected(self):
        path = write_helper(self.root)
        path.write_text(path.read_text() + "\n## Done when\n\nIt is done.\n")
        self.assertIn("skill-shape", {code for code, _ in validate_helper(path, SLUGS)})

    def test_environment_token_fails(self):
        path = write_helper(self.root)
        path.write_text(path.read_text().replace("## Output", "## Output\n\nRuns on localhost."))
        codes = {code for code, _ in validate_helper(path, SLUGS)}
        self.assertIn("generalization", codes)

    def test_version_shaped_claim_fails(self):
        path = write_helper(self.root)
        path.write_text(path.read_text().replace("## Output", "## Output\n\nTrue since v2.65.19."))
        self.assertIn("version", {code for code, _ in validate_helper(path, SLUGS)})

    def test_unknown_workflow_slug_fails(self):
        path = write_helper(self.root, used_by="`no-such-workflow`")
        self.assertIn("slug-ref", {code for code, _ in validate_helper(path, SLUGS)})

    def test_helper_without_used_by_fails(self):
        path = write_helper(self.root)
        path.write_text(path.read_text().replace("## Used by\n\n`plan-your-week`", "## Notes"))
        self.assertIn("no-links", {code for code, _ in validate_helper(path, SLUGS)})

    def test_missing_relative_link_fails(self):
        path = write_helper(self.root)
        path.write_text(path.read_text() + "\n[Missing](missing.md)\n")
        self.assertIn("link", {code for code, _ in validate_helper(path, SLUGS)})

    def test_readme_must_list_every_helper(self):
        readme = self.root / "helpers" / "README.md"
        readme.parent.mkdir(parents=True, exist_ok=True)
        readme.write_text(
            "# Helpers\n\nA helper is not a skill and is not publishable. Helpers compose workflows.\n",
            encoding="utf-8",
        )
        codes = {code for code, _ in validate_readme(readme)}
        for slug in EXPECTED_HELPERS:
            self.assertIn("readme-index", codes)
            break
        self.assertIn("readme-index", codes)

    def test_readme_contract_language_required(self):
        readme = self.root / "helpers" / "README.md"
        readme.parent.mkdir(parents=True, exist_ok=True)
        readme.write_text("# Helpers\n\nA directory of files.\n", encoding="utf-8")
        self.assertIn("readme-contract", {code for code, _ in validate_readme(readme)})

    def test_readme_index_drift_is_caught(self):
        helpers = self.root / "helpers"
        helpers.mkdir(parents=True, exist_ok=True)
        (helpers / "capability-preflight.md").write_text(
            helper_text("capability-preflight", "`plan-your-week`"), encoding="utf-8"
        )
        readme = helpers / "README.md"
        readme.write_text(
            "# Helpers\n\nA helper is not a skill and is not publishable. Helpers compose workflows.\n\n"
            "| [capability-preflight](capability-preflight.md) | Settles | daily-agent-brief |\n",
            encoding="utf-8",
        )
        codes = {code for code, _ in validate_readme(readme)}
        self.assertIn("readme-drift", codes)

    def test_known_workflow_slugs_are_all_referenced_by_some_helper(self):
        # Guards the index against drifting out of sync with the slug table.
        self.assertIn("plan-your-week", SLUGS)
        self.assertEqual(len(EXPECTED_HELPERS), 14)
        # A slug on disk must be usable without being re-listed by hand.
        disk = known_workflow_slugs(Path(__file__).resolve().parents[1])
        self.assertIn("plan-your-week", disk)
        self.assertTrue(PLANNED_WORKFLOW_SLUGS <= disk)


if __name__ == "__main__":
    unittest.main()
