#!/usr/bin/env python3
"""Validate Glassy workflow cards against the Agent Skills shape and our authoring contract.

This checks static structure only. It does not prove product behavior, user value, or usability.
Requires PyYAML (see requirements.txt).
"""
from __future__ import annotations

import argparse
from datetime import datetime
import re
from pathlib import Path
import sys
from urllib.parse import unquote

import yaml

NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
VERSION_RE = re.compile(r"\bv?\d+\.\d+\.\d+\b")
LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")
INTERNAL_TOKENS = (
    "pozicontrol", "claude-pm2", "pozi100", "pozi200", "localhost",
    "/mnt/", "host.docker.internal", "glassy_tag", "pm2-", "tailscale",
)
HYPE_TOKENS = ("revolutionary", "game-changer", "supercharge", "unleash", "10x", "ai-powered")
STATUSES = {"draft", "agent-tested", "human-tested", "published", "needs-reverify"}
REQUIRED_METADATA = (
    "status", "family", "works_with", "requires", "capabilities", "time_minutes",
    "risk", "owner", "reviewer", "last_verified",
)
REQUIRED_SECTIONS = (
    "Promise", "For", "Works with", "Where in Glassy", "Choose your way", "Before you start",
    "The loop", "You end with", "Customize", "Done when", "Variants", "If it didn't work", "Do not",
)


def issue(code: str, message: str) -> tuple[str, str]:
    return code, message


def has_section(body: str, name: str) -> bool:
    """Accept a Markdown heading or the legacy bold-label form during migration."""
    pattern = re.compile(rf"^(?:#{{1,6}}\s+|\*\*){re.escape(name.lower())}(?:\b|\*\*)")
    return any(pattern.match(line.strip().lower()) for line in body.splitlines())


def validate_card(path: Path) -> list[tuple[str, str]]:
    errors: list[tuple[str, str]] = []
    text = path.read_text(encoding="utf-8")
    match = re.match(r"\A---\s*\n(.*?)\n---\s*\n(.*)\Z", text, re.S)
    if not match:
        return [issue("frontmatter", "Expected YAML frontmatter followed by a Markdown body")]

    try:
        front = yaml.safe_load(match.group(1))
    except yaml.YAMLError as exc:
        return [issue("yaml", f"Invalid YAML: {exc}")]
    if not isinstance(front, dict):
        return [issue("frontmatter", "Frontmatter must be a YAML mapping")]
    body = match.group(2)

    name = front.get("name")
    if not isinstance(name, str) or not name:
        errors.append(issue("name-required", "name is required"))
    else:
        if len(name) > 64 or not NAME_RE.fullmatch(name):
            errors.append(issue("name-format", "name must be <=64 chars of lowercase letters/numbers/hyphens"))
        if name != path.parent.name:
            errors.append(issue("name-folder", f"name {name!r} must match folder {path.parent.name!r}"))

    description = front.get("description")
    if not isinstance(description, str) or not description.strip():
        errors.append(issue("description-required", "description is required"))
    elif len(description) > 1024:
        errors.append(issue("description-length", "description must be <=1024 characters"))

    compatibility = front.get("compatibility")
    if compatibility is not None and (not isinstance(compatibility, str) or len(compatibility) > 500):
        errors.append(issue("compatibility", "compatibility must be a string of <=500 characters"))

    metadata = front.get("metadata")
    if not isinstance(metadata, dict):
        errors.append(issue("metadata-required", "metadata must be a mapping with the Glassy card fields"))
        metadata = {}
    for key in REQUIRED_METADATA:
        if key not in metadata or metadata[key] in (None, ""):
            errors.append(issue("metadata-field", f"metadata.{key} is required"))
    for key, value in metadata.items():
        if not isinstance(key, str) or not isinstance(value, str):
            errors.append(issue("metadata-type", "metadata keys and values must be strings"))
            break

    works_with = metadata.get("works_with")
    if works_with is not None:
        environments = [x.strip() for x in str(works_with).split(",") if x.strip()]
        if not environments or any(x not in {"cloud", "self-host"} for x in environments):
            errors.append(issue("environment", "metadata.works_with must be a comma-separated list containing only cloud and/or self-host"))

    status = metadata.get("status")
    if status is not None and status not in STATUSES:
        errors.append(issue("status", f"status must be one of {sorted(STATUSES)}"))
    time_minutes = metadata.get("time_minutes")
    if time_minutes is not None:
        try:
            if int(time_minutes) <= 0:
                raise ValueError
        except (TypeError, ValueError):
            errors.append(issue("time", "metadata.time_minutes must be a positive integer string"))
    verified = metadata.get("last_verified")
    if verified:
        try:
            datetime.strptime(str(verified), "%Y-%m-%d")
        except ValueError:
            errors.append(issue("date", "metadata.last_verified must be YYYY-MM-DD"))

    for section in REQUIRED_SECTIONS:
        if not has_section(body, section):
            errors.append(issue("section", f"Missing required section: {section}"))
    customize = re.search(r"## Customize\n(.*?)(?=\n## |\Z)", body, re.S)
    if not customize or "access / presentation" not in customize.group(1).lower():
        errors.append(issue("accessibility", "Customize must include an explicit Access / presentation option"))

    if len(body.splitlines()) > 500:
        errors.append(issue("length", "SKILL.md body must stay under 500 lines; move detail to references"))
    for token in INTERNAL_TOKENS:
        if token in body.lower():
            errors.append(issue("generalization", f"Internal/environment-specific token in body: {token}"))
    for token in HYPE_TOKENS:
        if token in body.lower():
            errors.append(issue("voice", f"Hype/marketing token in instructional body: {token}"))
    version = VERSION_RE.search(body)
    if version:
        errors.append(issue("version", f"Version-specific claim in body: {version.group(0)}; keep verification dates in TESTED.md"))

    requires = str(metadata.get("requires", "")).lower()
    if "agent" in requires and not (path.parent / "prompt.md").is_file():
        errors.append(issue("agent-prompt", "Agent-assisted cards require prompt.md"))
    if status not in (None, "draft") and not (path.parent / "TESTED.md").is_file():
        errors.append(issue("tested", f"Status {status} requires TESTED.md evidence"))

    for target in LINK_RE.findall(body):
        target = target.strip().split()[0].strip("<>")
        if not target or target.startswith(("#", "http://", "https://", "mailto:", "data:")):
            continue
        target = unquote(target.split("#", 1)[0])
        if not target or Path(target).is_absolute():
            continue
        if not (path.parent / target).exists():
            errors.append(issue("link", f"Relative link does not exist: {target}"))

    return errors


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", nargs="?", type=Path, default=Path(__file__).resolve().parents[1])
    args = parser.parse_args(argv)
    cards = sorted(args.root.glob("skills/**/SKILL.md")) if args.root.is_dir() else []
    if not cards:
        print(f"No SKILL.md cards found under {args.root / 'skills'}; static suite is valid but empty.")
        return 0

    failed = 0
    for card in cards:
        errors = validate_card(card)
        rel = card.relative_to(args.root)
        if errors:
            failed += 1
            print(f"FAIL {rel}")
            for code, message in errors:
                print(f"  [{code}] {message}")
        else:
            print(f"PASS {rel}")
    print(f"\nCards: {len(cards)} · passed: {len(cards) - failed} · failed: {failed}")
    print("Static validation only; product, agent, accessibility, and human evidence lanes remain separate.")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
