# Docmap And Diff Workflow

This workflow turns documentation upkeep into a branch-local, diff-aware process.

## Objective

Given a branch diff, identify the minimum set of docs that should change, then update only the affected docs or headings.

## Core concepts

### 1. Doc ownership map

A doc ownership map links code surfaces to authoritative docs.

Example responsibilities:

- API routes -> API docs
- architecture boundary changes -> architecture docs
- environment/config changes -> ops/configuration docs
- user-visible flow changes -> product or UX docs
- new commands/scripts -> root README or dev docs

### 2. Stable doc surfaces

Docs should have durable headings so the agent can patch the right section without rewriting everything.

Prefer headings like:

- `## Authentication Flow`
- `## Runtime Configuration`
- `## Service Boundaries`

Avoid vague or duplicate headings.

### 3. Diff-based resolution

The workflow should inspect:

- changed files
- optionally changed symbols or headings
- which docs those files map to
- whether those docs changed in the branch

The outcome is one of:

- covered: impacted docs changed
- missing: impacted docs did not change
- exempted: a deliberate reason was provided

## Minimal workflow

1. Compute changed files with `git diff --name-only <base>...<head>`
2. Resolve required docs from the doc ownership map
3. Compare that required set against the set of changed docs
4. Fail, warn, or draft updates depending on policy

## Narrow mappings are better than broad mappings

Bad mapping:

- every backend file -> `ARCHITECTURE.md`

Better mapping:

- `apps/api/routes/**` -> `docs/api/index.md`
- `packages/auth/**` -> `docs/auth.md`, `ARCHITECTURE.md`
- `config/**` -> `docs/ops/configuration.md`

If everything maps to the same top-level doc, the signal is too weak and the policy will be ignored.

## Section-aware updates

If the repo is mature enough, extend the mapping to section level:

- code glob
- doc path
- heading anchor

This allows the agent to update a specific heading instead of the entire file.

## Exemptions

Allow explicit exemptions for low-value or internal-only changes, but require a short reason. Exemptions should be reviewed periodically so they do not become a dumping ground.

## Merge philosophy

Do not require every branch to synchronize with every other in-flight branch. Require each branch to be internally coherent. On merge, reconcile doc conflicts the same way as code conflicts: preserve the combined truth of the resulting branch.
