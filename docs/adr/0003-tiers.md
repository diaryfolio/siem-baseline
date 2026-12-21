# ADR 0003 — Approved requirement profiles and tiers

Status: proposed for Phase 1 approval.

## Context

ATT&CK provides relevant telemetry options across many platforms and techniques. Actual mandatory collection depends on selected threat and policy requirements, deployed product scope and collection priority.

## Decision

Use Tier 1 detection-critical, Tier 2 investigation and Tier 3 compliance/retention. Approved profiles select ATT&CK techniques/strategies/analytics and local requirement groups with a documented driver and tier. Compile applicable reviewed required events, quality and accountable owner. Review unresolved selections and candidate applicability; exclude only approved scope/alternative decisions. Merge overlapping requirements and choose the highest priority tier.

## Consequences

Required baselines reflect deliberate choices while the broader candidate set remains discoverable. Collection counts do not imply validated detection coverage. Local risk/policy drivers supplement ATT&CK guidance when needed.

## Alternatives

Requiring every upstream analytic would combine different platforms, environments and priorities. A flat binary list would obscure the rationale and relative urgency.

See [baseline method](../02-baseline-method.md).
