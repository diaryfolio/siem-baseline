# ADR 0002 — Producing-stream classification and cloud pairs

Status: proposed for Phase 1 approval.

## Context

A product and an ATT&CK Data Component may cover several producing streams and roles. Cloud-managed services can have a separate management producer. Candidate maps may overlap, include free text or require more than one native selector.

## Decision

Resolve exact upstream log-reference tuples through reviewed local product/source/event mappings. Each local source has one producing layer or cross-cutting category. Assess data-plane and separate L09 control-plane sources for applicable cloud-managed services and record pairs. Retain unresolved mapping portions and verify producer version/role applicability. SaaS/AI supplier relationships link functional coverage in D6; model and agent audit belongs to L13 and L14 where those producers exist. Keep broker L05, Kubernetes L07, host/runtime L08, AI credential audit L01 where produced by identity and SIEM health X2.

## Consequences

One analytic can require multiple source/event inputs across components, and overlapping analytic references can converge on one native observable. Deduplication keeps every driver's lineage. A combined producer stream retains one ID. Unavailable or ambiguous required inputs remain visible.

## Alternatives

Classification by product brand or by Data Component alone conflates distinct producers. Ignoring management sources or automatically marking unmatched inputs absent hides discovery issues.

See [taxonomy](../01-taxonomy.md) and [data model](../03-data-model.md).
