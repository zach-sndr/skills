# Harness Principles

Use these principles when designing an agent-first documentation system.

## 1. Repository knowledge is the system of record

If the agent cannot discover it in the repository while operating, it effectively does not exist. Convert important architectural decisions, product rules, workflows, and operational conventions into repo-local, versioned artifacts.

Good system-of-record artifacts:

- `AGENTS.md` as a routing document
- architecture docs
- product specs
- execution plans
- generated references such as schema docs
- runbooks
- doc ownership maps
- mechanical validation scripts

Avoid relying on:

- chat threads
- personal memory
- external docs with no in-repo mirror or pointer
- ad hoc prompts that encode rules nowhere durable

## 2. Give the agent a map, not a manual

Large monolithic guidance files rot quickly and compete with task context. Keep the entrypoint short and navigational:

- what the repo is
- how it is organized
- where truth lives
- which docs are authoritative
- how to discover more context

The detailed knowledge should live behind links.

## 3. Progressive disclosure beats context stuffing

Structure docs so the agent can load only what is needed:

- `AGENTS.md`: short TOC
- `docs/index.md`: curated inventory
- domain docs: deeper, authoritative sources
- generated references: loaded only when necessary

The goal is fast orientation and targeted drill-down, not exhaustive upfront context.

## 4. Agent legibility is the optimization target

Prefer organization that makes the repository easy for an agent to reason about:

- clear domain boundaries
- stable naming
- authoritative docs per concern
- cross-links between code and docs
- generated references for opaque subsystems

If a repo is hard for a new engineer to navigate, it is usually hard for an agent too.

## 5. Invariants should be mechanical where possible

Documentation quality should not depend entirely on people remembering to update docs. Prefer:

- doc ownership maps
- diff-aware impact analysis
- CI checks for doc coverage
- recurring doc gardening
- explicit exemption markers with rationale

Promote repeated review comments into structure, templates, or checks.

## 6. Branch-local truth is acceptable

Each branch should aim to be internally consistent. Different branches may carry different versions of docs while features evolve. The merge bar is that the branch's code and docs agree with each other. Diff-aware checks should reason about the branch's changes against its base, not against every other branch in flight.

## 7. Throughput changes doc maintenance philosophy

When code throughput is high, blocking on large doc rewrites is usually the wrong shape. Prefer:

- targeted section updates
- narrow authoritative surfaces
- fast follow-up cleanup tasks
- regular small repairs instead of rare big rewrites

## 8. Garbage collection matters

Agents replicate patterns already present in the repo, including bad ones. Remove stale, duplicate, or low-value docs quickly. A docs harness should include a maintenance loop:

- identify stale docs
- collapse duplicates
- improve headings and anchors
- repair broken cross-links
- update quality grades or freshness indicators if the repo uses them
