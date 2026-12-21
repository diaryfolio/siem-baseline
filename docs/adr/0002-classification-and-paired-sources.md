# ADR 0002 — Producing-source classification and paired sources

Status: proposed for Phase 1 approval.

## Context

A broker, database or managed cloud product may emit authentication, platform, data-plane and management events. Classifying by the product's role alone makes ownership and coverage ambiguous.

## Decision

Classify each source by the producer and log stream, assigning exactly one layer or cross-cutting category. For cloud-managed services assess the data-plane/broker source and the distinct L09 control-plane source, linked in catalog/paired-sources.yaml. For SaaS service-management logs, retain each producing layer and record the availability of supplier-specific L12 streams and any unresolved expectations through the app mapping. Kafka remains L05 even as a data store; sensitivity may raise its tier. Self-hosted brokers' own logs are L05, while Kubernetes/pod and node/runtime events are L07/L08. SIEM pipeline health belongs to X2. Classify audit from development and delivery workflows in L10; classify distinct dependency, signing, provenance and artifact-verification streams in L11. Registry platform audit belongs in L07 and scanner findings in X3. Classify distinct SaaS and supplier-specific security streams in L12, preserve the functional layers of ordinary SaaS audit streams, and link those source rows to the supplier relationship in the app mapping. Classify model inference and model-policy/usage audit in L13, and dedicated agent or MCP/tool-access audit in L14. Credential lifecycle and validation streams from identity systems remain L01; ordinary application, infrastructure, artifact integrity and supplier streams retain their functional classifications. A combined stream remains assigned to one producing layer, with the covered event types documented.

## Consequences

One product may have multiple source rows. Shared control-plane sources can serve multiple pairs, but each source and evidence requirement is tracked independently. Data-plane and management gaps remain visible and accountable.

## Alternatives

Classifying by product category conflates streams. Assigning one source to several layers produces ambiguous coverage totals. Ignoring cloud control-plane logging misses management operations.

See [taxonomy](../01-taxonomy.md).
