#!/usr/bin/env python3
"""Run whole-repository consistency checks after the card validator and unit tests."""
from __future__ import annotations

import json
from pathlib import Path
import re
import sys

from build_catalog import main as build_catalog_main, missing_collection_entries
from check_public_surface import check_public_surface
from validate_cards import validate_card

LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")
HELPER_SECTIONS = ("Purpose", "When to use", "Inputs", "Procedure", "Output", "Check", "Common mistake")
INTEGRATION_KEYS = ("slug", "name", "category", "direction", "availability", "prerequisites", "capabilities", "status", "notes", "source")


def main(root: Path | None = None) -> int:
    root = (root or Path(__file__).resolve().parents[1]).resolve()
    failures: list[str] = []

    def check(name: str, ok: bool, detail: str = ""):
        print(f"{'PASS' if ok else 'FAIL'} {name}{': ' + detail if detail else ''}")
        if not ok:
            failures.append(name)

    # capabilities.json is what agents read for every tool: its texts must be the words the
    # server sends, not source placeholders (`${REACH_NOTE}`) or half-decoded escapes (`u0027`).
    caps_text = (root / "capabilities.json").read_text(encoding="utf-8")
    leftovers = sorted(set(re.findall(r"\$\{[^}]+\}|u00(?:27|22|5[cC])", caps_text)))
    check("capabilities.json carries finished tool texts", not leftovers, ", ".join(leftovers))

    cards = sorted(root.glob("skills/**/SKILL.md"))
    card_errors = {str(p.relative_to(root)): validate_card(p) for p in cards}
    bad_cards = {p: e for p, e in card_errors.items() if e}
    check("card structure", not bad_cards, f"{len(cards)} cards" if not bad_cards else str(bad_cards))

    names = []
    for p in cards:
        match = re.search(r"^name:\s*(\S+)\s*$", p.read_text(), re.M)
        if match:
            names.append(match.group(1))
    duplicates = sorted({n for n in names if names.count(n) > 1})
    check("unique card names", not duplicates, str(duplicates))

    missing_evidence = []
    for p in cards:
        evidence = p.parent / "TESTED.md"
        if not evidence.is_file() or "not run" not in evidence.read_text().lower():
            missing_evidence.append(str(p.relative_to(root)))
    check("draft evidence says NOT RUN", not missing_evidence, str(missing_evidence))

    try:
        catalog = json.loads((root / "catalog.json").read_text())
        catalog_paths = {c["path"] for c in catalog["cards"]}
        disk_paths = {p.relative_to(root).as_posix() for p in cards}
        check("catalog JSON and disk reconciliation", catalog.get("card_count") == len(cards) and catalog_paths == disk_paths,
              f"catalog={catalog.get('card_count')} disk={len(cards)}")
    except Exception as exc:
        check("catalog JSON and disk reconciliation", False, str(exc))

    check("generated catalogs current", build_catalog_main([str(root), "--check"]) == 0)

    unlisted = missing_collection_entries(root)
    check("every template and agent skill is in catalog.json and llms.txt", not unlisted, str(unlisted))

    missing_links = []
    for p in root.rglob("*.md"):
        for target in LINK_RE.findall(p.read_text(encoding="utf-8")):
            target = target.strip().split()[0].strip("<>")
            if not target or target.startswith(("#", "http://", "https://", "mailto:", "data:")):
                continue
            target = target.split("#", 1)[0]
            if target and not Path(target).is_absolute() and not (p.parent / target).exists():
                missing_links.append(f"{p.relative_to(root)} -> {target}")
    check("relative Markdown links", not missing_links, str(missing_links[:20]))

    helper_errors = []
    for p in (root / "helpers").glob("*.md"):
        if p.name == "README.md":
            continue
        text = p.read_text().lower()
        absent = [s for s in HELPER_SECTIONS if s.lower() not in text]
        if absent:
            helper_errors.append(f"{p.name}: {absent}")
    check("helper procedure sections", not helper_errors, str(helper_errors))

    kit_errors = []
    for p in (root / "kits").glob("*/README.md"):
        text = p.read_text().lower()
        absent = [s for s in ("use this when", "first proof") if s not in text]
        if absent:
            kit_errors.append(f"{p.parent.name}: {absent}")
    check("kit context and proof sections", not kit_errors, str(kit_errors))

    kit_folders = sorted(p.name for p in (root / "kits").iterdir() if p.is_dir() and not p.name.startswith("."))
    kit_listing_errors = []
    # Each file links kits its own way: kits/README.md relative to itself, README.md from the repo root.
    for listing, link_re in (
        ("kits/README.md", re.compile(r"\]\(([a-z0-9-]+)/README\.md\)")),
        ("README.md", re.compile(r"\]\(kits/([a-z0-9-]+)/README\.md\)")),
    ):
        listed_here = set(link_re.findall((root / listing).read_text(encoding="utf-8")))
        for kit in sorted(listed_here):
            if not (root / "kits" / kit / "README.md").is_file():
                kit_listing_errors.append(f"{listing} lists kits/{kit}, which does not exist")
        if listing == "kits/README.md":
            for kit in kit_folders:
                if kit not in listed_here:
                    kit_listing_errors.append(f"kits/{kit} is not listed in kits/README.md")
    stated = re.search(r"\*\*\[(\d+) context kits\]\(kits/README\.md\)\*\*", (root / "README.md").read_text(encoding="utf-8"))
    if stated and int(stated.group(1)) != len(kit_folders):
        kit_listing_errors.append(f"README.md says {stated.group(1)} context kits, kits/ has {len(kit_folders)}")
    try:
        catalog_kits = {e["path"] for e in json.loads((root / "catalog.json").read_text(encoding="utf-8")).get("kits", [])}
    except Exception as exc:
        catalog_kits = set()
        kit_listing_errors.append(f"catalog.json unreadable: {exc}")
    for kit in kit_folders:
        if f"kits/{kit}/README.md" not in catalog_kits:
            kit_listing_errors.append(f"kits/{kit} is not in catalog.json")
    check("every listed kit exists and every kit folder is listed and in catalog.json", not kit_listing_errors, str(kit_listing_errors))

    try:
        integration_data = json.loads((root / "integrations/catalog.json").read_text())
        entries = integration_data if isinstance(integration_data, list) else integration_data.get("entries", [])
        integration_errors = []
        for entry in entries:
            absent = [k for k in INTEGRATION_KEYS if k not in entry]
            if absent:
                integration_errors.append(f"{entry.get('slug', '?')}: {absent}")
        check("integration schema", bool(entries) and not integration_errors,
              f"{len(entries)} entries" if not integration_errors else str(integration_errors))
    except Exception as exc:
        check("integration schema", False, str(exc))

    public_errors = check_public_surface(root)
    check("public user surface", not public_errors, str(public_errors[:10]))

    print(f"\nWhole-repo checks: {'PASS' if not failures else 'FAIL'} · failures={len(failures)}")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
