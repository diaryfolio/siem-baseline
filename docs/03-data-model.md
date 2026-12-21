# Minimal data contracts

The implementation uses three types of YAML inputs. MITRE ATT&CK® objects, discovery candidates and assessed telemetry rows are derived from the pinned STIX knowledge graph.

```mermaid
flowchart LR
  Lock["attack.lock.yaml"] --> KB["Complete external STIX cache"]
  Policy["baseline.yaml"] --> Tool["Assessment tool"]
  App["apps/<app>.yaml"] --> Tool
  KB --> Tool
  Tool --> Report["Generated reports"]
```

## Knowledge lock

[attack.lock.yaml](../attack.lock.yaml) pins the official release, full commit, three collection paths, sizes, SHA-256 digests and licence. The [knowledge base verification](10-attack-knowledge-base.md#verified-release) records the source evidence. All files are verified before use.

The upstream reference identity is the pinned release, collection, Data Component STIX ID, exact name and channel. An analytic occurrence also carries the analytic ID. The graph resolves related STIX and external ATT&CK IDs for analytics, strategies and techniques.

## Shared policy

[baseline.yaml](../baseline.yaml) is the complete working example of the shared policy.

| Section | Purpose |
| --- | --- |
| taxonomy | Local domains, layers and cross-cutting classifications |
| quality | Maximum evidence age and approved ingestion/clock thresholds |
| selections | Shared approved ATT&CK technique, strategy or analytic selections, scope, driver, reviewer and tier |
| source_rules | Reusable scoped source-name rules that extract native selectors |
| supplements | Local requirements for product/application-specific audit or upstream gaps |

Each selection uses collection, kind (technique, strategy or analytic), stable ATT&CK ID, tier (1–3), driver, review and optional scope. Scope can match product, collection, platform, role and version. Uncertain scope produces unresolved findings. Technique selections include active sub-techniques and their linked strategies. A known absent product can be declared outside scope using a reviewed complete inventory.

Source rules include an ID, scope with product and collection, exact upstream source name, native stream, classification, owner, required field names and evidence checks. The reviewer records the release and supporting producer documentation. Rules can be narrowed to an exact channel, Data Component or analytic. The most specific matching rule takes precedence; equally specific overlaps remain unresolved unless the rules share an explicit nonempty combination identifier describing required multiple streams.

| Extraction grammar | Behaviour |
| --- | --- |
| event-code-list | Parse an exact EventCode integer list into the reviewed native field |
| bare-list | Parse a comma-separated list of literal operation names |
| field-list | Parse an exact named-field list into a reviewed native field |
| exact | Use reviewed native selectors for the exact upstream channel |

List grammars optionally have a verified_values subset and fixed_fields to distinguish actual native producers, such as CloudTrail eventSource. Unsupported syntax, ambiguous source rules and values outside the reviewed subset remain unresolved. Selectors consist of native field/value equality predicates using nonempty string values. The tool never executes upstream free text.

A supplement uses a product/role scope, native stream, list of selectors, classification, tier, owner, policy driver, field/check expectations and review reference. It can add an application-specific audit event where upstream knowledge lacks the necessary product detail. If local and upstream drivers identify the same event, merge the requirements.

## Application inventory and evidence

The [fictional mortgage app](../apps/mortgage-app.yaml) and [independent synthetic Windows app](../apps/synthetic-windows-pilot.yaml) demonstrate the real file format.

An app has an ID, name, owner, collection target, evidence_mode, components, optional additional_selections and scope_decisions. The component records its product, roles, optional version/edition scope, owner, ATT&CK collection/platform context and review. Unresolved inventory can carry null product and a discovery note. The optional inventory_complete flag requires inventory_review when true.

Use supplier aliases for external dependencies, control_plane to link managed-service components and audit_component to link a service to the actual producer of its audit stream. The linked assessments are counted once. If a control-plane link is required but unknown, retain a finding.

Evidence records the stream, source presence, date, evidence reference, numeric lag/skew measurements or reviewed check outcomes, and the observed native selectors, field names and check results. Record only approved safe metadata. The report checks freshness and thresholds. Stale, contradictory or absent evidence is visible.

An approved scope decision specifies a component and the exact input tuple (collection, analytic, Data Component, name and channel); optionally identify the native selector. Status is not_applicable or alternative. Record reason, reviewer, reference, date and expiry where appropriate. An alternative references a local supplement with replacement telemetry and retains the original lineage. An expired review does not exclude an input. A component's platform scope and the selection determine which cross-platform analytics can apply.

## Generated assessment

The single tool generates a JSON assessment and readable Markdown report under reports/<app>/. Required native selectors are deduplicated by application, component, stream, canonical selector and target. Each required selector includes every policy and ATT&CK driver with review and exact upstream provenance, including STIX and external IDs. Stream rows include status, priority, fields, checks, owner and evidence details.

The report also includes indexed discovery tuples for relevant application platforms and standalone Data Component permutations, selected unresolved inputs, reviewed scope exclusions, inventory findings, linked supplier and managed-service views, and full knowledge coverage counts. Domain, layer and tier totals are generated from the same stream rows. All output is reproducible from the pinned lock, input hashes, tool hashes and as-of date.
