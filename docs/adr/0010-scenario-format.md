# ADR 0010 — Scenario format and existing tooling

Status: proposed for Phase 1 approval.

## Context

Tests need time-ordered multi-product events, consistent variable bindings and expected observable results. Existing datasets, attack narratives and executable tests already provide much of the content.

## Decision

Reuse upstream manifest concepts, use optional MITRE Attack Flow narrative links, and identify Atomic Red Team and Stratus Red Team tests in emulate steps. Author a thin YAML format for cross-product timing, variable bindings, repeat behaviour and an expect block. Each step chooses exactly one interchangeable backend: replay (only data/own/ samples), emulate (referenced pinned test) or synthetic (approved generator).

## Consequences

Sequences are portable and can validate parse, collection and detection behaviour across all active layers and cross-cutting categories. Supplier-context scenarios link L12 events to functional-layer evidence while source classification remains independent. AI scenarios may correlate L13 inference outcomes with L14 agent/tool-policy outcomes using synthetic metadata and reviewed functional-layer evidence. Execution adapters must normalise correlation and record test versions and results. Emulation requires an authorised test environment and cleanup.

## Alternatives

A bespoke attack execution language duplicates existing projects. A single-SIEM replay script cannot express interoperable design expectations. A narrative alone cannot specify runtime field or timing checks.

See [scenarios](../06-scenarios.md).
