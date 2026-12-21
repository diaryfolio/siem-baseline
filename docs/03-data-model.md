# Data model

This is the proposed contract for Phase 2 and later schemas. YAML snippets are fictional design illustrations. They allocate no actual catalog IDs, include no event payloads or production data, and do not establish product feature support.

## Common rules

Use UTF-8 YAML with two spaces per indent, no aliases or duplicate keys, and quoted ISO 8601 dates and UTC timestamps. Use lowercase hyphenated slugs for vendors/products/components and dot-delimited sample IDs. Use stable globally unique source IDs allocated by the catalog and unique event IDs scoped to a product. Require a two-digit positive layer ID matching `^L(0[1-9]|[1-9][0-9])$` and use that complete prefix in every layer-based source ID. Accept only layer and cross-cutting IDs registered in the model. Currently L01–L12 and X1–X3 are defined; X4 is retired and reserved. Each app assessment resolves its product ID, source ID and component ID and is scoped to its selected collection target. A source belongs to exactly one producing layer or cross-cutting category.

Keep the taxonomy, product and event catalogs, sample manifests, SIEM bindings and validation contracts application-agnostic. Product and source IDs are shared across applications. Each application mapping selects its own components, applicable product sources and collection evidence. Schemas and report tooling accept any valid application mapping and derive results from its registered products and source IDs.

Persist only canonical inputs and reviewed evidence summaries. Keep generated reports outside versioned data. Relative paths use forward slashes within the repository, and all referenced artifacts need to exist when the relevant content phase is implemented. IDs in the examples are placeholders for the eventual allocation.

## Entity relationships

```mermaid
erDiagram
  DOMAIN ||--|{ LAYER : groups
  LAYER |o--o{ LOG_SOURCE : classifies
  CROSS_CUTTING |o--o{ LOG_SOURCE : classifies
  PRODUCT ||--o{ LOG_SOURCE : declares
  TIER ||--o{ LOG_SOURCE : prioritises
  LOG_SOURCE ||--|{ EVENT : requires
  PRODUCT |o--o{ COMPONENT : identifies
  APPLICATION ||--|{ COMPONENT : contains
  SUPPLIER |o--o{ COMPONENT : supports
  COMPONENT ||--o{ EVIDENCE : supplies
  LOG_SOURCE ||--o{ EVIDENCE : assessed_by
  LOG_SOURCE ||--o{ SIEM_BINDING : implemented_by
  EVENT ||--o{ OWN_SAMPLE : represented_by
```

Each log source is associated with exactly one registered layer or one cross-cutting category. The category relationships show the two available classifications. A component that is still under discovery may lack a product match. SUPPLIER represents the safe supplier identifier stored on an external component in the application mapping; it is an application relationship, independent of the source taxonomy and the vendor dataset lockfile.

## Taxonomy and tiers

| File | Required fields per entry |
| --- | --- |
| model/domains.yaml | id (D1–D6), name, full_name |
| model/layers.yaml | id (L01–L12), name, domain (domain ID), description |
| model/crosscutting.yaml | id (X1–X3), name, description |
| model/tiers.yaml | id (integer 1–3), name, description |

Illustrative rows for the four files, respectively.

```yaml
domains:
  - {id: D3, name: "App & data", full_name: "Application & data"}
  - {id: D5, name: Software delivery, full_name: Software delivery}
  - {id: D6, name: "Supply chain & third parties", full_name: "Supply chain & third parties"}
```

```yaml
layers:
  - {id: L04, name: Application, domain: D3, description: Application audit and API logs}
  - {id: L10, name: "Development & delivery pipeline", domain: D5, description: Source control and pipeline audit}
  - {id: L11, name: "Dependencies & artifact integrity", domain: D6, description: Dependency provenance and artifact trust audit}
  - {id: L12, name: "SaaS & third-party services", domain: D6, description: Supplier-specific security and integration audit}
```

```yaml
crosscutting:
  - {id: X2, name: Health, description: Collection and pipeline health}
```

```yaml
tiers:
  - {id: 1, name: Detection-critical, description: Required for timely detections}
```

The complete allowed entries come from [taxonomy](01-taxonomy.md) and [tiers](02-baseline-method.md).

## Product

Path: `catalog/products/<vendor>/<product>/product.yaml`.

Required fields are id (vendor.product), vendor, product (slug), name, description and references (product documentation URLs). Optional fields are versions, editions and lifecycle notes. A product may have sources in several different layers; each baseline entry declares its specific layer. Record verified product-documentation version and access date when authoring catalog requirements.

```yaml
id: example.web-api
vendor: example
product: web-api
name: Example web API
description: Illustrative application service
references: ["https://example.com/product-docs"]
```

## Baseline

Path: `catalog/products/<vendor>/<product>/baseline.yaml`.

Each source is a row with id (source ID), name, layer (L01–L12 or X1–X3), tier (1–3), owner (role), must_have_events (nonempty event ID list), requirement_drivers (nonempty list of framework/policy, reference, rationale), quality (expected fields, lag, timestamp quality and acceptance tests), and applicability (version, edition or enabling conditions when needed). The top-level product references product.yaml. Domain is derived. A dated source-capability reference is included once product support is verified. SIEM settings live in separate bindings.

```yaml
product: example.web-api
sources:
  - id: L04.03
    name: API authentication audit
    layer: L04
    tier: 1
    owner: Application log owner
    must_have_events: [login-success, login-failure]
    requirement_drivers:
      - framework: internal-policy
        reference: pending-policy-review
        rationale: Detect unauthorised authentication attempts
    quality:
      required_fields: [timestamp, actor, outcome, request_id]
      max_ingestion_lag_seconds: 300
      max_clock_skew_seconds: 60
      acceptance_tests: [observe-success, observe-failure, parse-required-fields]
    applicability: When the application processes authentication
```

The numeric thresholds and policy reference are illustrative and require approval before any real catalog entry uses them.

## Events registry

Path: `catalog/products/<vendor>/<product>/events.yaml`.

The top-level product ID is required. Each event has id, source (source ID), name, description, required_fields (logical name and semantics), optional native_event_ids (product-defined, string-valued), and references. A source's must-have event references must resolve to events for that source and product. A native identifier is a product property; parser transformations and SIEM field names belong in the binding.

```yaml
product: example.web-api
events:
  - id: login-success
    source: L04.03
    name: Successful authentication
    description: A trusted application records an accepted login
    required_fields:
      timestamp: Event time in UTC
      actor: Synthetic identity identifier
      outcome: Authentication decision
      request_id: Correlation identifier
    references: ["https://example.com/product-docs"]
  - id: login-failure
    source: L04.03
    name: Failed authentication
    description: A trusted application records a rejected login
    required_fields:
      timestamp: Event time in UTC
      actor: Synthetic identity identifier
      outcome: Authentication decision
      request_id: Correlation identifier
    references: ["https://example.com/product-docs"]
```

## Paired sources

Path: catalog/paired-sources.yaml.

Each entry has data_plane (source ID), control_plane (L09 source ID), service (product ID) and reason. This cloud-control-plane pairing applies to cloud-managed services. Supplier-specific SaaS audit streams and ordinary SaaS logs follow the producing-layer rule and are associated through the app component. Multiple data-plane IDs may reference a common L09 source. Pairs must be unique, resolve to valid catalog items, and satisfy the management-plane layer constraint. Examples use invented source IDs.

```yaml
pairs:
  - data_plane: L05.01
    control_plane: L09.01
    service: example.managed-broker
    reason: Managed service has a separate management audit stream
```

## Sample manifest

Path: `data/own/<vendor>/<product>/<log-type>/<format>/manifest.yaml`. Store one manifest per format directory containing a samples list. Each entry describes an atomic artifact under that directory's atomic/ subdirectory.

| Field | Meaning |
| --- | --- |
| id | `<vendor>.<product>.<log-type>.<event>.<format>[.<variant>]` |
| name, date, description | Sample title, review/last-modified date, description |
| environment | Synthetic or approved lab context identifier |
| technique | Optional ATT&CK technique list, empty for samples without a meaningful mapping |
| dataset | Nonempty list of own-zone repository-relative sample paths |
| references | Source documentation and relevant upstream URLs |
| sourcetypes | Optional list of upstream source labels preserved as provenance only |
| product, layer, source, event | References to the product and source/event registry |
| format | Payload encoding (e.g., xml, json, syslog) |
| provenance | origin, source reference, pinned revision and original hash for upstream-derived material, sanitiser_version, sanitised_on |
| sanitised | Boolean, must be true following validation, including for synthetic content |
| licence | Reviewed licence identifier applicable to the sample |

Use the requested Splunk-style field names while mapping the observed upstream manifest variants as specified in [datasets](04-datasets-and-vendoring.md). The sample's name is a stable descriptive label, and its project ID replaces the upstream dataset ID, which can be retained in provenance. Source and event fields enable validation against the baseline. Sourcetypes remain sample provenance; operative SIEM configuration is in siem/.

```yaml
samples:
  - id: example.web-api.audit.login-success.json
    name: Successful authentication
    date: "2026-12-21"
    description: Synthetic atomic authentication example
    environment: synthetic-lab
    technique: []
    dataset: [data/own/example/web-api/audit/json/atomic/login-success.json]
    references: ["https://example.com/product-docs"]
    sourcetypes: []
    product: example.web-api
    layer: L04
    source: L04.03
    event: login-success
    format: json
    provenance:
      origin: synthetic
      source: synthetic-lab
      sanitiser_version: illustrative-version
      sanitised_on: "2026-12-21"
    sanitised: true
    licence: pending-review
```

The sample path, sanitiser version and licence above are illustrative placeholders. An actual accepted manifest requires a real reviewed licence, payload and sanitisation evidence.

## Vendor lockfile

Path: data/vendor.lock.yaml. Each entry records the provider, upstream repository URL, upstream path, local path, pinned full commit SHA, SHA-256 digest of the exact retained file bytes, licence, pulled date and reviewed date/reviewer. The provider identifies the upstream fixture dataset; application suppliers are recorded separately in apps/. Every copied vendor file must have exactly one entry. Remove empty directory scaffolding as providers are populated; an empty .gitkeep is not an upstream file. Unused entries, LFS pointers in place of intended payload, path traversal and unexpected byte changes fail validation. The lockfile includes all selected upstream files. Phase 5 will establish the per-provider licence records and tool-generated review metadata.

```yaml
entries:
  - provider: example-provider
    repository: "https://example.com/upstream"
    upstream_path: fixtures/example.json
    path: data/vendor/example-provider/fixtures/example.json
    commit_sha: "<pinned-full-commit-sha>"
    sha256: "<sha256-of-retained-bytes>"
    licence: pending-review
    pulled: "2026-12-21"
    reviewed: "2026-12-21"
    reviewer: Security reviewer
```

No lock entry may use placeholders in an actual import.

## External mapping

Path: `mappings/<provider>.yaml`, including attack_data.yaml and elastic-integrations.yaml. The provider ID is required. Each mapping records external_id (provider dataset/test/stream ID), external_path or URL, commit_sha, source (catalog ID), event (where established) and rationale. One upstream artifact can cover multiple sources; declare distinct mapping rows. Retain the upstream ID without rewriting neutral catalog identifiers.

```yaml
provider: example-provider
mappings:
  - external_id: example-dataset
    external_path: fixtures/example.json
    commit_sha: "<pinned-full-commit-sha>"
    source: L04.03
    event: login-success
    rationale: Contains application authentication outcome
```

## SIEM binding

Proposed path: `siem/<platform>/<vendor>/<product>.yaml`. The platform and product identify the target. Each binding records source ID, event mappings, input selector, parser, field mappings and validation references. Platform-specific syntax belongs here. Attach version and review date when implemented.

```yaml
platform: splunk
product: example.web-api
bindings:
  - source: L04.03
    input_selector:
      sourcetype: "example:web:audit"
    parser: example-web-audit
    field_mappings:
      actor: user
      outcome: action
      timestamp: _time
      request_id: request_id
    event_mappings:
      - {event: login-success, selector: "action=success"}
      - {event: login-failure, selector: "action=failure"}
    acceptance_tests: [observe-success, observe-failure, parse-required-fields]
```

## Application mapping

Path: `apps/<application>.yaml`. Maintain one mapping for each application. Required fields include id, name, owner, components (unique component IDs with product references or explicit discovery placeholders), and target SIEM. Component IDs are scoped to the application; several applications can reference the same neutral product and source IDs. Record third_party as true (externally supplied service), false (internal component) or null (relationship under discovery). This describes the component’s service relationship; software dependencies used by internally operated components remain subject to applicable L11 requirements. For an externally supplied component, record a safe supplier identifier in supplier, or null while the supplier is unresolved. Associate both its applicable functional-layer streams and supplier-specific L12 streams with that component. The D6 view links to existing source assessments by component, source ID and collection target. Its discovery findings and links do not alter the producing-domain classification or duplicate coverage counts. For applicable source evidence, record source, observed_events, collection presence, quality_checks results, evidence date/reference and owner. An approved exclusion needs a reviewer and reason. Derive gap status at reporting time. A component with no product match is an unmapped discovery item.

```yaml
id: mortgage-app
name: Mortgage web application
owner: Application owner
target_siem: splunk
components:
  - id: api
    product: example.web-api
    third_party: false
    owner: Application log owner
    sources:
      - source: L04.03
        collection: present
        observed_events: [login-success]
        quality_checks:
          observe-success: pass
          observe-failure: unknown
          parse-required-fields: pass
        evidence:
          date: "2026-12-21"
          reference: synthetic-review-example
  - id: message-broker
    product: null
    third_party: null
    discovery_required: true
    owner: Middleware owner
```

The mortgage mapping above is a fictional worked example of a partial source and an unresolved product. The full example stack is described in [baseline method](02-baseline-method.md). Other applications can select different products and reuse the same example.web-api baseline, supplying their own evidence and component IDs. Real evidence references must be opaque, safe to share and resolvable by the reviewer through approved channels.

### Third-party and SaaS dependency discovery

An application may rely on an external service whose functional product and supplier-specific audit sources are still being assessed. The following illustrates discovery metadata for such a component; the supplier and product identifiers must be reviewed before real use.

```yaml
components:
  - id: external-identity-service
    product: null
    discovery_required: true
    third_party: true
    supplier: example-provider
    owner: Identity owner
```

Once resolved, its identity audit belongs in L01 and any independently available supplier-specific security stream belongs in L12. The application mapping connects both to the supplier relationship.

### Reuse across applications

The example below is an independent application mapping for a fictional internal inventory service. It uses the same product and source ID as the mortgage example, with its own component and evidence. The common baseline defines both required authentication events. The first application demonstrates partial coverage; the inventory example has confirmed absence of the source and therefore a missing status.

```yaml
id: inventory-service
name: Internal inventory service
owner: Inventory application owner
target_siem: splunk
components:
  - id: inventory-api
    product: example.web-api
    third_party: false
    owner: Application log owner
    sources:
      - source: L04.03
        collection: absent
        observed_events: []
        quality_checks:
          observe-success: unknown
          observe-failure: unknown
          parse-required-fields: unknown
        evidence:
          date: "2026-12-21"
          reference: synthetic-inventory-review
```

Both mappings can be evaluated with the same report mechanism. The examples are illustrative, and each real application supplies independently verified evidence.

## Scenario

Paths: scenarios/benign/, scenarios/adversarial/ and scenarios/cross-layer/. Required fields are id, type, name, layers, bindings, steps, expect, sanitised (true after validation), licence and provenance (source, sanitiser_version and sanitised_on, plus reviewed references to pinned inputs). Optional attack (technique IDs) and attack_flow (external narrative link) add context. Each step has t (relative duration from scenario start), exactly one backend (replay with own sample ID; emulate with tool and executable test ID; synthetic with event and product references), and optional repeat/every. Expectations contain detections, absent detections, expected events, required fields and cross-step equality/correlation assertions as relevant.

```yaml
id: SCN-EXAMPLE-001
type: benign
name: Accepted login
layers: [L04]
bindings: {user: demo-user, src_ip: 192.0.2.10}
steps:
  - t: 0s
    replay: {sample: example.web-api.audit.login-success.json}
expect:
  events: [{product: example.web-api, event: login-success, count: 1}]
  fields: [timestamp, actor, outcome, request_id]
  absent_detections: [Brute force]
provenance:
  source: synthetic-design
  sanitiser_version: illustrative-version
  sanitised_on: "2026-12-21"
sanitised: true
licence: pending-review
```

The provenance, sanitised flag and licence in this design sketch are provisional examples; production-quality scenario definitions require reviewed provenance and passing checks. See [scenarios](06-scenarios.md) for timing, emulation, synthetic steps and field correlation.

## Policy files

The following proposed structure belongs to the respective later-phase approvals. Security owners review all changes.

| File | Proposed fields and constraints |
| --- | --- |
| policy/sanitisation/org-terms.yaml | terms (value or pattern, category, case/normalisation), policy version. Sensitive rule inputs must be supplied from approved external configuration if committing them would leak organisational data. |
| policy/sanitisation/network-allowlist.yaml | IPv4/IPv6 ranges, reserved domains, approved synthetic hostname patterns and approver |
| policy/sanitisation/entity-rules.yaml | rules (id, entity type, deterministic detector/config, action, format scope), policy version |
| policy/sanitisation/exceptions.yaml | narrow rule/file scope, reason, named approver, review date, expiry, compensating controls |
| policy/freshness.yaml | review cadence, source/evidence age targets, severity and provider-specific overrides |

Illustrative policy entries (independent files).

```yaml
terms:
  - {value: fictional-company, category: synthetic-test, case_insensitive: true}
```

```yaml
ipv4_ranges: [192.0.2.0/24, 198.51.100.0/24, 203.0.113.0/24]
ipv6_ranges: []
domains: [example.com, example.net, example.org]
synthetic_hostname_patterns: []
```

```yaml
rules:
  - {id: ENTITY-EMAIL, entity: email, detector: email-pattern, action: reject}
```

```yaml
exceptions: []
```

```yaml
review_interval_days: 30
evidence_max_age_days: 90
```

The cadence and thresholds are proposals for owner review. The eventual policy may permit only narrow approved synthetic false positives, not real sensitive data.

## JSON Schema and semantic lint plan

Phase 2 introduces versioned JSON Schemas under model/schema/ (proposed JSON Schema Draft 2020-12). Validate taxonomy, tiers, product, baseline, events, pairs and application first; expand schemas as each later-phase type becomes active. Use explicit required keys, enum/range/pattern checks and closed objects where appropriate. Enforce oneOf for step backends. Reject duplicate YAML keys before schema validation. Preserve ordered steps and deterministic output.

JSON Schema verifies document shape; a repository linter verifies references spanning files, ID uniqueness and prefix/layer agreement, source-to-event and product ownership consistency, cloud-control-plane pairs, applicable source coverage, third-party component metadata and supplier/source linkage, SIEM-binding references, own-zone-only scenario sample resolution, stable path constraints and required provenance. Reject retired category IDs and ensure supplier-view references resolve to existing assessment rows rather than creating duplicate coverage entries. Enforce file/schema correspondence, timezone-aware dates, repeat timing and relative paths. Validate lock hashes and security policy through their own deterministic controls. Review schema evolution with existing inputs and require compatibility or a documented migration in the same PR.
