#!/usr/bin/env python3
"""Validate the universal helpers directory against the helper contract.

This checks structure only. It does not prove that a helper is useful, correct
about the product, or safe to act on. Those are the cards' evidence lanes.

Contract enforced here (see helpers/README.md):
  * one file per helper, filename == slug
  * required sections: Purpose, When to use, Inputs, Procedure, Output, Check,
    Common mistake
  * the README lists every helper, and links to every helper file
  * every workflow slug a helper references is a slug this repository knows
  * the same generalization rules the cards obey: no environment-specific
    tokens, no version-shaped claims in the body, no hype words

Requires nothing beyond the standard library.
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

# The helper slugs this repository ships. A helper that is added must be added
# here too, or the validator will not know which file to check.
EXPECTED_HELPERS = (
    "capability-preflight",
    "choose-current-context",
    "choose-note-document-board",
    "artifact-read-back",
    "propose-confirm-act",
    "decision-receipt",
    "memory-hygiene",
    "correction-and-retraction",
    "evidence-pack",
    "accessibility-review",
    "provenance-and-privacy",
    "freshness-and-reverify",
    "safe-upsert-and-identity",
    "cleanup-and-residue",
)

# Sections every helper must carry, in the order a reader needs them.
REQUIRED_SECTIONS = (
    "Purpose",
    "When to use",
    "Inputs",
    "Procedure",
    "Output",
    "Check",
    "Common mistake",
)

# Workflow slugs that exist as cards on disk are read from the cards
# themselves, so this list cannot drift as cards land. These are the slugs the
# approved capability map names that have no card yet; a helper may reference
# one of them, and the reference becomes a real link as soon as the card does.
PLANNED_WORKFLOW_SLUGS = {
    # C — plan, research, and finish something
    "one-board-for-one-project",
    "question-to-brief",
    "meeting-to-movement",
    "solo-founder-command",
    "review-my-draft",
    "course-from-your-notes",
    "recall-that-comes-back",
    # D — let a household, club, or team work together
    "invite-people-with-a-starting-setup",
    "weekly-group-check-in",
    "assign-it-and-let-today-carry-it",
    "ask-the-group",
    "shared-screen",
    "give-an-agent-reach",
    "two-homes-one-operating-picture",
}


def known_workflow_slugs(root: Path) -> set[str]:
    """Every workflow slug this repository knows: authored cards plus planned."""
    slugs = set(PLANNED_WORKFLOW_SLUGS)
    for path in root.glob("skills/**/SKILL.md"):
        match = re.search(r"^name:\s*(\S+)\s*$", path.read_text(encoding="utf-8"), re.M)
        if match:
            slugs.add(match.group(1))
    return slugs

NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
SLUG_RE = re.compile(r"`([a-z0-9]+(?:-[a-z0-9]+)*)`")
LINK_RE = re.compile(r"\[[^\]]*\]\(([^)]+)\)")
VERSION_RE = re.compile(r"\bv?\d+\.\d+\.\d+\b")
# Markdown emphasis is stripped before prose checks so a phrase split by a
# bold marker is still found.
EMPHASIS_RE = re.compile(r"[*_]{1,3}")

# Environment-specific and internal tokens. A helper is read by strangers on
# their own instances; none of these belong in one.
INTERNAL_TOKENS = (
    "pozicontrol",
    "claude-pm2",
    "pozi100",
    "pozi200",
    "localhost",
    "host.docker.internal",
    "glassy_tag",
    "pm2-",
    "tailscale",
    "/mnt/",
    "127.0.0.1",
)

HYPE_TOKENS = (
    "revolutionary",
    "game-changer",
    "game changer",
    "supercharge",
    "unleash",
    "10x",
    "ai-powered",
    "seamless",
    "effortless",
)

# A helper must not be a publishable skill in disguise.
FORBIDDEN_HEADINGS = ("promise", "for —", "done when", "agent prompt", "evidence")


def issue(code: str, message: str) -> tuple[str, str]:
    return code, message


def heading_positions(body: str) -> list[tuple[str, int, int]]:
    """Return (heading text, level, line index) for every Markdown heading."""
    out = []
    for index, line in enumerate(body.splitlines()):
        match = re.match(r"^(#{1,6})\s+(.*)$", line.strip())
        if match:
            out.append((match.group(2).strip().lower(), len(match.group(1)), index))
    return out


def section_body(body: str, heading: str) -> str:
    """Return the text under a named '## heading', up to the next heading."""
    lines = body.splitlines()
    start = None
    level = 2
    for index, line in enumerate(lines):
        match = re.match(r"^(#{1,6})\s+(.*)$", line.strip())
        if match and match.group(2).strip().lower() == heading.lower():
            start = index + 1
            level = len(match.group(1))
            break
    if start is None:
        return ""
    out = []
    for line in lines[start:]:
        match = re.match(r"^(#{1,6})\s+", line.strip())
        if match and len(match.group(1)) <= level:
            break
        out.append(line)
    return "\n".join(out)


def validate_helper(path: Path, workflow_slugs: set[str]) -> list[tuple[str, str]]:
    errors: list[tuple[str, str]] = []
    slug = path.stem
    text = path.read_text(encoding="utf-8")

    if not NAME_RE.fullmatch(slug):
        errors.append(issue("slug", f"Helper filename must be lowercase hyphen-case: {slug}"))
    if slug not in EXPECTED_HELPERS:
        errors.append(issue("unknown-helper", f"Helper is not in EXPECTED_HELPERS: {slug}"))

    headings = heading_positions(text)
    names = [name for name, _, _ in headings]
    lowered = [name.lower() for name in names]

    for section in REQUIRED_SECTIONS:
        if section.lower() not in lowered:
            errors.append(issue("section", f"Missing required section: {section}"))

    # Required sections must appear in the contract's order.
    positions = {}
    for name, _, index in headings:
        positions.setdefault(name, index)
    ordered = [positions.get(section.lower()) for section in REQUIRED_SECTIONS]
    present = [value for value in ordered if value is not None]
    if present != sorted(present):
        errors.append(issue("section-order", "Required sections are not in contract order"))

    # The Purpose section must carry a real sentence, so the file reads the
    # same way as a card and the reader gets the point before the detail.
    purpose = section_body(text, "Purpose").strip()
    if not purpose:
        errors.append(issue("purpose", "Purpose section is empty"))
    elif len(purpose.split()) < 8:
        errors.append(issue("purpose", "Purpose must state the purpose in a full sentence"))

    # Procedure must be a numbered list of real steps.
    procedure = section_body(text, "Procedure")
    steps = [line for line in procedure.splitlines() if re.match(r"^\s*\d+\.\s+\S", line)]
    if len(steps) < 3:
        errors.append(issue("procedure", "Procedure needs at least three numbered steps"))

    # The Input table must list where each input comes from.
    inputs = section_body(text, "Inputs")
    if "|" not in inputs:
        errors.append(issue("inputs", "Inputs must be a table naming each input and its source"))

    # The Check section must ask questions a reader can answer.
    check = section_body(text, "Check")
    if "?" not in check:
        errors.append(issue("check", "Check must ask at least one answerable question"))

    # A helper must not carry the skill-card section headings.
    for name, level, _ in headings:
        if level == 1:
            continue  # the title
        for forbidden in FORBIDDEN_HEADINGS:
            if name == forbidden or name.startswith(forbidden):
                errors.append(
                    issue("skill-shape", f"Helper must not carry the skill-card section: {name}")
                )
                break

    for token in INTERNAL_TOKENS:
        if token in text.lower():
            errors.append(issue("generalization", f"Environment-specific token in helper: {token}"))
    for token in HYPE_TOKENS:
        if token in text.lower():
            errors.append(issue("voice", f"Hype/marketing token in helper: {token}"))

    version = VERSION_RE.search(text)
    if version:
        errors.append(
            issue("version", f"Version-shaped claim in helper: {version.group(0)}; "
                             "speak in capabilities and keep dates in evidence records")
        )

    # Every backticked slug in the "Used by" line must be a slug we know.
    used_by = section_body(text, "Used by")
    for candidate in set(SLUG_RE.findall(used_by)):
        if candidate in workflow_slugs:
            continue
        errors.append(issue("slug-ref", f"Unknown workflow slug referenced: {candidate}"))

    # A helper must name at least one workflow it serves.
    if not SLUG_RE.findall(used_by):
        errors.append(issue("no-links", "Used by section names no workflow slug"))

    # Relative links inside a helper must resolve.
    for target in LINK_RE.findall(text):
        target = target.strip().split()[0].strip("<>")
        if not target or target.startswith(("#", "http://", "https://", "mailto:")):
            continue
        candidate = target.split("#", 1)[0]
        if not candidate:
            continue
        if not (path.parent / candidate).exists():
            errors.append(issue("link", f"Relative link does not exist: {target}"))

    return errors


def validate_readme(readme: Path) -> list[tuple[str, str]]:
    errors: list[tuple[str, str]] = []
    text = readme.read_text(encoding="utf-8")

    for slug in EXPECTED_HELPERS:
        if f"({slug}.md)" not in text:
            errors.append(issue("readme-index", f"README does not link to helper: {slug}"))

    # The README's "Called by" column must match each helper's own "Used by"
    # line, so the index cannot quietly drift from the guides it indexes.
    table: dict[str, set[str]] = {}
    for match in re.finditer(
        r"^\| \[([a-z0-9-]+)\]\([a-z0-9-]+\.md\) \| [^|]+ \| ([^|]+) \|$", text, re.M
    ):
        slug, called = match.groups()
        table[slug] = {part.strip() for part in called.split(",") if part.strip()}
    for slug, called in table.items():
        helper_path = readme.parent / f"{slug}.md"
        if not helper_path.is_file():
            continue
        body = helper_path.read_text(encoding="utf-8")
        used_match = re.search(r"^## Used by\n\n(.+)$", body, re.M)
        used = set(SLUG_RE.findall(used_match.group(1))) if used_match else set()
        if used != called:
            errors.append(
                issue("readme-drift",
                      f"README index for {slug} does not match the helper's Used by line")
            )

    for target in LINK_RE.findall(text):
        target = target.strip().split()[0].strip("<>")
        if not target or target.startswith(("#", "http://", "https://", "mailto:")):
            continue
        candidate = target.split("#", 1)[0]
        if candidate and not (readme.parent / candidate).exists():
            errors.append(issue("readme-link", f"README link does not exist: {target}"))

    lowered = EMPHASIS_RE.sub("", text.lower())
    for phrase in ("not a skill", "not publishable", "compose"):
        if phrase not in lowered:
            errors.append(
                issue("readme-contract", f"README must state the helper contract: {phrase}")
            )

    for token in INTERNAL_TOKENS:
        if token in lowered:
            errors.append(issue("generalization", f"Environment-specific token in README: {token}"))
    for token in HYPE_TOKENS:
        if token in lowered:
            errors.append(issue("voice", f"Hype/marketing token in README: {token}"))

    return errors


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", nargs="?", type=Path,
                        default=Path(__file__).resolve().parents[1])
    args = parser.parse_args(argv)

    helpers_dir = args.root / "helpers"
    if not helpers_dir.is_dir():
        print(f"No helpers directory at {helpers_dir}")
        return 1

    failed = 0
    checked = 0
    workflow_slugs = known_workflow_slugs(args.root)

    readme = helpers_dir / "README.md"
    if readme.is_file():
        checked += 1
        errors = validate_readme(readme)
        if errors:
            failed += 1
            print("FAIL helpers/README.md")
            for code, message in errors:
                print(f"  [{code}] {message}")
        else:
            print("PASS helpers/README.md")
    else:
        failed += 1
        print("FAIL helpers/README.md")
        print("  [missing] README.md not found")

    for slug in EXPECTED_HELPERS:
        path = helpers_dir / f"{slug}.md"
        if not path.is_file():
            failed += 1
            print(f"FAIL helpers/{slug}.md")
            print("  [missing] helper file not found")
            continue
        checked += 1
        errors = validate_helper(path, workflow_slugs)
        if errors:
            failed += 1
            print(f"FAIL helpers/{slug}.md")
            for code, message in errors:
                print(f"  [{code}] {message}")
        else:
            print(f"PASS helpers/{slug}.md")

    # A helper file present on disk but not in the contract list is a drift.
    for path in sorted(helpers_dir.glob("*.md")):
        if path.name == "README.md":
            continue
        if path.stem not in EXPECTED_HELPERS:
            failed += 1
            print(f"FAIL helpers/{path.name}")
            print("  [drift] helper file is not in the contract; add it to EXPECTED_HELPERS")

    print(f"\nHelpers: {len(EXPECTED_HELPERS)} · files checked: {checked} · failed: {failed}")
    print("Structure only; product truth, usefulness, and usability remain separate lanes.")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
