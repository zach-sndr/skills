# Inventory And Classification

Use this guide when turning a codebase into an agent-first documentation map.

## Goal

Produce a curated inventory of meaningful docs and doc-like assets. Do not confuse "all markdown files" with "repository knowledge".

## Exclude mechanically

Unless the repo has a specific reason to include them, exclude:

- `node_modules/`
- `.venv/`, `venv/`
- vendor directories
- build output directories
- copied licenses and third-party changelogs
- generated package READMEs
- cache directories

If in doubt, classify first and only include later if they are clearly authoritative for the repo.

## Typical high-value categories

### Entry and routing

- `AGENTS.md`
- root `README.md`
- root architecture docs

### Product and domain truth

- `docs/product/`
- `docs/specs/`
- domain-specific docs near code if that is the repo convention

### Architecture and constraints

- architecture maps
- layering rules
- boundary docs
- reliability, security, and operational standards

### Plans and design history

- active execution plans
- completed plans with durable decision logs
- technical debt trackers

### Generated references

- schema docs
- API inventories
- config catalogs
- route tables

### Agent behavior and tooling

- prompt docs
- skills
- doc harness scripts

## Classification heuristics

Classify each candidate doc by:

- purpose: TOC, architecture, product, plan, operations, generated reference, local tooling
- authority: authoritative, supporting, historical, or external reference
- freshness risk: low, medium, high
- likely owner: team, domain, or code surface

The inventory is useful when it helps answer:

- where should the agent start
- where should it look next for a given task
- which doc should override guesswork
- which docs are probably stale

## Inventory output shape

A useful docs inventory usually includes:

- path
- category
- authority level
- short description
- optional owner or mapped code surfaces

Keep this index curated and small enough to scan.
