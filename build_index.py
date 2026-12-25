#!/usr/bin/env python3
"""Writes INDEX.md and AUTHORS.md from manifest.json and authors.json.

Also checks that every file in scripts/ is listed and matches its SHA-256. Run it after
changing authors.json: python3 build_index.py
"""

import hashlib
import json
import re
from collections import defaultdict
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).parent


def text(s):
    """Markdown that shows `s` literally, inside a table or a heading."""
    return re.sub(r"([\\`*_\[\]<>|~#^$&@])", r"\\\1", s)


def link(label, url):
    return f"[{text(label)}]({url})"


def script_link(file):
    return link(file, "scripts/" + quote(file))


def source_link(entry):
    url = entry["sources"][0]["url"]
    label = "Wayback Machine" if "web.archive.org" in url else "DiscMaster" if "discmaster" in url else "Source"
    return link(label, quote(url, safe=":/%?=&~+,;@!"))


def check(manifest, authors):
    listed = {e["file"]: e["sha256"] for e in manifest}
    found = {p.relative_to(ROOT / "scripts").as_posix(): p for p in (ROOT / "scripts").rglob("*") if p.is_file()}
    problems = [f"not in the manifest: {f}" for f in found.keys() - listed.keys()]
    problems += [f"missing: {f}" for f in listed.keys() - found.keys()]
    problems += [f"unknown file in authors.json: {f}" for f in authors.keys() - listed.keys()]
    problems += [
        f"changed: {f}"
        for f, p in found.items()
        if f in listed and hashlib.sha256(p.read_bytes()).hexdigest() != listed[f]
    ]
    if problems:
        raise SystemExit("\n".join(sorted(problems)))


def index(manifest, authors):
    rows = [
        f"| {script_link(e['file'])} | {text(', '.join(authors.get(e['file'], [])))} | {source_link(e)} |"
        for e in manifest
    ]
    return "\n".join(
        [
            "# Scripts",
            "",
            f"All {len(manifest)} files, by name. See also the [list by author](AUTHORS.md). "
            "An empty author means the file doesn't say, or we haven't spotted it.",
            "",
            "| File | Author | Found at |",
            "|---|---|---|",
            *rows,
            "",
        ]
    )


def author_list(manifest, authors):
    by_author = defaultdict(list)
    for e in manifest:
        for name in authors.get(e["file"], []):
            by_author[name].append(e["file"])
    key = lambda name: re.sub(r"[\W_]", "", name).lower()
    out = [
        "# Authors",
        "",
        f"The {len(by_author)} names credited in {len(authors)} of the {len(manifest)} files. "
        "The names come from the files themselves, and a person may appear under more than one. "
        "See also the [list by script](INDEX.md).",
        "",
    ]
    for name in sorted(by_author, key=key):
        out += [f"## {text(name)}", "", *(f"- {script_link(f)}" for f in by_author[name]), ""]
    return "\n".join(out)


def main():
    manifest = json.loads((ROOT / "manifest.json").read_text("utf-8"))
    authors = json.loads((ROOT / "authors.json").read_text("utf-8"))
    check(manifest, authors)
    manifest.sort(key=lambda e: (e["file"].lower(), e["file"]))
    (ROOT / "INDEX.md").write_text(index(manifest, authors), "utf-8")
    (ROOT / "AUTHORS.md").write_text(author_list(manifest, authors), "utf-8")


if __name__ == "__main__":
    main()
