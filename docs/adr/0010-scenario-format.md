# ADR 0010 — Thin scenario and validation format

Status: proposed for Phase 1 approval.

## Context

Collection assessments establish available telemetry, while detection tests require behaviour and evaluated results. ATT&CK already publishes detection strategies and platform analytics; existing tools provide emulation primitives.

## Decision

Reference the pinned ATT&CK technique/strategy/analytic IDs when useful. Use approved compiled requirement IDs and owned sample references with a thin sequence YAML for timing, variable bindings and expected observations. Optional Attack Flow narratives and Atomic Red Team/Stratus Red Team test IDs reuse established formats. Backends are owned replay, approved synthetic generation or pinned external emulation.

## Consequences

Test results can validate parsing, correlation and detection behaviour against selected analytic inputs. Maintain actual tested evidence independently of mere collection. Record safe supplier/AI context as needed, preserving functional source classification.

## Alternatives

A bespoke attack language or complete replay engine duplicates other projects. Technique labels alone cannot express expected input quality or detection outcomes.

See [scenarios](../06-scenarios.md).
