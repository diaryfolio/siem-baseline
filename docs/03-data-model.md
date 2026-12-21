# Minimal data contracts

Phase 2 requires only three kinds of authored YAML records. ATT&CK objects, candidate rows and compiled baselines are derived directly from the pinned knowledge. The examples below illustrate the contract and contain no approved configuration or real evidence.

```mermaid
flowchart LR
  Lock["attack.lock.yaml"] --> KB["Complete external STIX cache"]
  Policy["baseline.yaml"] --> Tool["Assessment tool"]
  App["apps/<app>.yaml"] --> Tool
  KB --> Tool
  Tool --> Report["Generated reports"]
```

## 1. ATT&CK lock

Root file: attack.lock.yaml. Record the release, immutable commit, collection paths, hashes, sizes, licence and approval references. The full verified v20.1 starting values are already recorded in [knowledge base](10-attack-knowledge-base.md#verified-release). Keep the bundle files and any derived indexes in the external verified cache.

The source reference identity comprises the pinned release, collection, Data Component STIX/external ID, exact name and channel. Analytic occurrence keys retain the analytic ID. Resolve both ATT&CK identifiers through STIX rather than manually defining local copies.

## 2. Shared baseline policy

Root file: baseline.yaml. Keep four core sections.

| Section | Purpose |
| --- | --- |
| taxonomy | The seven local domains, fourteen layers and three cross-cutting categories |
| selections | Approved ATT&CK technique, strategy or analytic IDs, applicability scope, driver and tier |
| source_rules | Reusable product/role/platform rules linking upstream source names to native streams and extraction grammar |
| supplements | Native requirements driven by local policy or upstream gaps |

Quality defaults and review metadata are shared. A source rule specifies the applicable collection, product and platform/role/version or edition constraints where necessary, source name, native stream, classification, owner, required fields and checks, reviewed parser and evidence of approval. Scope, quality applicability and product capability require review. A tested, source-specific parser can derive canonical native field/value selectors from supported channel syntax. Unsupported forms or unverified event applicability remain unresolved. A narrowly scoped tuple override may handle a special case, and reviewed exclusions may identify unsupported hints or approved alternatives. Require an explicit combination when an input needs multiple streams. Ambiguous overlaps remain findings.

This example shows a partial Windows rule and a policy selection. The taxonomy excerpt refers to the complete [taxonomy table](01-taxonomy.md). Product capabilities, owner, scope, selector subset and approvals are placeholders.

```yaml
taxonomy:
  domains: {D4: "Platform & infra"}
  layers:
    L08: {domain: D4, name: "Compute & OS"}
  cross_cutting: {}
quality:
  evidence_max_age_days: 90
  max_ingestion_lag_seconds: 300
  max_clock_skew_seconds: 60
selections:
  - collection: enterprise-attack
    kind: analytic
    id: AN0590
    scope: {product: microsoft.windows}
    tier: 1
    driver: approved-identity-policy-reference
    review: {by: synthetic-security-owner, date: "2026-12-21"}
source_rules:
  - scope:
      collection: enterprise-attack
      product: microsoft.windows
      platform: Windows
      role: domain-joined-endpoint
    upstream_name: "WinEventLog:Security"
    stream: windows-security
    classification: L08
    owner: Windows log owner
    required_fields: [timestamp, actor, outcome, host]
    checks: [parse]
    extraction:
      grammar: event-code-list
      native_field: EventCode
      verified_values: ["4624", "4625"]
    review:
      by: synthetic-log-owner
      date: "2026-12-21"
      reference: approved-producer-documentation
      release: "20.1"
supplements: []
```

The verified ATT&CK analytic references four Security event codes and two other Sysmon inputs. The illustrative rule accepts two codes. Its remaining codes and unmatched Sysmon inputs must appear as unresolved selected requirements. Reuse the rule for other compatible analytic references at the reviewed release. For a wholly verified grammar and scope, the tool can derive applicable selectors without enumerating a separate list of local events. Where product capabilities are uncertain, use a reviewed subset or retain the affected hints as unresolved. Confirm scope, thresholds and rule parser behaviour in Phase 2.

If needed, a supplement states product/role scope, native stream and selector, classification, tier, owner, policy driver, required fields or checks, and review evidence. A supplement may share the same stream and selector as an ATT&CK-derived requirement, with both drivers retained. Source identity is the stable product-scoped stream key. Native identity is the canonical field/value selector (or a reviewed structured predicate). Layers are attributes used for grouping, so no centrally assigned source sequence or independent event ID is needed.

## 3. Application inventory and evidence

Path: apps/<app>.yaml. Each safe application alias defines its owner, collection target, components, optional additional ATT&CK selections, documented applicability decisions, and dated evidence. A component carries a stable in-app ID, product, reviewed ATT&CK context, known roles/version, owner and optional supplier alias. Link managed-service components to the responsible control-plane component; the evidence is recorded once on each actual component.

Evidence uses the same native stream and canonical selector as the compiled requirement. Record source presence, date, evidence reference, observed events, verified field names and quality results, using safe summaries only. Missing or stale evidence becomes unknown. A source rule may identify a required stream even if the inventory has no corresponding evidence. Report incomplete product context, roles, dependencies and source scope visibly. Add an approved exclusion or alternative only with exact affected selection/input/selector, reason, scope, reviewer, date and any expiry. Unknown applicability stays unresolved.

```yaml
id: synthetic-windows-pilot
name: Synthetic Windows application
owner: Application owner
target: {platform: splunk, id: demo-target}
components:
  - id: app-host
    product: microsoft.windows
    attack_context:
      - {collection: enterprise-attack, platform: Windows}
    roles: [domain-joined-endpoint]
    version: null
    owner: Windows log owner
    review: {by: synthetic-app-owner, date: "2026-12-21"}
    evidence:
      - stream: windows-security
        presence: present
        date: "2026-12-21"
        reference: synthetic-review-example
        quality: {ingestion_lag: pass, clock_skew: pass}
        events:
          - selector: {EventCode: "4624"}
            observation: present
            fields: [timestamp, actor, outcome, host]
            checks: {parse: pass}
          - selector: {EventCode: "4625"}
            observation: unknown
  - id: external-idp
    product: null
    supplier: demo-provider
    owner: Identity owner
additional_selections: []
scope_decisions: []
```

The app example uses the shared policy directly. A real app can add approved selection IDs with the same shape as the shared selections. Record supplier relationships and actual source links through component IDs. Keep operational access/query credentials outside these records. Evidence may come from any SIEM or an approved assessment. Splunk is the first target.

## Generated assessment

Deduplicate by application, component, native stream, canonical selector and target. A requirement may have numerous DET/AN/DC and policy drivers. Retain all provenance. The report groups native selectors into stream rows and includes evidence status, priority and owner, while showing unresolved selected input keys and unselected discovery candidates alongside coverage.

```yaml
application: synthetic-windows-pilot
target: demo-target
attack_release: "20.1"
assessments:
  - component: app-host
    stream: windows-security
    classification: L08
    tier: 1
    status: partial
    required:
      - {EventCode: "4624"}
      - {EventCode: "4625"}
    observed:
      - {EventCode: "4624"}
    analytics: [AN0590]
unresolved_selected:
  - analytic: AN0590
    source: "WinEventLog:Security"
    channel: "EventCode=4624, 4625, 4768, 4769"
    remaining_hints: ["4768", "4769"]
    reason: Producer role and event applicability require review
```

The example is abbreviated. The real output contains release/lock and input revisions, complete exact source-reference lineage, evidence dates and checks, every unresolved selected input (including Sysmon) and supplier-linked summaries. Reports are generated under reports/ and ignored by Git.
