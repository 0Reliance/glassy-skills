# Contributing

## Add or change a workflow

1. Start from a real task, user need, or demonstrated artifact. Name the job and the situation.
2. Copy `templates/SKILL.md` into `skills/<family>/<slug>/SKILL.md`.
3. Declare environment, capabilities, prerequisites, evidence status, and ownership in metadata.
4. Give the shortest safe default route. Add variants only when context changes the actual work.
5. Name artifacts, recovery, accessibility, privacy, and approval boundaries.
6. Add `prompt.md` whenever an agent participates.
7. Add `TESTED.md` with product/source basis and explicit NOT RUN lanes. A source-reviewed draft remains `draft`.
8. Run the evaluation process on the named surfaces before promoting the status.

## Add a helper

Use `helpers/` for a reusable procedure that composes into multiple workflows. Give it inputs, procedure, output, check, and a common mistake. Do not manufacture a full skill when a helper is enough.

## Add an integration

Use `integrations/catalog.json` and `integrations/README.md`. Identify direction, environment, prerequisites, current source, and limits. Do not list a service merely because it could theoretically connect. “Approved” here means source-backed Glassy support, not a personal endorsement.

## Add a kit

Compose existing cards under `kits/<slug>/README.md`. Link rather than copy. Select for current goals and constraints, never fixed identity types.

## Verify

```bash
python3 scripts/validate_cards.py
python3 -m unittest discover -s scripts -p 'test_*.py' -v
python3 scripts/build_catalog.py
python3 scripts/build_catalog.py --check
python3 scripts/check_repo.py
```

Commit generated catalogs with the card changes. Public creation, publication, and external submissions require Eric's explicit approval.
