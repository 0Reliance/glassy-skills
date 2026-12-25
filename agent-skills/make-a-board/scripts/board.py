#!/usr/bin/env python3
"""Build, check, publish and refresh a Glassy board. Python 3.9+, nothing to install.

  board.py build  BOARD.html DATA.json OUT.html     put the data into the page
  board.py check  OUT.html                          look for what stops a board, or misleads
  board.py look   OUT.html                          take pictures at four sizes, with Chrome or Edge
  board.py notes  [--tag TAG] [--out notes.json]    list notes: id, title, tags, author, dates
  board.py publish OUT.html --title T --id-file F   first time: create. After that: update its page, keep title and tags

notes and publish need two environment variables:
  GLASSY_URL   the address of the Glassy, for example https://glassy.example.com
  GLASSY_KEY   the agent's own named key. It is read from the environment and never printed.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import urllib.error
import urllib.request
from pathlib import Path

SLOT = "/*DATA*/"
LIMIT = 100_000
DATA_RE = re.compile(r'<script type="application/json" id="data">(.*?)</script>', re.S)


def build(page: str, data: dict) -> str:
    if page.count(SLOT) != 1:
        raise ValueError(f"the page needs exactly one {SLOT} slot, found {page.count(SLOT)}")
    # "<" is escaped so that no note text can close the script block.
    return page.replace(SLOT, json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c"))


def strings(value):
    if isinstance(value, str):
        yield value
    elif isinstance(value, dict):
        for v in value.values():
            yield from strings(v)
    elif isinstance(value, list):
        for v in value:
            yield from strings(v)


def check(page: str, example: bool = False) -> tuple[list[str], list[str]]:
    """Returns (problems, warnings). A problem means: do not publish."""
    bad, warn = [], []
    if not page.lstrip().lower().startswith("<!doctype html"):
        bad.append("the page must start with <!doctype html>")
    if len(page) > LIMIT:
        bad.append(f"{len(page)} characters; Glassy takes {LIMIT}")
    if 'name="viewport"' not in page:
        bad.append("no viewport tag, so phones will show it tiny")
    if SLOT in page:
        bad.append("the data slot is still empty: run build first")
    urls = {u for u in re.findall(r"https?://[^\s\"'<>)\\]+", page) if not u.startswith("http://www.w3.org/")}
    for u in sorted(urls):
        bad.append(f"outside address {u}: one that this Glassy does not allow stops the whole board")
    if re.search(r"<(script|link)\b[^>]*\b(src|href)=", page, re.I):
        bad.append("loads a script or stylesheet from a file: put it in the page")
    m = DATA_RE.search(page)
    if m:
        try:
            data = json.loads(m.group(1))
        except json.JSONDecodeError as exc:
            return bad + [f"the data is not valid JSON: {exc}"], warn
        if not str(data.get("source", "")).strip():
            bad.append("no source line: say who wrote it, when, and from what")
        text = " ".join(strings(data))
        if not example and ("EXAMPLE" in text or "is made up" in text):
            bad.append("example data is still in it")
    elif not example:
        warn.append("no data block found; check by eye that the page carries a source line")
    if "prefers-reduced-motion" not in page and re.search(r"animation|transition", page):
        warn.append("it moves, but does not respect reduced motion")
    if ":focus-visible" not in page and re.search(r"<button|onclick", page):
        warn.append("no visible keyboard focus")
    return bad, warn


def browser() -> str | None:
    """A Chrome, Edge or Chromium already on this computer. BOARD_BROWSER wins if it is set."""
    names = ["google-chrome", "chromium", "chromium-browser", "microsoft-edge", "chrome", "msedge"]
    paths = ["/Applications/Google Chrome.app/Contents/MacOS/Google Chrome", "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge"]
    for root in filter(None, (os.environ.get(k) for k in ("PROGRAMFILES", "PROGRAMFILES(X86)", "LOCALAPPDATA"))):
        paths += [os.path.join(root, "Google", "Chrome", "Application", "chrome.exe"), os.path.join(root, "Microsoft", "Edge", "Application", "msedge.exe")]
    found = [os.environ.get("BOARD_BROWSER")] + [shutil.which(n) for n in names] + [p for p in paths if os.path.isfile(p)]
    return next((f for f in found if f), None)


# The room a board really gets: the full view in a 1440 and a 2560 pixel wide window, a small
# window, and a phone.
LOOKS = (("laptop", 1320, 735), ("monitor", 2440, 1140), ("small-window", 1015, 710), ("phone", 390, 1600))


def look(page: Path) -> int:
    exe = browser()
    if not exe:
        print("No Chrome or Edge found. Open the page yourself, or tell the person you have not seen it.")
        return 1
    page = page.resolve()
    made = 0
    for name, w, h in LOOKS:
        out = page.with_name(f"{page.stem}-{name}.png")
        out.unlink(missing_ok=True)
        with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
            # A frame of the exact size, because browsers refuse very narrow windows.
            frame = Path(tmp) / "frame.html"
            frame.write_text(f'<body style="margin:0;background:#888"><iframe src="{page.as_uri()}" style="border:0;width:{w}px;height:{h}px"></iframe>', encoding="utf-8")
            subprocess.run([exe, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--no-first-run", f"--user-data-dir={tmp}/profile",
                            "--virtual-time-budget=4000", f"--window-size={max(w, 600)},{h}", f"--screenshot={out}", frame.as_uri()],
                           stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=90, check=False)
        if out.is_file():
            made += 1
            print(f"look at {out}  ({w} by {h})")
    if made < len(LOOKS):
        print("Some pictures were not made. Tell the person which sizes you have not seen.")
    return 0 if made == len(LOOKS) else 1


class Glassy:
    """The few calls a board needs, over Glassy's MCP address."""

    def __init__(self):
        url, key = os.environ.get("GLASSY_URL", ""), os.environ.get("GLASSY_KEY", "")
        if not url or not key:
            sys.exit("Set GLASSY_URL and GLASSY_KEY first.")
        local = re.match(r"http://(127\.0\.0\.1|\[::1\]|local" r"host)(:|/|$)", url)
        if not url.startswith("https://") and not local:
            sys.exit("GLASSY_URL must be https, so the key is not sent in the open.")
        self.url, self.key, self.n, self.session = url.rstrip("/") + "/mcp", key, 0, None
        self.rpc("initialize", {"protocolVersion": "2025-03-26", "capabilities": {}, "clientInfo": {"name": "make-a-board", "version": "1"}})

    def rpc(self, method: str, params: dict) -> dict:
        self.n += 1
        head = {"Authorization": f"Bearer {self.key}", "Content-Type": "application/json", "Accept": "application/json, text/event-stream"}
        if self.session:
            head["Mcp-Session-Id"] = self.session
        body = json.dumps({"jsonrpc": "2.0", "id": self.n, "method": method, "params": params}).encode()
        try:
            with urllib.request.urlopen(urllib.request.Request(self.url, body, head), timeout=60) as r:
                self.session = r.headers.get("Mcp-Session-Id") or self.session
                text = r.read().decode()
        except urllib.error.HTTPError as exc:
            sys.exit(f"Glassy answered {exc.code} to {method}.")
        except urllib.error.URLError as exc:
            sys.exit(f"Could not reach Glassy: {exc.reason}")
        events = [line[5:] for line in text.splitlines() if line.startswith("data:")]
        reply = json.loads(events[-1] if events else text)
        if "error" in reply:
            sys.exit(f"Glassy refused {method}: {reply['error'].get('message')}")
        return reply["result"]

    def call(self, tool: str, args: dict):
        result = self.rpc("tools/call", {"name": tool, "arguments": args})
        text = (result.get("content") or [{}])[0].get("text", "")
        if result.get("isError"):
            sys.exit(f"{tool} failed: {text[:400]}")
        try:
            return json.loads(text)
        except json.JSONDecodeError:
            return text


def notes(g: Glassy, tag: str | None) -> list[dict]:
    out, cursor, seen = [], None, set()
    while True:
        args = {"limit": 100, **({"tag": tag} if tag else {}), **({"cursor": cursor} if cursor else {})}
        got = g.call("glassy_list_notes", args)
        rows = got if isinstance(got, list) else got.get("results") or []
        fresh = [r for r in rows if r["sourceId"] not in seen]
        for r in fresh:
            seen.add(r["sourceId"])
            out.append({"id": r["sourceId"], **{k: r.get(k) for k in ("title", "type", "tags", "createdBy", "createdAt", "updatedAt")}})
        cursor = rows[-1].get("createdAt") if rows else None
        if len(rows) < 100 or not fresh or not cursor:
            return out


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="do", required=True)
    b = sub.add_parser("build"); b.add_argument("page"); b.add_argument("data"); b.add_argument("out")
    c = sub.add_parser("check"); c.add_argument("page"); c.add_argument("--example", action="store_true", help="allow example data")
    k = sub.add_parser("look"); k.add_argument("page")
    n = sub.add_parser("notes"); n.add_argument("--tag"); n.add_argument("--out", default="notes.json")
    u = sub.add_parser("publish"); u.add_argument("page"); u.add_argument("--title", required=True); u.add_argument("--id-file", required=True)
    u.add_argument("--tags", default="board"); u.add_argument("--example", action="store_true", help="allow example data")
    a = p.parse_args()

    if a.do == "build":
        page = build(Path(a.page).read_text(encoding="utf-8"), json.loads(Path(a.data).read_text(encoding="utf-8")))
        Path(a.out).write_text(page, encoding="utf-8")
        print(f"built {a.out}, {len(page)} characters")
        return 0
    if a.do == "look":
        return look(Path(a.page))
    if a.do == "notes":
        rows = notes(Glassy(), a.tag)
        Path(a.out).write_text(json.dumps(rows, ensure_ascii=False, indent=1), encoding="utf-8")
        print(f"{len(rows)} notes written to {a.out}")
        return 0

    page = Path(a.page).read_text(encoding="utf-8")
    bad, warn = check(page, a.example)
    for w in warn:
        print("look at:", w)
    for x in bad:
        print("fix:", x)
    if bad:
        return 1
    if a.do == "check":
        print("ready")
        return 0

    idf, g = Path(a.id_file), Glassy()
    if idf.is_file() and idf.read_text().strip():
        # The same id every time: one board that changes, never a new copy each morning.
        note_id = idf.read_text().strip()
        got = g.call("glassy_note_update", {"id": note_id, "content": page})
        verb = "updated"
    else:
        got = g.call("glassy_note_create", {"title": a.title, "type": "canvas", "content": page, "tags": [t.strip() for t in a.tags.split(",") if t.strip()]})
        note_id = got.get("id") or (got.get("note") or {}).get("id")
        if not note_id:
            sys.exit(f"Created, but no id came back: {str(got)[:300]}")
        idf.write_text(note_id)
        verb = "created"
    blocked = re.findall(r"CANVAS_[A-Z_]+", json.dumps(got))
    if blocked:
        print("Glassy warned:", ", ".join(sorted(set(blocked))))
        return 1
    print(f"{verb}: /#/canvas/{note_id}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
