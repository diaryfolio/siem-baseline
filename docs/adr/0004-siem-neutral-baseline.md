# ADR 0004 — SIEM-neutral baseline and separate bindings

Status: proposed for Phase 1 approval.

## Context

Splunk is the initial SIEM and Elastic or Sentinel may be added. Catalog requirements need to survive SIEM or parser changes and support different application stacks and deployment models.

## Decision

Keep the canonical product, sources, events, tiers and quality requirements in catalog/. Store SIEM selectors, sourcetypes, parser and query syntax in `siem/<platform>/` bindings that reference neutral IDs. Keep product baselines and source IDs shared and application-agnostic. Each application mapping is selected independently to resolve its deployed products, applicable sources, supplier relationships, target collection system and observed coverage. D6 supplier views reference existing functional-layer coverage using neutral IDs. Optional ATT&CK relationships are derived through source/event IDs; confirmed SIEM detection results require their own acceptance evidence.

## Consequences

One requirement can be implemented by several SIEMs and reports can compare coverage independently of platform. Binding review and mapping maintenance become explicit responsibilities. Upstream source labels may be retained in sample provenance.

## Alternatives

SIEM-specific baseline copies drift and multiply maintenance. A single platform-specific baseline restricts future coverage assessment.

See [data model](../03-data-model.md).
