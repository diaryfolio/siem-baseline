# ADR 0011 — Documentation-first workflow and approval gates

Status: proposed for Phase 1 approval.

## Context

The baseline model, legal review and sensitive-data controls have dependencies. Implementing every component before validating the first gap report increases rework and security risk.

## Decision

Use explicit phased approval gates and task lists. Phase 1 contains design docs, ADRs, canonical agent instructions and scaffolding only. Agents read relevant design/ADRs before changes, propose design changes for review, and update documentation when decisions change. Finish each phase with a consistency check and report of assumptions and open questions, then wait for user approval. When taxonomy decisions change during Phase 1, reconcile the affected schema examples, diagrams, source classifications, reporting rules and later-phase requirements together.

## Consequences

The core baseline and gap report can be reviewed before sample and scenario work. The team has a traceable record of decisions and verification. Implementation is paced by explicit approvals. AGENTS.md is canonical; CLAUDE.md defers to it.

## Alternatives

A single implementation phase risks committing data before guardrails and licence reviews. Independent agent redesigns can cause inconsistency between catalog and tools.

See [roadmap](../08-roadmap.md) and [AGENTS.md](../../AGENTS.md).
