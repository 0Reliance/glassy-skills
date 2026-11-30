# Contributing

Thank you for helping make Glassy easier to use. The best contribution starts with a real task, a real correction, or a real artifact. A feature list is not enough.

## Before you write

- Choose one job. If the card needs “and”, it may be two workflows.
- Write for a stranger with a fresh workspace and no private context.
- Start with the shortest safe route that produces the promised artifact.
- Name what exists at the end and how the reader can check it.
- Add an agent prompt only when an agent participates.
- Never include real personal data, account chips, API keys, private notes, internal hostnames, or fleet details.
- Keep drafts visibly draft. Source review is not execution proof.

## Add a workflow

1. Start from a real task or a demonstrated artifact. Name the situation and the outcome.
2. Copy [`templates/SKILL.md`](templates/SKILL.md) to `skills/<family>/<slug>/SKILL.md`.
3. Fill every required section. Use the route table for context that changes the work, not for a tour of features.
4. Declare environment, capabilities, prerequisites, status, ownership, and last verification in metadata.
5. Add `prompt.md` when an agent participates. The prompt must include the goal, context, capabilities, artifacts, approval boundary, verification, and stop conditions.
6. Add `TESTED.md`. Record what was run, what was not, the product baseline, artifacts, permissions, cleanup, and remaining risk. “Not run” stays visible.
7. Test the card on the named surfaces before promoting its status.
8. Run the checks below and commit the regenerated catalogs with the card change.

## Add a helper

Helpers are reusable procedures that support several workflows. Put them in `helpers/` with Purpose, When to use, Inputs, Procedure, Output, Check, and Common mistake. A helper is not a standalone workflow and must not claim its own outcome.

## Add an integration

Use [`integrations/catalog.json`](integrations/catalog.json) and [`integrations/README.md`](integrations/README.md). State the direction, environment, prerequisites, current source, and limits. “Supported” means source-backed product support, not a personal endorsement or proof that your instance is configured.

## Add a kit

Compose existing cards under `kits/<slug>/README.md`. Link rather than copy. Select for a current goal and constraints, never for a fixed identity type. State the combined artifact and the first proof.

## Add public media

1. Use project-owned media or a documented permission class.
2. Remove account chips, email addresses, credentials, personal names, private note titles, internal hostnames, and internal capture footers.
3. Resize for the repository and record the source, checksum, dimensions, processing, and intended use in `assets/MANIFEST.json`.
4. Alt text must describe what the image shows. Decorative images are not used here.
5. Record the public-use review in `assets/README.md`.

## Verify

```bash
python3 scripts/validate_cards.py
python3 scripts/validate_helpers.py
python3 -m unittest discover -s scripts -p 'test_*.py' -v
python3 scripts/build_catalog.py
python3 scripts/build_catalog.py --check
python3 scripts/check_public_surface.py
python3 scripts/check_repo.py
```

## Review boundary

A maintainer reviews the card, its evidence, and the public surface before publication. Contributions do not publish automatically. Public creation, publication, and external submissions require the owner’s explicit approval.

## License

By contributing you agree that your contribution is shared under the repository's licenses: [CC BY 4.0](LICENSE) for words and [MIT](LICENSE-CODE) for code. Pictures follow [assets/LICENSE.md](assets/LICENSE.md).
