# Maintenance And Garbage Collection

Use this guide when the repo already has documentation drift or duplicate knowledge.

## Common failure modes

- `AGENTS.md` grows into a dumping ground
- multiple docs claim authority over the same concern
- plans never graduate into durable docs
- docs indexes become raw file lists
- stale commands remain long after tooling changed
- dependency READMEs leak into inventories
- review comments keep repeating because nothing was codified

## Repair order

### 1. Re-establish a single routing layer

Trim `AGENTS.md` back to:

- purpose
- map
- authoritative docs
- high-signal rules
- task routing

### 2. Collapse duplicates

Choose one authoritative doc per concern. Update links so other docs defer to it or archive them.

### 3. Add stable headings

Make it possible to update narrow sections deterministically.

### 4. Add doc ownership mappings

Without ownership, agents cannot reliably know what to update.

### 5. Add mechanical freshness checks

Start with diff-aware coverage checks. Add more advanced linting only if the signal remains high.

## Ongoing maintenance loop

A lightweight docs gardening loop can:

- find stale links
- detect duplicate headings
- surface docs that no longer map to any owned code surface
- flag docs not touched for a long time despite high-churn code surfaces
- open small cleanup PRs

## What to preserve

Do not delete useful design history just because it is old. Instead, classify it correctly:

- authoritative current truth
- historical decision record
- completed plan
- archived reference

The problem is not age alone. The problem is ambiguity about current authority.
