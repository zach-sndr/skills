#!/usr/bin/env python3
"""Inventory Markdown-like files and classify likely repo knowledge surfaces."""

from __future__ import annotations

import argparse
import json
import os
from dataclasses import asdict, dataclass
from pathlib import Path


DEFAULT_EXCLUDES = {
    ".git",
    ".hg",
    ".svn",
    "node_modules",
    ".venv",
    "venv",
    "__pycache__",
    "dist",
    "build",
    ".next",
    ".turbo",
    ".cache",
    "coverage",
    ".egg-info",
}

MARKDOWN_SUFFIXES = {".md", ".mdx", ".txt"}


@dataclass
class DocRecord:
    path: str
    category: str
    authority: str
    description: str


def should_exclude_dir(name: str) -> bool:
    return name in DEFAULT_EXCLUDES


def is_doc_candidate(rel_path: str) -> bool:
    suffix = Path(rel_path).suffix.lower()
    if suffix in {".md", ".mdx"}:
        return True
    if suffix != ".txt":
        return False

    path = rel_path.lower()
    name = os.path.basename(path)
    return (
        "/reference/" in path
        or "/references/" in path
        or name.endswith("-llms.txt")
    )


def classify(rel_path: str) -> tuple[str, str, str]:
    path = rel_path.lower()
    name = os.path.basename(path)

    if path == "agents.md":
        return ("entry", "authoritative", "agent routing table of contents")
    if name.startswith("architecture") and name.endswith(".md"):
        return ("architecture", "authoritative", "top-level system or domain architecture")
    if path.startswith("plans/"):
        return ("plans", "supporting", "execution plan or planning artifact")
    if "/prompts/" in path or path.endswith(".system.md"):
        return ("agent-runtime", "supporting", "agent prompt or runtime behavior doc")
    if "/docs/generated/" in path:
        return ("generated-reference", "authoritative", "generated technical reference")
    if path.startswith("docs/"):
        return ("docs", "authoritative", "repository documentation under docs/")
    if path.endswith("/readme.md") or name == "readme.md":
        return ("component-readme", "supporting", "component or package overview")
    if "/skills/" in path and name == "skill.md":
        return ("skill", "supporting", "local skill entrypoint")
    if "/reference/" in path or "/references/" in path:
        return ("reference", "supporting", "reference material used by skills or docs")
    return ("other", "supporting", "uncategorized markdown-like file")


def iter_docs(root: Path) -> list[DocRecord]:
    docs: list[DocRecord] = []
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if not should_exclude_dir(d)]
        for filename in filenames:
            rel_path = (Path(dirpath) / filename).relative_to(root).as_posix()
            if Path(filename).suffix.lower() not in MARKDOWN_SUFFIXES:
                continue
            if not is_doc_candidate(rel_path):
                continue
            category, authority, description = classify(rel_path)
            docs.append(
                DocRecord(
                    path=rel_path,
                    category=category,
                    authority=authority,
                    description=description,
                )
            )
    return sorted(docs, key=lambda item: item.path)


def render_markdown(records: list[DocRecord]) -> str:
    lines = ["# Markdown Inventory", ""]
    current_category = None
    for record in records:
        if record.category != current_category:
            current_category = record.category
            lines.extend([f"## {current_category}", ""])
        lines.append(
            f"- `{record.path}` [{record.authority}]: {record.description}"
        )
    lines.append("")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", default=".")
    parser.add_argument(
        "--format", choices=("markdown", "json"), default="markdown"
    )
    args = parser.parse_args()

    root = Path(args.root).resolve()
    records = iter_docs(root)

    if args.format == "json":
        print(json.dumps([asdict(record) for record in records], indent=2))
    else:
        print(render_markdown(records))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
