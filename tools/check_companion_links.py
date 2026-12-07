#!/usr/bin/env python3
# Copyright 2026 Saudi Agentic AI Entrepreneurship Academy contributors
# Licensed under the Apache License, Version 2.0
"""Check that every link from this repository into Riyada or Bayan points to a file or folder that exists.

    python3 tools/check_companion_links.py --riyada ../riyada --bayan ../bayan

The Academy links to its companion repositories and never copies them, so a file renamed there breaks a link
here without any check noticing. This reads every Markdown, HTML, JSON and Python file, finds links of the form
github.com/malenezi/<riyada|bayan>/(blob|tree)/main/<path>, and looks for <path> in a local checkout.
A companion whose checkout is not given is skipped and said so. Links to another branch or tag are reported:
the integration rule is to link to main. Standard library only.
"""
import argparse
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SKIP = {".git", "node_modules", "__pycache__", "pages"}
SUFFIXES = {".md", ".html", ".json", ".py", ".yml", ".cff"}
LINK = re.compile(r"github\.com/malenezi/(riyada|bayan)/(blob|tree)/([^/\s)\"'#>`]+)/([^\s)\"'#>`?]*)")


def links():
    for path in sorted(ROOT.rglob("*")):
        if path.suffix not in SUFFIXES or not path.is_file() or SKIP & set(path.relative_to(ROOT).parts):
            continue
        text = path.read_text(encoding="utf-8", errors="replace")
        for m in LINK.finditer(text):
            yield path.relative_to(ROOT), text.count("\n", 0, m.start()) + 1, m.group(1), m.group(3), m.group(4).rstrip(".,;:")


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--riyada", help="path to a checkout of github.com/malenezi/riyada")
    ap.add_argument("--bayan", help="path to a checkout of github.com/malenezi/bayan")
    args = ap.parse_args(argv)
    roots = {}
    for name in ("riyada", "bayan"):
        given = getattr(args, name)
        if given and (pathlib.Path(given) / "README.md").is_file():
            roots[name] = pathlib.Path(given)
        else:
            print("%s: skipped (no checkout given or found at %s)" % (name, given))
    checked, problems = 0, []
    for src, line, repo, ref, target in links():
        if repo not in roots:
            continue
        checked += 1
        if ref != "main":
            problems.append("%s:%d: link to %s at '%s', not main: %s" % (src, line, repo, ref, target))
        elif target and not (roots[repo] / target).exists():
            problems.append("%s:%d: %s has no %s" % (src, line, repo, target))
    for p in problems:
        print(p)
    print("%d link(s) into %s checked: %d problem(s)" % (checked, " and ".join(sorted(roots)) or "no companion", len(problems)))
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
