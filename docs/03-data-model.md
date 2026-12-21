# Data model

Proposed Phase 2 and later data contracts. YAML blocks are illustrative design documents, not actual policy, data captures, approved mappings or active lockfiles. The verified ATT&CK release details used for context are documented in [knowledge base](10-attack-knowledge-base.md).

## Separation of knowledge and policy

```mermaid
erDiagram
  ATTACK_RELEASE ||--|{ COLLECTION : contains
  COLLECTION ||--o{ DETECTION_STRATEGY : contains
  DETECTION_STRATEGY }o--|| TECHNIQUE : detects
  DETECTION_STRATEGY ||--o{ ANALYTIC : references
  ANALYTIC ||--o{ UPSTREAM_INPUT : references
  DATA_COMPONENT ||--o{ UPSTREAM_INPUT : identifies
  UPSTREAM_INPUT ||--o{ REVIEWED_MAPPING : resolved_by
  PRODUCT ||--o{ LOCAL_SOURCE : produces
  LOCAL_SOURCE ||--o{ LOCAL_EVENT : defines
  LOCAL_SOURCE ||--o{ REVIEWED_MAPPING : targeted_by
  REVIEWED_MAPPING }o--o{ LOCAL_EVENT : resolves
  LAYER |o--o{ LOCAL_SOURCE : classifies
  CROSS_CUTTING |o--o{ LOCAL_SOURCE : classifies
  PROFILE ||--|{ APPLICATION : used_by
  APPLICATION ||--|{ COMPONENT : contains
  PRODUCT |o--o{ COMPONENT : identifies
  COMPONENT ||--o{ ASSESSMENT : assessed_in
  LOCAL_SOURCE ||--o{ ASSESSMENT : assessed_for
```

All upstream entities and their relationships come from immutable STIX bundles. Do not maintain editable local copies of techniques, strategies, analytics or Data Components. Local input mappings reference the upstream data; event and source registries describe reviewed native telemetry. Each assessment is generated for the selected profile/application and has collection evidence distinct from upstream input metadata. Cross-cutting category and layer are exclusive classifications for a source.

## Identifiers and common conventions

- ATT&CK external IDs (T/DET/AN/DC, etc.), original STIX IDs, collection, object version and release are knowledge references.
- D1–D7, L01–L14, X1–X3 classify producers; reserve X4. Stable global source IDs such as L08.01 inherit the full padded layer/category prefix. Never derive domain from upstream ATT&CK collection names.
- Product IDs are vendor.product; event IDs are stable within a product and reference exactly one local source. Native event identifiers are strings. A mapping ID is unique within a product.
- Application component IDs are unique within the app. The collection target ID distinguishes target instances; a report is scoped to one selected app/profile/target.
- Use UTF-8 YAML, two spaces, no aliases or duplicate keys, quoted ISO dates, UTC timestamps, lowercase slugs and safe evidence references. Actual approved records must resolve their references; illustrative placeholders are forbidden in an approved compiled baseline.

## Knowledge lock

Path: knowledge/attack.lock.yaml. The lock contains the official release, immutable commit, licence reference, review date and all three collection files, bytes and SHA-256. The validated external cache is immutable input to detection/reference queries. The lock is created in Phase 2; the following illustrates the verified selected release.

```yaml
repository: "https://github.com/mitre-attack/attack-stix-data"
release: "20.1"
tag: v20.1
commit_sha: f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7
stix_version: "2.1"
licence_ref: LICENSE.txt
checked_on: "2026-12-21"
collections:
  - id: enterprise-attack
    path: enterprise-attack/enterprise-attack-20.1.json
    bytes: 55277605
    sha256: 539a843a7b53ed9749740b2123dddae3726b1a4831841c32aca740b011b910b5
  - id: mobile-attack
    path: mobile-attack/mobile-attack-20.1.json
    bytes: 6144331
    sha256: 632e2ec40848394f9873a7a3485fc32f92b861a4e7271f7e88e0cb02f11bb6af
  - id: ics-attack
    path: ics-attack/ics-attack-20.1.json
    bytes: 5291092
    sha256: 3f6448369f9135ade84ff6437479441530d0b262f910dca991879a7146b524ff
```

Actual review metadata includes the approved licence digest/notice reference, reviewer, date and retrieval record. The report identifies the exact lock digest, release, compiler version and reviewed input revision.

## Taxonomy

| File | Fields |
| --- | --- |
| model/domains.yaml | id, name, full_name |
| model/layers.yaml | id, domain ID, name, description |
| model/crosscutting.yaml | id, name, description |
| model/tiers.yaml | integer id (1–3), name, description |

```yaml
domains:
  - {id: D4, name: "Platform & infra", full_name: "Platform & infrastructure"}
  - {id: D7, name: "AI & agentic systems", full_name: "AI & agentic systems"}
```

```yaml
layers:
  - {id: L08, domain: D4, name: "Compute & OS", description: Host-generated compute and operating system audit}
  - {id: L14, domain: D7, name: "Agent orchestration & tool access", description: Agent and MCP tool-access audit}
```

```yaml
crosscutting:
  - {id: X2, name: Health, description: Collection and pipeline health}
```

```yaml
tiers:
  - {id: 1, name: Detection-critical, description: Required for timely detection}
```

All active entries are defined in [taxonomy](01-taxonomy.md). Enforce registered membership and prefix agreement, rather than hardcoding product or application assumptions in report tooling.

## Product

Path: `catalog/products/<vendor>/<product>/product.yaml`.

Required fields include id, vendor, product, name, description, reviewed knowledge-platform context and references to producer documentation. Version/edition and role constraints are recorded where applicable. Unknown or unsupported knowledge-platform associations remain discovery items.

```yaml
id: microsoft.windows
vendor: microsoft
product: windows
name: Windows
description: Illustrative operating system product
attack_context:
  - collection: enterprise-attack
    platforms: [Windows]
references: ["https://example.com/product-docs"]
```

The Windows product capability and scope of all following mappings are illustrative; real catalog references must be verified.

## Source registry

Path: `catalog/products/<vendor>/<product>/sources.yaml`.

Each entry identifies a producer stream, with globally unique id, name, producing layer/category, accountable owner role, applicability and product documentation references. Multiple native events can belong to one source. Keep source and event identity independent of an ATT&CK analytic or SIEM.

```yaml
product: microsoft.windows
sources:
  - id: L08.01
    name: Windows Security audit
    stream: windows-security-audit
    layer: L08
    owner: Windows log owner
    references: ["https://example.com/product-docs"]
```

## Reviewed native events

Path: `catalog/products/<vendor>/<product>/events.yaml`.

A minimal local registry of reviewed observables. Entries may be proposed mechanically from exact upstream event hints and approved by the product/log owner. Each entry includes id (product-scoped stable key), source ID, name, description, native_identifier or a reviewed producer-native event selector, logical required_fields, applicable product version/role conditions where relevant, and producer references.

Use a validated event ID or structured native-field equality selectors where appropriate. Keep the original upstream channel in the mapping and avoid executing arbitrary free-text expressions or treating an ambiguous channel string as a native event identifier. Supplemental product events have the same local shape.

```yaml
product: microsoft.windows
events:
  - id: logon-success
    source: L08.01
    name: Successful logon
    native_identifier: "4624"
    required_fields: [timestamp, actor, outcome, host]
    references: ["https://example.com/product-docs"]
  - id: logon-failure
    source: L08.01
    name: Failed logon
    native_identifier: "4625"
    required_fields: [timestamp, actor, outcome, host]
    references: ["https://example.com/product-docs"]
```

Do not copy a second list of ATT&CK strategies or techniques into each event. Derive those relationships through the upstream-reference mapping. A source/event key may appear in multiple mappings.

## Reviewed ATT&CK reference mapping

Path: `mappings/attack/<vendor>/<product>.yaml`.

The top-level product ID and verified ATT&CK release identify the scope. Each entry contains a unique product-scoped mapping id, exact upstream reference, mapping scope (platform, component role, version as needed), disposition, review evidence, and applicable local source/event keys.

An upstream reference key consists of collection, Data Component external ID, name and channel, preserving exact original values including punctuation/case. Resolve its corresponding Data Component STIX ID from the pinned collection. Optional analytic restrictions narrow the mapping if the same tuple has different meaning in different contexts. Multiple rules can map a tuple for distinct scopes; ambiguous overlapping mappings produce a discovery issue.

| Mapping status | Meaning |
| --- | --- |
| proposed | Candidate parser or reviewer suggestion awaiting acceptance. |
| reviewed | Applicable input mapped to verified local native events. |
| partial | Reviewed subset mapped; unresolved input portion and rationale retained. |
| unresolved | No verified local mapping exists; record reason and candidate context. |
| not_applicable | Reviewed exclusion for the stated scope with explicit reason. |

For active reviewed/partial/excluded records, require safe reviewer ID, review date, applicable producer docs and explanation. Store unresolved portions explicitly. Proposed/unresolved mappings cannot produce an approved requirement. A partial mapping can yield its accepted requirements and a separate unresolved selected-input finding.

```yaml
product: microsoft.windows
release: "20.1"
mappings:
  - id: domain-account-security-audit
    upstream:
      collection: enterprise-attack
      component: DC0088
      name: "WinEventLog:Security"
      channel: "EventCode=4624, 4625, 4768, 4769"
    analytic_ids: [AN0590]
    scope:
      platforms: [Windows]
      roles: [domain-joined-endpoint]
    status: partial
    source: L08.01
    events: [logon-success, logon-failure]
    unresolved:
      - native_hint: "4768, 4769"
        reason: Confirm producer role and applicability
    review:
      reviewer: synthetic-log-owner
      date: "2026-12-21"
      rationale: Illustrative local mapping of reviewed event subset
      references: ["https://example.com/product-docs"]
```

The upstream tuple is verified in the selected KB. The local source, event/role review, reviewer and status are only a hypothetical example. The actual mapper must verify product capabilities and approval in Phase 2. A mapping can cover one or many local events; aliases and duplicate derived events collapse to their registered source/event identity.

Preserve ATT&CK's source label as upstream metadata in this mapping. Local SIEM configuration remains separate from the neutral source registry.

## Product requirements and quality overlays

Path: `catalog/products/<vendor>/<product>/requirements.yaml`.

The source defaults supply local quality expectations and acceptance check names for use by compiled requirements. Local supplemental requirements supply a stable ID, approved policy group(s), source/event IDs, tier, driver(s), applicability and optional quality additions. These drivers cover requirements such as business audit, retention, time quality or SaaS/AI-specific controls where ATT&CK input extraction does not establish sufficient coverage.

```yaml
product: microsoft.windows
source_defaults:
  - source: L08.01
    quality:
      max_ingestion_lag_seconds: 300
      max_clock_skew_seconds: 60
      acceptance_tests: [parse-required-fields, verify-event-presence]
supplemental_requirements:
  - id: required-logon-audit
    groups: [core-audit]
    source: L08.01
    events: [logon-success, logon-failure]
    tier: 2
    drivers:
      - framework: internal-policy
        reference: pending-policy-review
        rationale: Establish login context for investigations
```

Example thresholds and policy references are provisional. An approved profile can use this requirement group along with ATT&CK input selections. Both can resolve to the same local event; retain both drivers in the compiled output. Do not hand-edit a generated baseline in catalog/.

## Logging profile

Path: `profiles/<profile-id>.yaml`.

A profile contains a stable ID, name, review metadata, approved ATT&CK selections (technique, detection-strategy or analytic external ID and collection), priority, driver and optional explicit input applicability decisions, plus local requirement group IDs. All currently active KB references are available for discovery independently of the selected requirements.

The first compiler supports explicit technique/strategy/analytic selectors. A technique expands through active detection-strategy and analytic relationships; a strategy expands to active analytics; an analytic selects its own references. Apply app platform/role/product scope and reviewed mappings. Use KB group, tactic, campaign, software, mitigation and other context to propose selections for human review. Broader context selector convenience can be added when approved; do not assert that all related techniques or all three collections apply to one component.

```yaml
id: identity-pilot
name: Illustrative identity logging profile
attack:
  selections:
    - collection: enterprise-attack
      kind: analytic
      id: AN0590
      tier: 1
      driver:
        framework: internal-policy
        reference: pending-policy-review
        rationale: Investigate suspicious domain account logons
  input_exclusions: []
local_groups: [core-audit]
review:
  reviewer: synthetic-security-owner
  date: "2026-12-21"
```

An input exclusion identifies the selected analytic and exact reference key, applicable component/product/role scope, rationale, reviewer, decision date and expiry if temporary. Selected inputs with unknown applicability or no usable mapping remain unresolved required inputs. An approved non-applicable or alternative-input decision is necessary to exclude them from the required view.

## Cloud paired sources

Path: catalog/paired-sources.yaml.

Link separately producing cloud-managed data-plane and L09 management streams, with data_plane, control_plane, service (product ID) and reason. SaaS supplier-specific streams and functional streams remain classified separately under the application relationship. A shared control-plane source may serve several product scope pairs.

```yaml
pairs:
  - data_plane: L05.01
    control_plane: L09.01
    service: example.managed-broker
    reason: Separate cloud management audit stream
```

## Application inventory and evidence

Path: `apps/<application>.yaml`.

Required top-level id, name, owner, profile ID, target (platform and safe collection-target identifier) and components. A component has unique id, product ID or explicit unresolved product, roles/version where known, owner, third_party (true/false/null), supplier alias for external relationships, source applicability decisions and date-scoped evidence for its collection target. Do not assume any AI, SaaS, Mobile or ICS component is present in a specific application. Include unresolved relationships and missing product/scope data.

For each source, evidence records presence (present, absent or unknown), review date, safe reference, event observations with fields and individual checks, and source quality checks where relevant. The absence of an evidence entry is unknown. Derive coverage status rather than manually authoring it.

```yaml
id: synthetic-windows-pilot
name: Synthetic Windows application
owner: Application owner
profile: identity-pilot
target:
  platform: splunk
  id: demo-validation-target
components:
  - id: app-host
    product: microsoft.windows
    roles: [domain-joined-endpoint]
    version: null
    owner: Windows log owner
    third_party: false
    evidence:
      - source: L08.01
        presence: present
        date: "2026-12-21"
        reference: synthetic-review-example
        events:
          - id: logon-success
            observation: present
            fields: [timestamp, actor, outcome, host]
            checks: {parse-required-fields: pass}
          - id: logon-failure
            observation: unknown
            fields: []
            checks: {}
        quality_checks:
          ingestion_lag: pass
          clock_skew: pass
  - id: external-idp
    product: null
    discovery_required: true
    owner: Identity owner
    third_party: true
    supplier: demo-provider
```

The Windows example demonstrates partial evidence for one local source. Other required inputs from the selected analytic remain unresolved until reviewed and mapped; no actual deployment is claimed. The external dependency has a discovery finding. Link both functional and L12 supplier-specific audit sources to the external component when known.

The first mortgage example uses its own profile and reusable product IDs for actual applicable products. The same schema supports any app. A scope exclusion must reference the component/source/event or selected input, reason, reviewer and review/expiry details; approved exclusions alone change applicability. Unresolved roles or supplier identity remain visible.

## Generated baseline and gap outputs

Generated under reports/ by the compiler and report tools. These are not manually edited. Keep normalized required assessments, unresolved selected inputs and other discovery candidates distinct.

Required event assessment key: app + component + local source + local event + collection target. Merge all ATT&CK/analytic references and local drivers for that key. Preserve expected required fields, quality checks, tier, applicability, evidence state and dates. A grouped source assessment has a derived status over its required events; see [baseline method](02-baseline-method.md).

```yaml
application: synthetic-windows-pilot
profile: identity-pilot
target: demo-validation-target
attack_release: "20.1"
assessments:
  - component: app-host
    source: L08.01
    layer: L08
    domain: D4
    tier: 1
    required_events: [logon-success, logon-failure]
    observed_events: [logon-success]
    status: partial
    analytic_refs: [AN0590]
    local_requirement_refs: [required-logon-audit]
unresolved_required:
  - analytic: AN0590
    component: app-host
    input: "DC0032 / WinEventLog:Sysmon / EventCode=1"
    reason: No reviewed product-source mapping
```

The example is abbreviated. The actual compiled output includes every selected input and decision, exact upstream tuple references, mapping IDs, product evidence, required/observed fields, checks, provenance metadata and other discovery findings. A supplier view links to these assessment keys and does not create extra source counts.

## Fixture manifest and provider lock

ATT&CK knowledge acquisition and sample data use separate zones and locks. The MITRE KB contains telemetry guidance; raw sample payloads require independent licence/safety review.

Owned sample manifest: `data/own/<vendor>/<product>/<log-type>/<format>/manifest.yaml`. Use one samples list per format directory and the requested Splunk-style fields with neutral source and native event references.

```yaml
samples:
  - id: microsoft.windows.security.logon-success.xml
    name: Synthetic successful logon
    date: "2026-12-21"
    description: Illustrative event fixture metadata
    environment: synthetic-lab
    technique: []
    dataset: [data/own/microsoft/windows/security/xml/atomic/logon-success.xml]
    references: ["https://example.com/product-docs"]
    sourcetypes: []
    product: microsoft.windows
    layer: L08
    source: L08.01
    event: logon-success
    format: xml
    provenance:
      origin: synthetic
      source: synthetic-lab
      sanitiser_version: illustrative-version
      sanitised_on: "2026-12-21"
    sanitised: true
    licence: pending-review
```

Required own provenance includes source, source revision/hash for derived material, sanitiser version/date, licence and actual validation. The fixture path and approval placeholders are illustrative only. Upstream technique tags are sample context, not the authoritative product event mapping. Sourcetypes can be retained as source metadata, with operative binding details under siem/.

Fixture vendor lock: data/vendor.lock.yaml. Each entry records provider, repository, pinned full commit SHA, upstream path, local path, hash, applicable licence, pull date and review evidence. Every copied file is verified against the lock. Only empty scaffolding placeholders are exempt.

```yaml
entries:
  - provider: example-fixture-provider
    repository: "https://example.com/upstream"
    upstream_path: fixtures/example.json
    path: data/vendor/example-fixture-provider/fixtures/example.json
    commit_sha: "<pinned-commit>"
    sha256: "<exact-sha256>"
    licence: pending-review
    pulled: "2026-12-21"
    reviewed: "2026-12-21"
    reviewer: synthetic-reviewer
```

Fixture dataset mapping: `mappings/fixtures/<provider>.yaml`, separate from ATT&CK references.

```yaml
provider: example-fixture-provider
mappings:
  - external_id: example-fixture
    external_path: fixtures/example.json
    commit_sha: "<pinned-commit>"
    product: microsoft.windows
    source: L08.01
    event: logon-success
    rationale: Illustrative correspondence to a reviewed native event
```

## SIEM bindings

Path: `siem/<platform>/<vendor>/<product>.yaml`. Associate selectors, parser settings, native-to-logical field mappings and acceptance references with neutral product/source/event keys. This is the only zone for operational SIEM syntax.

```yaml
platform: splunk
product: microsoft.windows
bindings:
  - source: L08.01
    input_selector:
      sourcetype: "example:windows:security"
    parser: example-windows-audit
    field_mappings:
      actor: user
      outcome: action
      timestamp: _time
    event_mappings:
      - {event: logon-success, selector: "EventCode=4624"}
    acceptance_tests: [parse-required-fields, verify-event-presence]
```

## Scenario

Path: scenarios/benign/, adversarial/ or cross-layer/. Required id, type, name, layers, bindings, steps, expect, sanitisation, licence and provenance. Optional ATT&CK technique, detection strategy/analytic reference (with release) or Attack Flow link establishes the intended test context. Replay resolves owned sample IDs only; emulate invokes a pinned external tool test, and synthetic uses an approved generator. Each step has one backend, time offset, and optional repeat/every.

```yaml
id: SCN-EXAMPLE-001
type: benign
name: Successful logon
layers: [L08]
bindings: {user: demo-user, src_ip: 192.0.2.10}
steps:
  - {t: 0s, replay: {sample: microsoft.windows.security.logon-success.xml}}
expect:
  events: [{product: microsoft.windows, event: logon-success, count: 1}]
  fields: [timestamp, actor, outcome]
  absent_detections: [Brute force]
provenance:
  source: synthetic-design
  sanitiser_version: illustrative-version
  sanitised_on: "2026-12-21"
sanitised: true
licence: pending-review
```

See [scenarios](06-scenarios.md) for sample validation and later detection-test evidence.

## Policy files

| File | Purpose and proposed fields |
| --- | --- |
| policy/sanitisation/org-terms.yaml | Configured terms/patterns, category and normalisation. Confidential terms supplied through approved external configuration. |
| policy/sanitisation/network-allowlist.yaml | Allowed documentation and approved synthetic IP ranges, domains and host patterns. |
| policy/sanitisation/entity-rules.yaml | Deterministic rule ID, entity type, detector, action, format scope and version. |
| policy/sanitisation/exceptions.yaml | Exact rule/file scope, reason, reviewer, review date, expiry and compensation. |
| policy/freshness.yaml | KB update check cadence, fixture review intervals, evidence age thresholds and documented overrides. |

Illustrative separate policy files.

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
attack_release_check_days: 30
fixture_review_days: 30
evidence_max_age_days: 90
```

Freshness periods are proposals; approved evidence freshness and expired exception rules have their respective coverage/gating effects.

## Schema and semantic validation

Use versioned JSON Schemas under model/schema/ for project-authored YAML. Prefer Draft 2020-12, explicit enum/range/pattern constraints, review of shape evolution and duplicate-key rejection. Validate KB JSON according to the pinned ATT&CK/STIX format; use the existing official model where suitable.

Local lint checks ID/prefix uniqueness, retired IDs, product/source/event ownership, exact upstream references and release consistency, mapping scope conflicts/partial states, profile selections, cloud pairs, supplier linkage, evidence references/dates, own-zone scenario sample IDs, safe relative paths and provenance. A legitimate unresolved discovery item is represented and reported; a malformed local approval, invalid reference or integrity failure is an error. Never silently accept an incompatible release or drop a selected input during joins.
