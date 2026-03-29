# Templates

Use these as starting points and adapt them to the repository.

## `AGENTS.md` template

```md
# AGENTS.md

## Repo Purpose
Brief description of what this repository contains.

## Fast Start
- Main applications/services:
- Primary validation commands:
- Main test commands:

## Repository Map
- Product code:
- Shared packages:
- Plans:
- Documentation:
- Generated references:

## Authoritative Docs
- Architecture:
- Product or domain docs:
- Operations/runbooks:
- Active plans:
- Generated references:

## Working Rules
- Keep docs branch-local and internally consistent with code.
- Update authoritative docs when owned code surfaces change.
- Treat this file as a TOC, not the knowledge base.

## Task Routing
- If changing X, read Y first.
- If changing Z, update A and B.
```

## `docs/index.md` template

```md
# Docs Index

## Entry Points
- `AGENTS.md`: routing document
- `ARCHITECTURE.md`: system map

## Active Plans
- `plans/...`

## Domain Docs
- `docs/...`

## Operations
- `docs/ops/...`

## Generated References
- `docs/generated/...`

## Historical Or Supporting Docs
- `docs/archive/...`
```

## `docs/docmap.toml` template

Use TOML so scripts can read it with the Python standard library.

```toml
version = 1

[settings]
allow_exemptions = true

[[rules]]
name = "api-routes"
globs = ["apps/api/routes/**", "packages/api/**"]
docs = ["docs/api/index.md", "docs/api/auth.md"]
sections = ["Authentication Flow", "Endpoints"]
reason = "API route and auth changes must update API docs."

[[rules]]
name = "architecture-boundaries"
globs = ["packages/domain/**", "packages/runtime/**"]
docs = ["ARCHITECTURE.md"]
sections = ["Layering", "Domain Boundaries"]
reason = "Boundary changes must update the architecture map."

[[rules]]
name = "configuration"
globs = ["config/**", ".env.example", "deploy/**"]
docs = ["docs/ops/configuration.md"]
sections = ["Runtime Configuration", "Deployment"]
reason = "Config changes must update operational docs."
```

## CI shell pattern

```bash
python .agents/skills/agent-doc-harness/scripts/check_doc_coverage.py \
  --root . \
  --docmap docs/docmap.toml \
  --base origin/main \
  --head HEAD
```

## Section-writing pattern

When updating docs from a diff, prefer:

1. identify impacted authoritative doc
2. identify impacted heading
3. patch only that heading or a nearby small section
4. keep commands, file paths, and constraints concrete
5. avoid duplicating information already owned elsewhere
