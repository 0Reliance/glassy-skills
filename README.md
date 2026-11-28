# Glassy Skills & Workflows

Useful loops for people and their agents. Each card starts with what you want to finish, offers a sensible default for your current setup, and leaves something you can see and check.

This is a **local authoring workspace**. It is not yet a public repository or a published catalog.

## Start here

- **Find your route:** [START-HERE.md](START-HERE.md)
- **Browse the workflows:** [INDEX.md](INDEX.md)
- **Compose a route for your situation:** [kits/README.md](kits/README.md)
- **Use a universal building block:** [helpers/README.md](helpers/README.md)
- **Check a supported connection:** [integrations/README.md](integrations/README.md)
- **Write a card:** [guides/design-standard.md](guides/design-standard.md)
- **Evaluate a card:** [guides/evaluation-process.md](guides/evaluation-process.md)
- **Use the templates:** [templates/](templates/)
- **Read the seed-card review:** [reviews/2026-11-27-formal-review.md](reviews/2026-11-27-formal-review.md)
- **Read the final completion review:** [reviews/2026-11-28-completion-review.md](reviews/2026-11-28-completion-review.md)

## The contract

A card must work for a person who has none of our private context. It must say what the user wants, what their current situation changes, what to do, what exists at the end, and how to recover. When an agent participates, the card includes the exact words to give it.

No card publishes on prose quality alone. Product truth, observed execution, artifacts, accessibility, and human usability are separate evidence lanes.

## Check the workspace

```bash
python3 scripts/validate_cards.py
python3 scripts/validate_helpers.py
python3 -m unittest discover -s scripts -p 'test_*.py' -v
python3 scripts/build_catalog.py
python3 scripts/build_catalog.py --check
python3 scripts/check_repo.py
```

The validator checks structure and common content defects. It cannot prove that a workflow is useful; the evaluation process owns that evidence.
