# Scenarios

Atomic samples validate individual native event formats and parsing. Sequences combine reviewed samples or executable tests to validate collection, temporal relationships and detection expectations across producers. Select validation cases from compiled logging requirements and relevant MITRE ATT&CK® analytics, with supplemental cases for local policy.

## Content types

| Type | Purpose and examples |
| --- | --- |
| Atomic | One representative event and manifest under data/own/. Use variants when meaningful differences affect parsing (e.g., a successful network logon vs interactive logon). |
| Benign | An expected workflow such as successful login and approved database access, with required events and absence of specific unwanted alerts. |
| Adversarial | An ordered security behaviour, such as multiple failed logons followed by success and account creation. |
| Cross-layer | A sequence involving distinct producer layers, such as cloud credential misuse, Kubernetes exec and database access. |

A scenario lives in `scenarios/<type>/`. Define reusable behaviour independently of any one application estate, using product/source events and synthetic bindings to describe the selected validation context. It references reviewed atomic sample IDs only from data/own/, and may reference existing executable test IDs or approved synthetic generators. Definitions describe expected behaviour and observations in SIEM-neutral terms. Platform-specific field/alert matching is implemented separately in siem/.

## Reuse and verified upstream state

We use the requested Splunk-style sample manifest fields as the project-facing structure (id, name, date, description, environment, technique, dataset, references, sourcetypes), plus product, layer, source, event, format, provenance, sanitised and licence. The actual upstream Splunk manifest fields differ in the pinned template; [datasets](04-datasets-and-vendoring.md) explains the verified field translation.

The following upstream projects and executable definitions were checked from their primary repositories on 2026-12-21. Default-branch commit dates were obtained from the GitHub commit API.

| Project | Latest observed commit (UTC) | Reuse |
| --- | --- | --- |
| MITRE CTID Attack Flow | [5f904bb](https://github.com/center-for-threat-informed-defense/attack-flow/commit/5f904bb759786d57268e0517a360add8a8c50243), 2026-11-16 21:46:06Z | Existing representation of sequences of adversary actions; reference its narrative using optional attack_flow URL. [Project README](https://github.com/center-for-threat-informed-defense/attack-flow/blob/5f904bb759786d57268e0517a360add8a8c50243/README.md) |
| Atomic Red Team | [a0e3f9b](https://github.com/redcanaryco/atomic-red-team/commit/a0e3f9bc69fed2fd711bd1f1aa87a40c33482fe6), 2026-11-06 23:36:18Z | ATT&CK-mapped executable tests. T1136.001 includes a Windows local account creation test with GUID 6657864e-0323-4206-9344-ac9cd7265a4f. [Pinned test YAML](https://github.com/redcanaryco/atomic-red-team/blob/a0e3f9bc69fed2fd711bd1f1aa87a40c33482fe6/atomics/T1136.001/T1136.001.yaml) |
| Stratus Red Team | [2b63bed](https://github.com/DataDog/stratus-red-team/commit/2b63bed6d0d976b03e5124011ac9d53a9e6ecdf2), 2026-12-14 15:39:04Z | Cloud and Kubernetes emulation tests, including `k8s.credential-access.steal-serviceaccount-token`. [Pinned test source](https://github.com/DataDog/stratus-red-team/blob/2b63bed6d0d976b03e5124011ac9d53a9e6ecdf2/v2/internal/attacktechniques/k8s/credential-access/steal-serviceaccount-token/main.go) |

Pin tool releases/revisions and test identifiers during Phase 6, verify prerequisites, expected events, licence obligations and cleanup in an authorised disposable lab. No upstream execution was performed during documentation verification. The project-specific thin YAML format adds timing and expected observations across products. Obtain strategy/analytic and technique context from the pinned KB; refer to its IDs/release instead of copying detection descriptions. The compiled baseline already records applicable input lineage. A scenario adds test execution and expected observations independently of whether the relevant telemetry is onboarded.

## Scenario contract

| Field | Meaning |
| --- | --- |
| id, name, type | Stable scenario identifier, title and one of benign, adversarial, cross-layer |
| attack | Optional ATT&CK technique IDs describing the scenario’s intended behaviour |
| attack_analytics | Optional references to the relevant analytic IDs and pinned ATT&CK release |
| attack_flow | Optional pinned URL to an Attack Flow narrative |
| layers | Registered layer or cross-cutting IDs and relevant security context covered by the narrative. Each actual source retains its single producer-layer or cross-cutting classification. L01–L14 and X1–X3 are the active taxonomy identifiers. |
| bindings | Typed, synthetic variables reused across relevant steps (e.g., user, source IP, host, session ID, target account). |
| steps | Ordered entries with t (offset from scenario start), exactly one backend, optional repeat and every. |
| expect | Expected detection labels, absent detections, event identities/counts and required fields; correlation assertions when applicable. |
| provenance, sanitised, licence | Reviewed source and input references, sanitiser version/date, passing sanitisation attestation and approved licence. |

Use UTC start time selected for the run, offsets expressed as durations in seconds (0s, +30s) and repeated event offsets at t plus n × every. The + prefix is visual notation for a start-relative offset. Require nonnegative offsets, positive repeat/every values, monotonic declared start times and a deterministic tie order. Repeated and independent steps may overlap only when explicitly intended by the scenario. Preserve original order for events at the same offset. The runner records actual timestamps and redacted execution results; latency tolerance and evaluation windows are defined in the acceptance plan.

Resolve binding references consistently across steps, including product-specific field mappings. Do not interpolate untrusted strings into shell commands. Validate variable types and ensure transformed records remain syntactically and semantically correct. Correlations should specify expected actor/target/session relationships so a successful detection corresponds to the intended actions.

## Step backends

- **replay** resolves a manifest sample ID to a safe reviewed atomic path in data/own/, applies approved binding and timestamp transformations, and emits via the authorised validation target. Validate the transformed result before emission.
- **emulate** invokes a pinned existing tool test by ID (e.g., Atomic Red Team GUID or Stratus Red Team test slug). Optional version and input bindings describe the chosen release/revision and synthetic inputs. Separate runner configuration supplies credentials outside the repository. Require sandbox authorisation, explicit target scope, prerequisites, result collection and cleanup. A simulation that only replays equivalent events must be recorded as replay rather than claiming the executable test ran.
- **synthetic** generates one approved product/event shape based on the event registry and bindings. Use for unavailable or unsafe fixture sources. The sanitiser and parser checks still apply.

Example Stratus backend shape for a separate Kubernetes credential-access exercise, using the verified test ID.

```yaml
t: 0s
emulate:
  tool: stratus-red-team
  version: "2b63bed6d0d976b03e5124011ac9d53a9e6ecdf2"
  test: k8s.credential-access.steal-serviceaccount-token
```

The runner will select the supported tool release or pinned build after the Phase 6 execution review. This step is an illustrative reference and has not been run.

The following YAML blocks are design illustrations. Provenance, sanitisation and licence fields demonstrate the proposed contract and require real reviewed values and passing controls when scenarios are implemented.

## Windows example — failed logons to persistence

A Windows logon attempt burst precedes a network logon, special privileges and account creation. The following is the requested design sketch with the verified Atomic test GUID. L08 reflects the Windows OS log producer, while L01 reflects the identity context of the narrative. A separate identity provider source, if observed, would be independently classified under L01.

```yaml
id: SCN-WIN-002
type: adversarial
name: Brute force to privileged logon to persistence
attack: [T1110, T1078, T1136.001]
layers: [L08, L01]
bindings:
  user: svc-backup
  src_ip: 203.0.113.10
  host: SRV-APP-01
  new_user: demo-local-account
steps:
  - {t: 0s, replay: {sample: microsoft.windows.security.4625.xml}, repeat: 12, every: 2s}
  - {t: +30s, replay: {sample: microsoft.windows.security.4624.xml.network}}
  - {t: +31s, replay: {sample: microsoft.windows.security.4672.xml}}
  - t: +90s
    emulate:
      tool: atomic-red-team
      technique: T1136.001
      version: "a0e3f9bc69fed2fd711bd1f1aa87a40c33482fe6"
      test: "6657864e-0323-4206-9344-ac9cd7265a4f"
      inputs: {username: "${new_user}"}
expect:
  detections: ["Brute force followed by success", "New local account created"]
  events:
    - {product: microsoft.windows, event: "4625", count: 12}
    - {product: microsoft.windows, event: "4624", count: 1}
    - {product: microsoft.windows, event: "4672", count: 1}
    - {product: microsoft.windows, event: "4720", count: 1}
  fields: [timestamp, actor, host, outcome]
  correlations:
    - {events: ["4625", "4624"], fields: [actor, src_ip, host]}
    - {events: ["4624", "4672"], fields: [actor, logon_id, host]}
provenance:
  source: synthetic-design
  sanitiser_version: illustrative-version
  sanitised_on: "2026-12-21"
sanitised: true
licence: pending-review
```

```mermaid
sequenceDiagram
  participant Runner as Scenario runner
  participant Windows as Windows validation target
  participant SIEM as SIEM observations
  Note over Runner,SIEM: Offsets from scenario start
  loop 12 attempts every 2s, 0–22s
    Runner->>SIEM: Replay event 4625
  end
  Runner->>SIEM: +30s • event 4624 (network)
  Runner->>SIEM: +31s • event 4672 (privileges)
  Runner->>Windows: +90s • emulation step
  Windows->>SIEM: Expected event 4720
  Note over SIEM: Verify event counts, fields, correlation and detections
```

The illustrative sequence spans failed-logon events at 0–22 seconds; success at 30; privileges at 31; and account creation at 90. The network logon variant should select the network logon type. The new account is a separate target identity and the account-creation evidence must identify the intended actor/target and host. A mixed replay/emulate run must establish that the emulation executes in the corresponding authorised lab context before claiming correlation. Exact audit configuration and event-to-field mappings, thresholds and executable test outcomes require validation when implemented.

The host label is a fictional placeholder from the requested sketch; actual persisted samples/scenarios must pass the approved synthetic hostname and identifier policies. The sample IDs are design illustrations and will only become executable references when Phase 6 creates and validates them.

## Cross-layer example — cloud credential misuse to database access

The goal is to observe a suspicious cloud identity action, an associated exec request into Kubernetes and access to sensitive database resources. Use synthetic identity and session bindings across cloud and platform events, with application-level or database correlation when supported. The example demonstrates expected observables, not a technique for exploiting a real environment.

```yaml
id: SCN-CLOUD-001
type: cross-layer
name: Cloud credential misuse to Kubernetes exec to database access
attack: [T1078, T1609]
layers: [L09, L07, L06]
bindings:
  user: demo-cloud-actor
  src_ip: 198.51.100.24
  session_id: demo-session-01
  namespace: demo-app
  workload: demo-api
  db_actor: demo-db-actor
steps:
  - t: 0s
    synthetic: {product: aws.cloudtrail, event: unusual-role-use}
  - t: +30s
    synthetic: {product: kubernetes.audit, event: workload-exec}
  - t: +60s
    replay: {sample: mongodb.mongodb.audit.sensitive-read.json}
expect:
  detections: ["Suspicious cloud identity activity", "Unexpected workload exec", "Unusual sensitive data access"]
  events:
    - {product: aws.cloudtrail, event: unusual-role-use, count: 1}
    - {product: kubernetes.audit, event: workload-exec, count: 1}
    - {product: mongodb.mongodb, event: sensitive-read, count: 1}
  fields: [timestamp, actor, outcome]
  correlations:
    - {events: [unusual-role-use, workload-exec], fields: [actor, session_id]}
    - {events: [workload-exec, sensitive-read], fields: [workload]}
provenance:
  source: synthetic-design
  sanitiser_version: illustrative-version
  sanitised_on: "2026-12-21"
sanitised: true
licence: pending-review
```

```mermaid
sequenceDiagram
  participant Cloud as L09 • CloudTrail
  participant K8s as L07 • Kubernetes audit
  participant DB as L06 • MongoDB audit
  participant Test as Scenario assertions
  Cloud->>Test: 0s • unusual role use
  K8s->>Test: +30s • workload exec
  DB->>Test: +60s • sensitive read
  Note over Cloud,K8s: Correlate actor / session where supported
  Note over K8s,DB: Correlate workload linkage where supported
  Test->>Test: Check expected events, fields and detections
```

Names and IDs here are proposed logical events, not claims about the native product event vocabulary. In an actual deployment, map session/workload linkage through available identity, application and platform evidence. A database actor may differ from the cloud principal. Use validated normalized linkage or explicit correlation evidence and investigate gaps where a producer lacks the required field. Do not fabricate matching fields in validation. Select corresponding provider sources and a reviewed owned sample only after the baseline and events registry are approved.

## Supply-chain and third-party scenario candidates

The following are prospective, application-agnostic validation examples for the delivery and supply-chain domains. Their event names and source capabilities require product-catalog verification and Phase 6 approval.

| Behaviour to validate | Producing layers and expected evidence |
| --- | --- |
| A build workflow rejects an artifact whose signature or provenance fails validation | L11 artifact-integrity verification decision, L10 delivery-pipeline rejection, and X3 finding if a distinct security scanner reports one |
| Unexpected vendor support access to a SaaS-backed application | L12 supplier-specific access event, relevant L01 authentication or L04 application audit, with shared synthetic supplier/session identifiers where correlation is supported |

A supplier relationship links the application's relevant streams for D6 reporting. Scenario assertions correlate reviewed events using those bindings while coverage results remain attached to their individual catalog source IDs. Use synthetic or approved owned inputs for supplier-specific scenarios; verify actual field availability before asserting linkage.

## AI and agent/MCP scenario candidates

For applications with AI producers, the following illustrate future validation targets after the required catalog sources and fields have been verified and the scenario phase is approved.

| Behaviour to validate | Producing layers and expected evidence |
| --- | --- |
| Unexpected AI inference volume or quota abuse | L13 model invocation and usage/limit decisions with synthetic actor/request correlation and numeric token counts; relevant L01 credential audit where available |
| Agent attempts a tool action outside its permitted scope | L13 correlated model request, L14 agent/MCP tool authorization or approval denial, and relevant functional-layer evidence where applicable |
| Third-party AI integration or model trust-policy change | L14 MCP/tool configuration or trust decision, L11 model/artifact integrity event and L12 supplier-specific event only where those independent producers emit relevant observations |

Keep the sample sequence focused on metadata and synthetic policy outcomes. A denied tool call should have an expected denial and no associated successful downstream action within the defined evaluation window; validate the applicable evidence rather than assuming unseen activity was prevented. No raw prompt, actual access token, tool argument or response payload is required for the design illustration.

## Evaluation and lifecycle

Each scenario renderer validates schema, references, binding values, time constraints and expected observations before execution. Map detection labels to the target SIEM's validation binding. ATT&CK input lineage is obtained from the pinned KB through reviewed mappings and the compiled baseline. Scenario attack tags and optional analytic references describe the test’s intended behaviour and prerequisites. Reference an applicable Detection Strategy or Analytic in reviewed acceptance-test metadata when useful. Record actual observation and detection results separately. Report expected and observed event count, required fields, correlation equality, timestamp window, transport delay and detection results (pass, fail or unknown) with redacted evidence. A benign scenario may assert absence of a known unwanted alert within the defined window. Missing observations, unavailable tests and incomplete correlations remain visible.

Review scenario semantics when source mappings, compiled requirements, source samples, schemas, pipeline configuration, ATT&CK release or upstream test versions change. Re-run against the approved target and update the dated app evidence and gap report when acceptance checks support it. Reference [baseline method](02-baseline-method.md), [data model](03-data-model.md) and [sanitisation](05-sanitisation.md).
