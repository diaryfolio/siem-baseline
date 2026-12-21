# ADR 0011 — Docs-first workflow and approval gates

Status: proposed for Phase 1 approval.

## Context

The full-KB acquisition, mapping and approval design must be settled before implementation. Early guardrails and licence review are dependencies of later sample work.

## Decision

Use explicit approval gates with task lists. Phase 1 contains design, scaffolding and upstream design verification only. Phase 2 starts with complete KB acquisition/indexing, compiled product/profile requirements and application gap report. Later phases deliver governance, strict sanitisation, supplementary fixture sync and owned sample/binding/scenario validation. Read relevant docs and ADRs before changes and verify each phase end-to-end.

## Consequences

The primary knowledge-backed baseline and gap report are validated before broader fixture or scenario investment. Taxonomy/profile decisions remain traceable. AGENTS.md is canonical.

## Alternatives

Implementing the full suite before the first assessment encourages rework and risks premature sensitive-data imports.

See [roadmap](../08-roadmap.md) and [AGENTS.md](../../AGENTS.md).
