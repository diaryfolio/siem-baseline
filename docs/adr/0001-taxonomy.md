# ADR 0001 — Local management taxonomy

Status: proposed for Phase 1 approval.

## Context

MITRE ATT&CK® groups adversary knowledge into Enterprise, Mobile and ICS. Applications require producer-level logging accountability, including non-ATT&CK requirements and independent management roll-ups.

## Decision

Use local Domain → Layer → Source IDs D1–D7, L01–L14 and X1–X3. Retire X4. Use fixed two-digit L IDs and one stable producing-layer/category source ID per stream. D5 is software delivery, D6 is supply chain & third parties and D7 is AI & agentic systems. Map ATT&CK log references to these local producer IDs using reviewed product scopes. Preserve ATT&CK collections, identifiers and relationships in the upstream graph.

## Consequences

Multiple ATT&CK references can map to the same local source and event. The compiler derives local domain from the source layer, groups independent supplier links in D6, and preserves separate producer coverage counts. New products may add sources under the existing taxonomy or propose reviewed taxonomy extensions.

## Alternatives

The ATT&CK technology collection and technique matrix organise adversary knowledge. A flat product/accountability view would lose cross-layer ownership and non-ATT&CK requirements.

See [taxonomy](../01-taxonomy.md) and [ADR 0012](0012-attack-first-knowledge-base.md).
