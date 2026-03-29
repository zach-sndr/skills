# AGENTS TOC Pattern

`AGENTS.md` should be a stable, short routing file. It is not the knowledge base.

## What `AGENTS.md` should contain

- repo purpose
- main code surfaces or apps
- how the repository is organized
- authoritative docs by concern
- high-signal commands for setup, tests, and validation
- rules that matter on almost every task
- pointers for deeper context

## What `AGENTS.md` should avoid

- long philosophy essays
- duplicated architecture details that already exist elsewhere
- stale implementation specifics
- exhaustive command references
- repeated content from domain docs

## Suggested structure

```md
# AGENTS.md

## Repo Purpose
Short summary.

## Fast Start
- main apps or services
- primary test commands
- local validation commands

## Repository Map
- code areas
- docs areas
- plans areas
- generated references

## Authoritative Docs
- Architecture: ...
- Product/domain: ...
- Operations: ...
- Active plans: ...

## Working Rules
- short durable constraints
- branch-local doc consistency rule

## Task Routing
- If changing X, read Y first.
- If changing Z, update A and B.
```

## Task-routing guidance

The most useful section is often a short "if changing X, read Y first" table. This turns the file into an actionable router rather than a summary.

Examples:

- If changing auth flows, read `docs/auth.md` and `ARCHITECTURE.md`
- If changing deployment config, read `docs/ops/configuration.md`
- If changing a planned feature, read the active plan in `plans/`

## Length guidance

Aim for something the agent can consume quickly. If a section starts explaining the full system, move that detail into a dedicated doc and link to it.
