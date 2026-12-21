# ADR 0007 — Mandatory fail-closed sanitisation

Status: proposed for Phase 1 approval.

## Context

Security logs from any application can expose personal or sector-specific confidential information, credentials and internal infrastructure, including package provenance, SaaS tenant metadata, confidential supplier relationships, live AI prompts/responses, agent memory, tool arguments/results and authentication tokens. Manual review can miss sensitive values and scanner errors can create silent gaps.

## Decision

Require deterministic secrets, entity/PII, network allowlist, organisational term and applicable provenance/policy checks. Fail closed on violation, incomplete coverage or processing errors in strict zones. Use local and pre-commit protection, GitHub push protection, required CI checks, protected main and scheduled rescans. All AI/Copilot review is advisory.

## Consequences

A problematic or unprocessable sample blocks acceptance. The project must maintain policy, detector coverage, scoped exceptions and redacted diagnostics. Security retains approval responsibility, including review of synthetic false positives.

## Alternatives

Manual-only or AI-only review is difficult to reproduce and cannot guarantee a mandatory gate. Fail-open handling risks silent sensitive-data exposure.

See [sanitisation](../05-sanitisation.md).
