#!/usr/bin/env python3
"""Map a git diff to required documentation surfaces using a TOML docmap."""

from __future__ import annotations

import argparse
import json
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


def match_rules(changed_files: list[str], rules: list[dict]) -> list[dict]:
    impacts = []
    for rule in rules:
        matched_files = []
        for changed_file in changed_files:
            if any(fnmatch(changed_file, pattern) for pattern in rule.get("globs", [])):
                matched_files.append(changed_file)
        if matched_files:
            impacts.append(
                {
                    "rule": rule.get("name", "unnamed-rule"),
                    "matched_files": sorted(set(matched_files)),
                    "docs": rule.get("docs", []),
                    "sections": rule.get("sections", []),
                    "reason": rule.get("reason", ""),
                }
            )
    return impacts


def render_markdown(impacts: list[dict]) -> str:
    lines = ["# Documentation Impact", ""]
    if not impacts:
        lines.extend(["No impacted documentation surfaces were found.", ""])
        return "\n".join(lines)
    for impact in impacts:
        lines.append(f"## {impact['rule']}")
        lines.append("")
        lines.append("Changed files:")
        for path in impact["matched_files"]:
            lines.append(f"- `{path}`")
        lines.append("Required docs:")
        for path in impact["docs"]:
            lines.append(f"- `{path}`")
        if impact["sections"]:
            lines.append("Suggested sections:")
            for section in impact["sections"]:
                lines.append(f"- `{section}`")
        if impact["reason"]:
            lines.append(f"Reason: {impact['reason']}")
        lines.append("")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", default=".")
    parser.add_argument("--docmap", required=True)
    parser.add_argument("--base", required=True)
    parser.add_argument("--head", default="HEAD")
    parser.add_argument("--format", choices=("markdown", "json"), default="markdown")
    args = parser.parse_args()

    root = Path(args.root).resolve()
    docmap = load_docmap((root / args.docmap).resolve())
    changed_files = git_changed_files(root, args.base, args.head)
    impacts = match_rules(changed_files, docmap.get("rules", []))

    payload = {
        "base": args.base,
        "head": args.head,
        "changed_files": changed_files,
        "impacts": impacts,
    }

    if args.format == "json":
        print(json.dumps(payload, indent=2))
    else:
        print(render_markdown(impacts))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
