# ADR 0002 — Producing-source classification and paired sources

Status: proposed for Phase 1 approval.

## Context

A broker, database or managed cloud product may emit authentication, platform, data-plane and management events. Classifying by the product's role alone makes ownership and coverage ambiguous.

## Decision

Classify each source by the producer and log stream, assigning exactly one layer or cross-cutting category. For managed services record both the data-plane/broker source and L9 control-plane source, linked in catalog/paired-sources.yaml. Kafka remains L5 even as a data store; sensitivity may raise its tier. Self-hosted brokers' own logs are L5, while Kubernetes/pod and node/runtime events are L7/L8. SIEM pipeline health belongs to X2.

## Consequences

One product may have multiple source rows. Shared control-plane sources can serve multiple pairs, but each source and evidence requirement is tracked independently. Data-plane and management gaps remain visible and accountable.

## Alternatives

Classifying by product category conflates streams. Assigning one source to several layers produces ambiguous coverage totals. Ignoring cloud control-plane logging misses management operations.

See [taxonomy](../01-taxonomy.md).
