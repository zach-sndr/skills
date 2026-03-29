---
name: agent-doc-harness
description: Build and maintain an agent-first repository knowledge base with a short AGENTS.md table of contents, a curated Markdown inventory, and diff-aware documentation updates. Use when creating or repairing AGENTS.md, docs indexes, doc ownership maps, branch-local documentation workflows, or CI checks that map git diff output to required doc updates. Apply this when the user wants repository knowledge to be the system of record, wants progressive disclosure for agents, or references harness engineering, doc drift, stale docs, or merge-time documentation reconciliation.
---

# Agent-First Documentation Harness

Treat repository-local knowledge as the system of record for both humans and agents. `AGENTS.md` is the routing layer, not the encyclopedia. The deeper Markdown set, plans, generated references, and mechanical checks carry the actual knowledge.

## Use This Skill For

- Creating or rewriting a repo's `AGENTS.md` as a context TOC
- Building a categorized Markdown inventory or docs index
- Defining authoritative docs and ownership boundaries
- Creating diff-aware doc update workflows for branches and merges
- Adding CI checks that enforce doc coverage for code changes
- Converting scattered tribal knowledge into repo-local, versioned artifacts

## Core Operating Rules

- Keep `AGENTS.md` short, stable, and navigational
- Prefer progressive disclosure over giant instruction files
- Treat docs as owned surfaces, not a raw pile of Markdown
- Exclude dependency, vendored, generated, and virtualenv noise mechanically
- Make doc freshness enforceable with scripts and CI, not memory
- Update only the impacted docs or sections; do not rewrite the whole knowledge base unless the structure is wrong
- Prefer durable headings and section anchors so agents can patch specific sections
- Promote repeated review feedback into repo-local docs, templates, or checks

## Workflow

### 1. Inventory the repository

Identify the real code and doc surfaces before writing anything. Exclude obvious noise first.

Run:

```bash
python .agents/skills/agent-doc-harness/scripts/markdown_inventory.py --root . --format markdown
```

Read [references/inventory-and-classification.md](./references/inventory-and-classification.md) if the repo is messy or mixed-purpose.

### 2. Build the routing model

Produce or update:

- `AGENTS.md` as a short TOC
- `docs/index.md` or equivalent curated docs index
- a doc ownership map such as `docs/docmap.toml`

Read:

- [references/harness-principles.md](./references/harness-principles.md)
- [references/agents-toc-pattern.md](./references/agents-toc-pattern.md)
- [references/docmap-and-diff-workflow.md](./references/docmap-and-diff-workflow.md)

### 3. Define authoritative surfaces

For each domain, decide:

- which doc is authoritative
- which headings are stable update targets
- which code paths or file globs imply that doc must change

Use the templates in [references/templates.md](./references/templates.md).

### 4. Add diff-aware maintenance

Use the bundled scripts to map branch changes to required docs and to verify whether impacted docs changed.

Run:

```bash
python .agents/skills/agent-doc-harness/scripts/doc_impact.py --root . --docmap docs/docmap.toml --base origin/main --head HEAD
python .agents/skills/agent-doc-harness/scripts/check_doc_coverage.py --root . --docmap docs/docmap.toml --base origin/main --head HEAD
```

If the repo does not yet have `docs/docmap.toml`, start from the template in [references/templates.md](./references/templates.md).

### 5. Make the workflow mechanical

If the user wants durable adoption, wire the doc coverage check into CI. The repo should fail or warn when code changes touch owned surfaces but the required docs were not updated and no explicit exemption exists.

### 6. Keep the knowledge base clean

When a repo already has documentation drift:

- repair the structure before adding more docs
- collapse duplicate or competing docs into one authoritative source
- move detailed material out of `AGENTS.md`
- add recurring doc gardening or quality review tasks where practical

Read [references/maintenance-and-gc.md](./references/maintenance-and-gc.md) when drift is the main problem.

## Deliverables

When using this skill, aim to leave behind some or all of:

- `AGENTS.md`
- `docs/index.md`
- `docs/docmap.toml`
- CI or local validation scripts
- updated authoritative docs with stable headings

## Scope Boundaries

- Do not dump every `.md` file into the TOC
- Do not treat dependency READMEs as repo knowledge
- Do not keep multiple authoritative docs for the same concern
- Do not encode branch-specific state in a global top-level philosophy doc unless that state is truly cross-cutting
- Do not use prose-only reminders where an enforceable check is possible

## Reference Files

- [Harness principles](./references/harness-principles.md): harness-derived operating model and design constraints
- [Inventory and classification](./references/inventory-and-classification.md): how to identify real docs versus noise
- [AGENTS TOC pattern](./references/agents-toc-pattern.md): how to structure a short routing document
- [Docmap and diff workflow](./references/docmap-and-diff-workflow.md): mapping code changes to doc updates
- [Templates](./references/templates.md): starter text for `AGENTS.md`, `docs/index.md`, and `docs/docmap.toml`
- [Maintenance and GC](./references/maintenance-and-gc.md): keeping the knowledge base coherent over time
