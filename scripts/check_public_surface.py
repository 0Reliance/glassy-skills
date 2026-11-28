#!/usr/bin/env python3
"""Check the public user surface: voice, links, media, provenance, and preview honesty."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
import re
import sys

INTERNAL_TOKENS = (
    "localhost", "127.0.0.1", "pozicontrol", "claude-pm2", "pm2-", "tailscale",
    "/mnt/", "host.docker.internal", "d:\\", "c:\\",
)
VOICE_TOKENS = (
    "revolutionary", "game-changer", "unleash", "supercharge", "leverage", "synergy",
    "ai-powered", "next-gen", "seamless", "robust", "blazing", "10x", "magical",
    "transform your", "empower", "finally get organized", "minds that think differently",
)
ARCHITECTURE_TOKENS = (
    "ollama on your computer", "local ollama", "companion popup",
    "glassy is a browser extension", "glassy replaces obsidian",
    "glassy is mobile", "glassy is a notion",
)
REQUIRED_DOCS = (
    "docs/README.md", "docs/start-here.md", "docs/choose-a-workflow.md",
    "docs/how-workflows-work.md", "docs/with-an-agent.md", "docs/evidence.md",
    "docs/showcase.md", "docs/faq.md", "docs/glossary.md",
    "assets/README.md", "assets/MANIFEST.json", "LICENSE",
)
MD_IMAGE_RE = re.compile(r"!\[([^\]]*)\]\(([^)]+)\)")
HTML_IMAGE_RE = re.compile(r"<img\b[^>]*>", re.I)
HTML_LINK_RE = re.compile(r'href="([^"]+)"')


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def public_files(root: Path) -> list[Path]:
    files = [root / "README.md", root / "START-HERE.md", root / "INDEX.md", root / "CONTRIBUTING.md"]
    files += sorted((root / "docs").glob("*.md"))
    files += [root / "assets" / "README.md"]
    return [p for p in files if p.is_file()]


def check_public_surface(root: Path) -> list[str]:
    errors: list[str] = []
    for rel in ("README.md", "START-HERE.md", "INDEX.md", *REQUIRED_DOCS):
        if not (root / rel).is_file():
            errors.append(f"missing public file: {rel}")

    for path in public_files(root):
        text = path.read_text(encoding="utf-8")
        rel = path.relative_to(root).as_posix()
        if not text.startswith(("# ", "<p", "<h1")):
            errors.append(f"{rel}: public page must start with a title or branded header")
        low = text.lower()
        for token in INTERNAL_TOKENS:
            if token in low:
                errors.append(f"{rel}: internal token {token!r}")
        for token in VOICE_TOKENS:
            if token in low:
                errors.append(f"{rel}: forbidden marketing token {token!r}")
        for token in ARCHITECTURE_TOKENS:
            if token in low:
                errors.append(f"{rel}: product-truth violation {token!r}")

    readme = (root / "README.md").read_text(encoding="utf-8")
    if "preview" not in readme.lower():
        errors.append("README must state the preview/evidence boundary")
    if not MD_IMAGE_RE.search(readme) and not HTML_IMAGE_RE.search(readme):
        errors.append("README must include at least one owned media example")

    manifest_path = root / "assets" / "MANIFEST.json"
    if manifest_path.is_file():
        try:
            manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            errors.append(f"assets/MANIFEST.json invalid: {exc}")
            manifest = {}
        records = manifest.get("assets", []) + manifest.get("brand", [])
        manifest_files = {}
        for rec in records:
            rel = rec.get("file", "")
            if not rel:
                errors.append("media manifest entry missing file")
                continue
            path = root / rel
            if not path.is_file():
                errors.append(f"media missing: {rel}")
                continue
            if (rec.get("sha256") or rec.get("output_sha256")) != sha256(path):
                errors.append(f"media hash mismatch: {rel}")
            if path.stat().st_size > 300_000:
                errors.append(f"media over 300 KB for repository display: {rel}")
            manifest_files[rel] = rec
        if len(manifest_files) < 3:
            errors.append("media manifest must contain at least three showcase images")
        if manifest.get("provenance", "").lower().find("project-owned") == -1:
            errors.append("media manifest must state project-owned provenance")
        if not manifest.get("rights"):
            errors.append("media manifest must state the rights boundary")
    else:
        manifest_files = {}

    referenced_images: set[str] = set()
    for path in public_files(root):
        rel = path.relative_to(root).as_posix()
        text = path.read_text(encoding="utf-8")
        for alt, target in MD_IMAGE_RE.findall(text):
            target = target.strip().split()[0].strip("<>")
            if target.startswith(("http://", "https://", "data:")):
                continue
            image_path = (path.parent / target).resolve()
            try:
                image_rel = image_path.relative_to(root.resolve()).as_posix()
            except ValueError:
                errors.append(f"{rel}: image escapes repository: {target}")
                continue
            referenced_images.add(image_rel)
            if not alt.strip():
                errors.append(f"{rel}: image has empty alt text: {target}")
            if not image_path.is_file():
                errors.append(f"{rel}: image missing: {target}")
        for tag in HTML_IMAGE_RE.findall(text):
            src_match = re.search(r'src="([^"]+)"', tag)
            alt_match = re.search(r'alt="([^"]+)"', tag)
            if not alt_match or not alt_match.group(1).strip():
                errors.append(f"{rel}: HTML image missing alt text")
            if src_match and not src_match.group(1).startswith(("http://", "https://", "data:")):
                image_rel = (path.parent / src_match.group(1)).resolve().relative_to(root.resolve()).as_posix()
                referenced_images.add(image_rel)
                if not (root / image_rel).is_file():
                    errors.append(f"{rel}: HTML image missing: {image_rel}")
        for target in HTML_LINK_RE.findall(text):
            if target.startswith(("#", "http://", "https://", "mailto:")):
                continue
            if not (path.parent / target).exists():
                errors.append(f"{rel}: HTML link missing: {target}")

    for image in sorted(referenced_images):
        if image not in manifest_files:
            errors.append(f"referenced image lacks manifest provenance: {image}")

    catalog_path = root / "catalog.json"
    if catalog_path.is_file():
        catalog = json.loads(catalog_path.read_text(encoding="utf-8"))
        count = catalog.get("card_count", 0)
        if count < 1:
            errors.append("catalog has no cards")
        if f"{count} workflows" not in readme:
            errors.append(f"README does not mention the current workflow count ({count})")
    else:
        errors.append("catalog.json missing")

    return errors


def main(root: Path | None = None) -> int:
    root = (root or Path(__file__).resolve().parents[1]).resolve()
    errors = check_public_surface(root)
    if errors:
        print("FAIL public user surface")
        for error in errors:
            print(f"  - {error}")
        return 1
    print("PASS public user surface: pages, voice, links, media, provenance, and preview boundary")
    return 0


if __name__ == "__main__":
    sys.exit(main())
