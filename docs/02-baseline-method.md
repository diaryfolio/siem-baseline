# Baseline compilation and gap assessment

A security logging baseline is the reviewed set of telemetry requirements applicable to a particular application. MITRE ATT&CK® supplies the primary detection-oriented candidate catalog. Local profiles, mappings, product capabilities and supplemental policy turn those candidates into concrete requirements. Collection evidence determines coverage.

## 1. Discover candidates from the full KB

Use the pinned Enterprise, Mobile and ICS collections described in [knowledge base](10-attack-knowledge-base.md). Enumerate active strategies, analytics and Data Component log references, including permutations without linked analytics. Preserve their exact source/channel strings, stable IDs, platform scope and originating references.

Resolve the application's inventory to known products, versions, deployment roles, ATT&CK platforms and relevant supplier relationships. Match the available product mappings to the upstream references. Analytics on relevant platforms, and component-level source permutations matching deployed products, appear as candidates. Keep unmatched or ambiguous references visible as applicable discovery findings. An incomplete inventory or unknown platform produces an unresolved scope finding.

Use technique, tactic, group, campaign, software or other available KB context to explore threats that may influence selection. Discovery over the complete KB and selection of mandatory telemetry serve separate purposes.

## 2. Review mappings and product applicability

For each relevant upstream reference, identify the concrete producing stream and product-native events. Prefer existing reviewed mappings and event selectors. A deterministic source-specific parser can propose event codes from unambiguous upstream channel strings. Review product documentation, roles, versions, configuration, and the scope of each input before accepting its mapping. Human review handles free-text hints, partial matches, alternate telemetry and missing product capabilities.

Assign one local source ID using [taxonomy](01-taxonomy.md). For an applicable cloud-managed service, include the distinct data plane and control plane sources. Keep supplier-specific L12 audit and functional-layer coverage separate, linking each through the supplier relationship in the app inventory. Apply the same scope rules for AI model and agent/MCP streams (L13/L14). Preserve source and observable IDs across release updates.

## 3. Select logging requirements and priority

A reviewed logging profile selects threat techniques, detection strategies or platform analytics as requirement drivers and enables local policy groups. A high-level selection expands through the pinned KB to its active analytics. For a selected analytic, evaluate its references against actual component/platform/role scope. Applicable reviewed mapped inputs are required unless an approved, explicit scope or alternative-input decision says otherwise. Required but unresolved inputs remain open findings. Shared inputs across multiple analytics resolve to a single collection requirement with all originating drivers attached.

Record target outcomes, rationale and priority for each selected analytic or local policy requirement. Profiles can be reused across applications, with reviewed application-specific applicability/exclusions when necessary. Candidate status remains visible for relevant analytics and sources awaiting approval.

| Tier | Meaning |
| --- | --- |
| Tier 1 | Detection-critical — required for timely detection and response. |
| Tier 2 | Investigation — required to establish context, scope or incident history. |
| Tier 3 | Compliance/retention — required for an approved compliance or retention purpose. |

Choose the highest priority among overlapping requirements (Tier 1 before 2 before 3), retaining all requirement drivers. Use the threat context and operational need to justify priority. A mapped technique, strategy or Data Component can be one driver alongside CIS, PCI-DSS and approved internal policy.

## 4. Supplement the KB with local requirements

Product requirements define local event selectors, required fields or quality where the upstream evidence is incomplete. Supplemental requirements address business/security audit, internal controls, compliance/retention, collection health, time quality, supplier and AI-specific controls where applicable.

A supplemental requirement can reference an existing source/event even when that event also supports an ATT&CK selection. Do not maintain a second hand-authored copy of technique-to-event relationships. Product source and event registries contain the reviewed native identities that this assessment uses; the compiler extracts upstream relationships automatically.

## 5. Compile the application baseline

```mermaid
flowchart TD
  KB["Pinned KB: active analytics and DC inputs"] --> Discover["Platform/product scoped candidates"]
  Inventory["Application components and roles"] --> Discover
  Map["Reviewed source and event mappings"] --> Discover
  Profile["Approved profile selections and tier"] --> Required["Baseline compiler"]
  Discover --> Required
  Local["Local requirement groups and quality criteria"] --> Required
  Required --> Dedup["Merge by component + source + event + collection target"]
  Dedup --> Rows["Required collection rows with all drivers"]
  Discover --> Open["Unreviewed, unmapped, ambiguous or excluded inputs"]
  Required --> Open
```

The compiler accepts the verified knowledge release, registered taxonomy, product definitions/mappings, a selected app inventory and its approved profile. A deterministic result includes:

- Required source/event/field/quality expectations and their owner, tier, applicability and traceable input lineage (collection, release, DET/AN/DC references or local driver).
- Relevant discovery candidates and decisions, including mapped but unselected, unreviewed, unresolved, approved scope exclusions and known unavailable source capabilities.
- Unresolved required analytic inputs and missing product/scope definitions. These are reported even when no local source ID can yet be assigned.
- Product references and applicable paired-source rows; the supplier dependency view links assessments to third-party relationships.

Deduplicate by application, component, local source ID, event ID and collection target, retaining all contributing analytic and policy references. Multiple DC/AN links to the same event are additional lineage, not additional collection rows. Keep both data-plane and control-plane streams visible when applicable. Required field and quality rules come from the reviewed product/profile inputs. If they conflict, expose a reviewable conflict instead of selecting an arbitrary value.

A scope exclusion requires documented applicability evidence, reason, approval and review/expiry as specified in the data model. A candidate with an unsupported product event remains a discovery gap. A selected analytic with an unresolved source reference remains an unresolved requirement until it can be assessed.

## 6. Evaluate collection evidence and report gaps

The compiled baseline is the left-hand side; dated, reviewed application evidence is the right-hand side. Evaluate each required source/event against the actual selected collection target.

```mermaid
flowchart TD
  Baseline["Compiled mandatory requirements"] --> Compare["Assess collection per component/source/event"]
  Evidence["Application-specific dated observation and quality checks"] --> Compare
  Compare --> Gaps["Coverage rows and gaps"]
  Unresolved["Discovery and unresolved required inputs"] --> Report["Application gap report"]
  Gaps --> Report
  Report --> Domains["Local domain/layer/tier view"]
  Report --> Attack["ATT&CK analytic and telemetry view"]
  Report --> Suppliers["D6 supplier relationship view"]
```

| Status | Rule |
| --- | --- |
| onboarded | All must-have observations, required fields and applicable quality checks have current passing evidence. |
| partial | Some required evidence passes, but additional required events/fields/checks are absent, failed or unverified. |
| missing | Source or all required observations are confirmed absent. |
| unknown | Evidence is missing, stale, unreliable or scope unresolved. An input awaiting mapping is surfaced separately as an unresolved requirement/candidate. |
| not_applicable | Documented and approved exclusion from that app/component scope. |

Quality checks evaluate parsing, field completeness, timestamps, freshness, ingestion lag and agreed minimum event coverage. Record event-level evidence where available; do not infer collection of all required events from mere source presence or an existing SIEM parser. Bindings are platform-specific and refer to neutral source IDs. A separate test result is necessary to establish detection effectiveness.

A source-level roll-up groups required events by component, source and target. Classify the row as onboarded only when all applicable events and quality rules pass. Exclude approved not-applicable rows from the denominator. Include applicable unknown rows. Calculate evidenced coverage as onboarded source assessments divided by applicable compiled source assessments. If none are assessable, the percentage is undefined. Report counts of pending/unresolved selected inputs, ambiguities and discovery candidates outside that denominator; a high assessable-coverage score is incomplete while required inputs are unresolved.

### Required report views

| View | Contents |
| --- | --- |
| Baseline | Compiled sources, event selectors, fields, tier, owner, rationale, review and ATT&CK/local lineage. |
| Application gaps | Observed/required event counts, quality findings, evidence reference/date, status, accountable owner and priority. |
| Discovery | Relevant candidates, unresolved mandatory inputs, product and applicability gaps, accepted exclusions and selection status. |
| Coverage summary | Counts by the seven domains, fourteen layers, three cross-cutting categories, tiers and statuses; explicit denominator and unresolved counts. |
| ATT&CK telemetry | Selected strategies/analytics/techniques and linked input/event status; identify unavailable or unresolved inputs. Keep tested detection results as distinct evidence. |
| Supplier dependencies (D6) | Safe supplier and component aliases, owner, linked functional and supplier-specific coverage rows. Links never add duplicate source counts. |

Reports include selected app/profile, target, UTC generation/evidence timestamps, pinned ATT&CK release/lock hash and versions of reviewed inputs/tooling. Same inputs and fixed as-of date produce the same assessments.

## Worked example — ATT&CK input to application coverage

Verified at v20.1, AN0590 under DET0210 includes Windows Security channel hints for 4624, 4625, 4768 and 4769 and separate Sysmon references. See [knowledge base](10-attack-knowledge-base.md#verified-example-and-practical-implications) and [DET0210](https://attack.mitre.org/detectionstrategies/DET0210/).

Illustrative policy and evidence for a synthetic Windows component:

| Stage | result |
| --- | --- |
| Upstream | AN0590 and its exact DC/source/channel references are extracted automatically. |
| Match/review | Proposed L08 Windows Security source mapping resolves the explicitly reviewed event keys. Applicability of other hinted events and Sysmon sources is assessed by product role. |
| Policy | Profile selects AN0590 as a Tier 1 requirement with an internal detection driver. Unmapped required inputs are reported for resolution. |
| Evidence | One reviewed mandatory observable is confirmed with required fields, another lacks verification. |
| Report | Applicable source is partial; any unresolved Sysmon or role-specific requirement is also shown. ATT&CK view references AN0590 and its input statuses. |

The source IDs, product capabilities and evidence in this example are design placeholders. Actual event selectors and where they are available must be verified with the vendor and product owners.

## Worked example — mortgage application

![Fictional mortgage application stack](diagrams/mortgage-stack.svg)

The initial mortgage application has React, Node.js, Java/Tomcat, MongoDB and Oracle on Kubernetes and AWS. Start with the initial D3 producers, then expand to the rest of the stack. Use the complete KB to discover relevant input hints by reviewed mappings and platform/role context for these products. Where ATT&CK lacks an applicable observable, add a reviewed local supplement with a reason and minimum events.

| Layer | Candidate producer in the example | Proposed required telemetry direction | Initial work |
| --- | --- | --- | --- |
| L01 | IdP (discovery) | Authentication, MFA, privilege changes | Discover applicable service and source references |
| L02–L03 | Edge/network (discovery) | Denied requests and network/security actions | Resolve actual products and relevant analytics |
| L04 | React via trusted backend, Node.js and Java application audit | Login outcomes, access decisions, significant application workflow audit | Map available ATT&CK inputs and supplement business events |
| L05 | Tomcat; optional broker (discovery) | Access/runtime and broker security audit | Verify native producer and applicable cloud pair |
| L06 | MongoDB and Oracle audit | Authentication, privilege changes and sensitive access | Verify product roles, editions, audit capabilities and applicable ATT&CK inputs |
| L07–L09 | Kubernetes control plane, nodes and AWS | Audit, runtime operations, cloud security APIs and findings | Include data/control-plane scope and verified applicability |
| L10–L12 | Software delivery, artifact integrity and suppliers (discovery) | CI/CD audit, trust decisions, supplier-specific events | Resolve products, incoming references and supplier links |
| L13–L14 | AI/MCP (if applicable) | Model-policy/usage decisions, agent/tool authorization | Discover applicability if an AI component exists; product capability is unverified |
| X1–X3 | Time, collection/tooling health and security tooling | Time quality, source silence/lag, parser outcomes, security-tool findings | Use appropriate upstream guidance and local policies |

All requirements, tiers, source IDs and app mappings require review in Phase 2. Use synthetic or approved sanitised summary evidence. This example drives the initial reusable product mappings; the compiler also evaluates a second synthetic application using different components, proving that application choices are independent of the knowledge graph.

## Additional application contexts

The complete KB supports Enterprise, Mobile and ICS discovery. AI-assisted services may have model/inference (L13) or MCP/agent/tool (L14) observables that require reviewed native sources or local policy. Assess credential events by their identity producer and hosted AI supplier relationships in D6; related functional telemetry stays in its own layer. AI telemetry is applicable only when such producers are present.

Later phases add Splunk bindings, approved fixtures and correlated detection tests. Keep collection evidence review operationally useful before scenario tooling is available.
