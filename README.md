# Glassy Skills & Workflows

Useful loops for people and their agents. Each card starts with what you want to finish, offers a sensible default for your current setup, and leaves something you can see and check.

This is a **local authoring workspace**. It is not yet a public repository or a published catalog.

## Start here

- **Find your route:** [START-HERE.md](START-HERE.md)
- **Write a card:** [guides/design-standard.md](guides/design-standard.md)
- **Evaluate a card:** [guides/evaluation-process.md](guides/evaluation-process.md)
- **Use the templates:** [templates/](templates/)
- **Read the current formal review:** [reviews/2026-11-27-formal-review.md](reviews/2026-11-27-formal-review.md)

## The contract

A card must work for a person who has none of our private context. It must say what the user wants, what their current situation changes, what to do, what exists at the end, and how to recover. When an agent participates, the card includes the exact words to give it.

No card publishes on prose quality alone. Product truth, observed execution, artifacts, accessibility, and human usability are separate evidence lanes.

## Check the workspace

```bash
python3 scripts/validate_cards.py
python3 -m unittest scripts/test_validate_cards.py -v
```

The validator checks structure and common content defects. It cannot prove that a workflow is useful; the evaluation process owns that evidence.
