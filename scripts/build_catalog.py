#!/usr/bin/env python3
"""Generate the local human/agent catalogs from SKILL.md metadata.

The output deliberately includes draft cards because this is an authoring workspace. Every output
carries that status; no generated surface presents source review as a successful execution.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import re
import sys

import yaml


def extract_promise(body: str) -> str | None:
    match = re.search(r"(?:^|\n)(?:##\s+Promise\s*\n+|\*\*Promise\*\*\s*[—-]\s*)([^\n]+)", body)
    if not match:
        return None
    return match.group(1).strip().strip('"').strip()


def read_card(path: Path, root: Path) -> dict:
    text = path.read_text(encoding="utf-8")
    match = re.match(r"\A---\s*\n(.*?)\n---\s*\n", text, re.S)
    if not match:
        raise ValueError(f"{path}: missing frontmatter")
    front = yaml.safe_load(match.group(1)) or {}
    body = text[match.end():]
    metadata = front.get("metadata") or {}
    rel = path.relative_to(root).as_posix()
    record = {
        "name": front.get("name"),
        "description": front.get("description"),
        "promise": extract_promise(body) or front.get("description"),
        "path": rel,
        "family": str(metadata.get("family", "")),
        "status": str(metadata.get("status", "draft")),
        "works_with": [x for x in str(metadata.get("works_with", "")).split(",") if x],
        "requires": [x for x in str(metadata.get("requires", "")).split(",") if x and x != "none"],
        "capabilities": [x for x in str(metadata.get("capabilities", "")).split(",") if x],
        "time_minutes": int(metadata.get("time_minutes", "0")),
        "risk": str(metadata.get("risk", "")),
        "owner": str(metadata.get("owner", "")),
        "reviewer": str(metadata.get("reviewer", "")),
        "last_verified": str(metadata.get("last_verified", "")),
        "prompt": (path.parent / "prompt.md").relative_to(root).as_posix() if (path.parent / "prompt.md").is_file() else None,
        "evidence": (path.parent / "TESTED.md").relative_to(root).as_posix() if (path.parent / "TESTED.md").is_file() else None,
    }
    if not record["name"] or not record["description"]:
        raise ValueError(f"{path}: name and description are required")
    return record


def render(cards: list[dict]) -> dict[str, str]:
    catalog = {
        "schema": "glassy-skills.catalog/v1",
        "audience": "public preview and agent discovery",
        "publication": "Preview library. Contains drafts; status is not evidence of a successful run.",
        "card_count": len(cards),
        "cards": cards,
    }
    lines = [
        "# Workflow library",
        "",
        "> **Preview catalog.** Every card is in draft while its evidence is collected. Open the card's `TESTED.md` to see what has run and what has not.",
        "",
        f"**{len(cards)} workflows**, grouped by what you want to finish. New here? Start with [START-HERE.md](START-HERE.md) or the [guide](docs/README.md).",
        "",
    ]
    families = sorted({c["family"] for c in cards})
    for family in families:
        lines += [f"## {family.replace('-', ' ').title()}", "", "| Workflow | Use it for | Environment | Needs | Status |", "|---|---|---|---|---|"]
        for c in sorted((x for x in cards if x["family"] == family), key=lambda x: x["name"]):
            env = ", ".join(c["works_with"])
            req = ", ".join(c["requires"]) or "none"
            lines.append(f"| [{c['name']}]({c['path']}) | {c['promise']} | {env} | {req} | {c['status']} |")
        lines.append("")
    lines += [
        "## Adjacent collections",
        "",
        "- [Universal helpers](helpers/README.md) — reusable building blocks, not standalone skill claims",
        "- [Integrations](integrations/README.md) — source-backed connections and their boundaries",
        "- [Context kits](kits/README.md) — composed routes for different current situations",
        "",
    ]

    llms = [
        "# Glassy Skills & Workflows",
        "",
        "> Dual-audience workflow library for Glassy. This preview catalog contains drafts. Read each card's TESTED.md and do not describe source review as a successful execution. Check the running Glassy /api/capabilities before acting.",
        "",
        "## Start",
        "- Human guide: docs/start-here.md",
        "- Workflow chooser: docs/choose-a-workflow.md",
        "- Agent use: docs/with-an-agent.md",
        "- Evidence: docs/evidence.md",
        "",
        "## Selection",
        "- Route by current goal, environment, starting material, time, agent/people permissions, approval boundary, and stated access needs.",
        "- Use the card's default unless a stated condition changes the route. Do not infer identity or learning styles.",
        "- Use prompt.md when an agent participates. Read the artifact back and record cleanup.",
        "",
        "## Cards",
        "",
    ]
    for c in sorted(cards, key=lambda x: (x["family"], x["name"])):
        llms += [
            f"### {c['name']}",
            f"- Path: {c['path']}",
            f"- Family: {c['family']}",
            f"- Status: {c['status']}",
            f"- Works with: {', '.join(c['works_with'])}",
            f"- Requires: {', '.join(c['requires']) or 'none'}",
            f"- Capabilities: {', '.join(c['capabilities'])}",
            f"- Evidence: {c['evidence'] or 'missing'}",
            f"- Prompt: {c['prompt'] or 'not agent-assisted'}",
            f"- Use when: {c['description']}",
            "",
        ]
    llms += [
        "## Adjacent collections",
        "- helpers/README.md — reusable procedures for capability checks, evidence, safety, accessibility, and cleanup",
        "- integrations/catalog.json — source-backed integration support and prerequisites",
        "- kits/README.md — composed user-context routes",
        "",
    ]
    return {
        "catalog.json": json.dumps(catalog, indent=2, ensure_ascii=False) + "\n",
        "INDEX.md": "\n".join(lines),
        "llms.txt": "\n".join(llms),
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", nargs="?", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--check", action="store_true", help="Fail if generated outputs differ from disk")
    args = parser.parse_args(argv)
    root = args.root.resolve()
    paths = sorted(root.glob("skills/**/SKILL.md"))
    cards = [read_card(path, root) for path in paths]
    names = [c["name"] for c in cards]
    duplicates = sorted({n for n in names if names.count(n) > 1})
    if duplicates:
        print(f"Duplicate skill names: {duplicates}", file=sys.stderr)
        return 1
    outputs = render(cards)
    stale = [name for name, content in outputs.items() if not (root / name).is_file() or (root / name).read_text(encoding="utf-8") != content]
    if args.check:
        if stale:
            print(f"Generated catalogs stale/missing: {stale}", file=sys.stderr)
            return 1
        print(f"Generated catalogs current: {len(cards)} cards")
        return 0
    for name, content in outputs.items():
        (root / name).write_text(content, encoding="utf-8")
    print(f"Generated {', '.join(outputs)} from {len(cards)} cards")
    return 0


if __name__ == "__main__":
    sys.exit(main())
