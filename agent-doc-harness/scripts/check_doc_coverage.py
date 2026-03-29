#!/usr/bin/env python3
"""Fail when code changes require docs that were not updated in the diff."""

from __future__ import annotations

import argparse
import subprocess
from fnmatch import fnmatch
from pathlib import Path
import tomllib


def git_changed_files(root: Path, base: str, head: str) -> list[str]:
    cmd = ["git", "diff", "--name-only", f"{base}...{head}"]
    result = subprocess.run(cmd, cwd=root, capture_output=True, text=True, check=True)
    return [line.strip() for line in result.stdout.splitlines() if line.strip()]


def load_docmap(path: Path) -> dict:
    with path.open("rb") as handle:
        return tomllib.load(handle)


def required_docs(changed_files: list[str], rules: list[dict]) -> dict[str, set[str]]:
    required: dict[str, set[str]] = {}
    for rule in rules:
        patterns = rule.get("globs", [])
        if not any(
            fnmatch(changed_file, pattern)
            for pattern in patterns
            for changed_file in changed_files
        ):
            continue
        for doc in rule.get("docs", []):
            required.setdefault(doc, set()).add(rule.get("name", "unnamed-rule"))
    return required


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", default=".")
    parser.add_argument("--docmap", required=True)
    parser.add_argument("--base", required=True)
    parser.add_argument("--head", default="HEAD")
    args = parser.parse_args()

    root = Path(args.root).resolve()
    docmap = load_docmap((root / args.docmap).resolve())
    changed_files = git_changed_files(root, args.base, args.head)
    required = required_docs(changed_files, docmap.get("rules", []))

    changed_set = set(changed_files)
    missing = {doc: sorted(rules) for doc, rules in required.items() if doc not in changed_set}

    if missing:
        print("Missing required documentation updates:")
        for doc, rules in sorted(missing.items()):
            print(f"- {doc} (required by: {', '.join(rules)})")
        return 1

    print("Documentation coverage satisfied.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
