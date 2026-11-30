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


def _flat(text: str) -> str:
    return re.sub(r"\s+", " ", text).strip()


def _first_sentence(text: str) -> str:
    text = _flat(text)
    match = re.match(r"(.+?\.)(?:\s|$)", text)
    return match.group(1) if match else text


def _evidence_status(tested: str) -> tuple[str, str]:
    """Return (status, note) read from a TESTED.md. Nothing here is invented: it is what the file says."""
    match = re.search(r"\*\*Decision and date:\*\*\s*([^.:\n]+)", tested)
    status = _flat(match.group(1)) if match else "no decision recorded"
    note = ""
    studio = re.search(r"^## Studio run, (\d{4}-\d{2}-\d{2})", tested, re.M)
    not_run = re.search(r"^- Not run: (.+)$", tested, re.M)
    if studio and not_run:
        note = f"Checked in part in a studio run on {studio.group(1)}. Not run: {_flat(not_run.group(1)).rstrip('.')}."
    return status, note


def _evidence_paths(folder: Path, root: Path) -> dict:
    return {
        "prompt": (folder / "prompt.md").relative_to(root).as_posix() if (folder / "prompt.md").is_file() else None,
        "evidence": (folder / "TESTED.md").relative_to(root).as_posix() if (folder / "TESTED.md").is_file() else None,
    }


def read_template(folder: Path, root: Path) -> dict:
    readme = folder / "README.md"
    if not readme.is_file():
        raise ValueError(f"{folder}: a template folder needs a README.md")
    text = readme.read_text(encoding="utf-8")
    title = re.search(r"^# (.+)$", text, re.M)
    use = re.search(r"\*\*For:\*\*\s*(.+?)\n\s*\n", text, re.S)
    works = re.search(r"^## Works with\s*\n+(.+?)\n\s*\n", text, re.S | re.M)
    if not title or not use or not works:
        raise ValueError(f"{readme}: needs a title, a **For:** paragraph and a Works with section")
    tested_path = folder / "TESTED.md"
    tested = tested_path.read_text(encoding="utf-8") if tested_path.is_file() else ""
    status, note = _evidence_status(tested) if tested else ("no TESTED.md", "")
    return {
        "name": folder.name,
        "title": title.group(1).strip(),
        "kind": "template",
        "path": readme.relative_to(root).as_posix(),
        "status": status,
        "evidence_note": note,
        "not_yet_used_by_a_person": "not yet used by a person" in tested.lower(),
        "works_with": _first_sentence(works.group(1)),
        "use_when": _flat(use.group(1)),
        **_evidence_paths(folder, root),
    }


def read_kit(folder: Path, root: Path) -> dict:
    readme = folder / "README.md"
    if not readme.is_file():
        raise ValueError(f"{folder}: a kit folder needs a README.md")
    text = readme.read_text(encoding="utf-8")
    title = re.search(r"^# (.+)$", text, re.M)
    if not title:
        raise ValueError(f"{readme}: needs a title")
    status = re.search(r"\*\*Status:\s*([^.*\n]+)", text)
    return {
        "name": folder.name,
        "title": title.group(1).strip(),
        "kind": "kit",
        "path": readme.relative_to(root).as_posix(),
        "status": _flat(status.group(1)) if status else "no status recorded",
    }


def read_agent_skill(path: Path, root: Path) -> dict:
    text = path.read_text(encoding="utf-8")
    match = re.match(r"\A---\s*\n(.*?)\n---\s*\n", text, re.S)
    if not match:
        raise ValueError(f"{path}: missing frontmatter")
    front = yaml.safe_load(match.group(1)) or {}
    if not front.get("name") or not front.get("description"):
        raise ValueError(f"{path}: name and description are required")
    works = re.search(r"\*\*Works with:\*\*\s*(.+?)\n\s*\n", text, re.S)
    tested_path = path.parent / "TESTED.md"
    tested = tested_path.read_text(encoding="utf-8") if tested_path.is_file() else ""
    status, note = _evidence_status(tested) if tested else ("no TESTED.md", "")
    return {
        "name": front["name"],
        "kind": "agent-skill",
        "path": path.relative_to(root).as_posix(),
        "status": status,
        "evidence_note": note,
        "works_with": _first_sentence(works.group(1)) if works else "",
        "use_when": re.sub(r"^Use when\s+", "", _flat(str(front["description"])), flags=re.I),
        **_evidence_paths(path.parent, root),
    }


def collection_folders(root: Path, collection: str) -> list[Path]:
    base = root / collection
    if not base.is_dir():
        return []
    return sorted(p for p in base.iterdir() if p.is_dir() and not p.name.startswith("."))


def missing_collection_entries(root: Path) -> list[str]:
    """Folders under templates/ and agent-skills/ that the generated catalog.json or llms.txt does not list."""
    problems: list[str] = []
    try:
        data = json.loads((root / "catalog.json").read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        return [f"catalog.json unreadable: {exc}"]
    llms = (root / "llms.txt").read_text(encoding="utf-8") if (root / "llms.txt").is_file() else ""
    listed = {
        "templates": {e["path"] for e in data.get("templates", [])},
        "agent-skills": {e["path"] for e in data.get("agent_skills", [])},
        "kits": {e["path"] for e in data.get("kits", [])},
    }
    for folder in collection_folders(root, "kits"):
        rel = (folder / "README.md").relative_to(root).as_posix()
        if rel not in listed["kits"]:
            problems.append(f"{rel} missing from catalog.json")
    for collection, entry_file in (("templates", "README.md"), ("agent-skills", "SKILL.md")):
        for folder in collection_folders(root, collection):
            rel = (folder / entry_file).relative_to(root).as_posix()
            if rel not in listed[collection]:
                problems.append(f"{rel} missing from catalog.json")
            if f"- Path: {rel}" not in llms:
                problems.append(f"{rel} missing from llms.txt")
    return problems


def render(cards: list[dict], templates: list[dict] | None = None, agent_skills: list[dict] | None = None, kits: list[dict] | None = None) -> dict[str, str]:
    templates = templates or []
    agent_skills = agent_skills or []
    kits = kits or []
    # Say "no person has used one yet" only while every template's TESTED.md says so.
    person_note = (
        " No person has yet used a template on their own data."
        if templates and all(t["not_yet_used_by_a_person"] for t in templates)
        else ""
    )
    catalog = {
        "schema": "glassy-skills.catalog/v1",
        "audience": "public preview and agent discovery",
        "publication": "Preview library. The workflow cards are drafts. Templates and agent skills carry the status their own TESTED.md records."
        + person_note
        + " Status is not evidence of a successful run: read each TESTED.md.",
        "card_count": len(cards),
        "cards": cards,
        "template_count": len(templates),
        "templates": templates,
        "agent_skill_count": len(agent_skills),
        "agent_skills": agent_skills,
        "kit_count": len(kits),
        "kits": kits,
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
    if templates:
        lines += [
            "## Self-reliance templates",
            "",
            f"**{len(templates)} templates.** The status in the last column is copied from each template's `TESTED.md`; an agent run on a test Glassy is not the same as proven for your setup.{person_note}",
            "",
            "| Template | Use it when | Works with | Status |",
            "|---|---|---|---|",
        ]
        for t in templates:
            lines.append(f"| [{t['title']}]({t['path']}) | {t['use_when']} | {t['works_with']} | {t['status']} ([TESTED.md]({t['evidence']})) |")
        lines.append("")
    if agent_skills:
        lines += [
            "## Agent skills",
            "",
            "Skills an agent installs. Status is copied from each skill's `TESTED.md`.",
            "",
            "| Skill | Use it when | Works with | Status |",
            "|---|---|---|---|",
        ]
        for s in agent_skills:
            status = s["status"] + (f". {s['evidence_note']}" if s["evidence_note"] else "")
            lines.append(f"| [{s['name']}]({s['path']}) | {s['use_when']} | {s['works_with']} | {status} ([TESTED.md]({s['evidence']})) |")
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
    if templates:
        llms += [
            "## Templates",
            f"{len(templates)} self-reliance templates (notes, a board, a filled example and an agent prompt). Status is copied from each TESTED.md.{person_note}",
            "",
        ]
        for t in templates:
            llms += [
                f"### {t['name']}",
                f"- Path: {t['path']}",
                f"- Kind: template",
                f"- Status: {t['status']}" + (f". {t['evidence_note']}" if t["evidence_note"] else ""),
                f"- Works with: {t['works_with']}",
                f"- Evidence: {t['evidence'] or 'missing'}",
                f"- Prompt: {t['prompt'] or 'not agent-assisted'}",
                f"- Use when: {t['use_when']}",
                "",
            ]
    if agent_skills:
        llms += [
            "## Agent skills",
            f"{len(agent_skills)} skill an agent installs. Status is copied from each TESTED.md." if len(agent_skills) == 1 else f"{len(agent_skills)} skills an agent installs. Status is copied from each TESTED.md.",
            "",
        ]
        for s in agent_skills:
            llms += [
                f"### {s['name']}",
                f"- Path: {s['path']}",
                f"- Kind: agent skill",
                f"- Status: {s['status']}" + (f". {s['evidence_note']}" if s["evidence_note"] else ""),
                f"- Works with: {s['works_with']}",
                f"- Evidence: {s['evidence'] or 'missing'}",
                f"- Use when: {s['use_when']}",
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
    try:
        templates = [read_template(folder, root) for folder in collection_folders(root, "templates")]
        agent_skills = [
            read_agent_skill(folder / "SKILL.md", root)
            for folder in collection_folders(root, "agent-skills")
            if (folder / "SKILL.md").is_file()
        ]
        skill_less = [f.name for f in collection_folders(root, "agent-skills") if not (f / "SKILL.md").is_file()]
        kits = [read_kit(folder, root) for folder in collection_folders(root, "kits")]
    except ValueError as exc:
        print(str(exc), file=sys.stderr)
        return 1
    if skill_less:
        print(f"agent-skills folders without a SKILL.md: {skill_less}", file=sys.stderr)
        return 1
    outputs = render(cards, templates, agent_skills, kits)
    stale = [name for name, content in outputs.items() if not (root / name).is_file() or (root / name).read_text(encoding="utf-8") != content]
    if args.check:
        if stale:
            print(f"Generated catalogs stale/missing: {stale}", file=sys.stderr)
            return 1
        print(f"Generated catalogs current: {len(cards)} cards, {len(templates)} templates, agent skills: {len(agent_skills)}")
        return 0
    for name, content in outputs.items():
        (root / name).write_text(content, encoding="utf-8")
    print(f"Generated {', '.join(outputs)} from {len(cards)} cards, {len(templates)} templates, agent skills: {len(agent_skills)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
