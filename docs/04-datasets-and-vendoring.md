# Supplementary datasets and vendoring

The full [MITRE ATT&CK® knowledge base](10-attack-knowledge-base.md) supplies detection-oriented telemetry and does not require a separate library of all example payloads. The compiled, reviewed product requirements drive supplementary fixture selection across the [taxonomy](01-taxonomy.md). Prioritise approved Tier 1 or 2 product requirements lacking validation samples. For software supply-chain, SaaS and AI events, map upstream fixtures to their actual producing streams, including L11–L14 where applicable; use synthetic equivalents for sensitive or unavailable supplier, model and agent telemetry. Verify candidate AI/MCP fixture availability and rights before selection, and exclude unsafe prompt, tool-payload or credential content. The initial fixture selection supports products in the first worked example; additional applications can reuse those fixtures and drive approved additions to the shared catalog. Use small upstream inputs and derive atomic, parser-representative events from them. Consider synthetic equivalents where licence, safety, size or relevance rules prevent copying.

## Data zones

The vendor zone describes upstream fixture ownership and provenance. A dataset provider is distinct from the canonical ATT&CK knowledge provider and from an application supplier relationship, which is recorded in apps/ and shown in the D6 coverage view. The ATT&CK release is locked under knowledge/ and its whole bundles stay in the verified external cache.

| Zone | Contents and ownership |
| --- | --- |
| `data/vendor/<provider>/` | Curated, byte-for-byte copies of explicitly approved upstream files at pinned revisions. Sync tool is the sole writer. |
| data/vendor.lock.yaml | Generated record of each pinned source path, local path, commit SHA, SHA-256, licence, pull date and reviewer/date. |
| `data/own/<vendor>/<product>/<log-type>/<format>/` | Reviewable project-owned synthetic or sanitised derivatives, with manifest and atomic/ payloads. |
| mappings/fixtures/ | External dataset or integration IDs to reviewed local source and event keys. |
| scenarios/ | Behaviours expressed with own-zone sample IDs and executable test references. |
| Outside repository | Raw captures, unapproved upstream candidates, unsanitised working files, mapping tables and keys. |

Vendor immutable whole files in an approved subset. If an upstream file contains multiple events, select a complete small input file as the verbatim snapshot when safe and justified. Extracted or altered records become derived samples in data/own/ with recorded source revision, hash, selection and sanitiser provenance. Oversized files or files with unsafe content are excluded from the vendor zone. A vetted reference and approved off-repository processing may support permitted derivatives. Review licences for both copied files and derivatives.

## Sample provenance flow

```mermaid
flowchart LR
  Upstream["Upstream artifact at pinned revision"] --> Screen["Licence and safety review"]
  Screen -->|approved exact bytes| Vendor["data/vendor"]
  Screen -->|approved reference only| Ref["Pinned reference"]
  Vendor --> Transform["Local atomic extraction and sanitisation"]
  Ref --> Transform
  Transform --> Own["data/own atomic sample"]
  Vendor --> Lock["Vendor lock and digest"]
  Own --> Manifest["Owned manifest and derivation provenance"]
  Own --> Scenario["Scenario uses own sample ID"]
```

The path from a reviewed upstream artifact to an owned sample preserves the original revision and hash in provenance. A reference-only provider permits derived content only under the reviewed licence and safety conditions.

## Licensing

Primary-source licence files and repository metadata were read on **2026-12-21**. The links below pin the observed upstream commit. The summaries describe the published terms for review and do not provide legal advice or approval of candidate fixture files. In particular, a repository's source-code licence does not by itself establish the licence for every log record or third-party contribution.

| Provider | Licence text checked | Copying and redistribution |
| --- | --- | --- |
| Splunk attack_data | Apache License 2.0 (Apache-2.0), [root LICENSE](https://github.com/splunk/attack_data/blob/5950536c6392deaf5332da997ce41c48f4ac4e05/LICENSE). | The published terms permit reproduction, redistribution and derivative works subject to their conditions, including accompanying licence text, retaining required notices/attributions and marking modified files. The root licence is established. Candidate data-file scope and any third-party claims are UNVERIFIED until the selection and legal/OSS review. |
| Elastic integrations | Repository [LICENSE.txt](https://github.com/elastic/integrations/blob/9343d4e39e95f09ae93438756253cfae9020eb20/LICENSE.txt) declares multiple licensing arrangements and a default Elastic License 2.0 (Elastic-2.0) for source files unless a file header or subtree licence overrides it. Read the [included Elastic-2.0 text](https://github.com/elastic/integrations/blob/9343d4e39e95f09ae93438756253cfae9020eb20/licenses/Elastic-2.0.txt). | Elastic-2.0 permits copying, distribution and modifications of covered material under its restrictions, including preserving notices and licence-key controls, including the terms with copies, identifying changes, and restricting hosted or managed services that expose substantial functionality. Scope and redistribution permission for individual fixtures are UNVERIFIED. |

No dataset is approved for importing at Phase 1. Splunk's Apache-2.0 terms make it a candidate for copying if the chosen file scope and attribution are confirmed. Elastic fixture vendoring is not clearly permitted solely from the source-code default; confirm the rights of each selected raw/expected fixture and any subtree exceptions before retaining it. Use pinned reference-only metadata if permission cannot be established for either provider. Private internal use with attribution is another possible route only if legal/OSS confirms the terms explicitly allow the intended copying and derivative use.

The project currently has a root GNU GPL version 3 licence file. Legal/OSS must also review how each upstream licence and any derived data relate to that project licence and planned distribution. Preserve upstream licence and copyright notices in NOTICE and LICENSES/ with exact texts, and record applicable licence per path in the lockfile and sample manifest. Phase 5 is gated on that review; no import or licence replacement occurs during Phase 1.

## Provider facts

The following default-branch HEADs were retrieved from the GitHub commit API on 2026-12-21.

| Provider | Latest observed commit (committer timestamp, UTC) | Reference |
| --- | --- | --- |
| Splunk attack_data | 2026-12-18 11:19:43Z (three calendar days before check) | [5950536c6392deaf5332da997ce41c48f4ac4e05](https://github.com/splunk/attack_data/commit/5950536c6392deaf5332da997ce41c48f4ac4e05) |
| Elastic integrations | 2026-12-21 08:34:16Z (same calendar day) | [9343d4e39e95f09ae93438756253cfae9020eb20](https://github.com/elastic/integrations/commit/9343d4e39e95f09ae93438756253cfae9020eb20) |

### Splunk attack_data

Verified on 2026-12-21 from the pinned [root and dataset tree](https://github.com/splunk/attack_data/tree/5950536c6392deaf5332da997ce41c48f4ac4e05/datasets), [template](https://github.com/splunk/attack_data/blob/5950536c6392deaf5332da997ce41c48f4ac4e05/datasets/TEMPLATE.yml), [T1003.001 manifest](https://github.com/splunk/attack_data/blob/5950536c6392deaf5332da997ce41c48f4ac4e05/datasets/attack_techniques/T1003.001/atomic_red_team/atomic_red_team.yml) and [Git attributes](https://github.com/splunk/attack_data/blob/5950536c6392deaf5332da997ce41c48f4ac4e05/.gitattributes).

- The tree contains datasets/ and environments/. Under datasets/ there are attack_techniques/, apt_simulations/, suspicious_behaviour/ and other groupings. The inspected manifest resides under `datasets/attack_techniques/<technique>/<directory>/` and describes several log files.
- Current template and inspected manifest have top-level fields author, id, date, description, environment, directory, mitre_technique and datasets. Each datasets record provides name, path, sourcetype and source. The project uses Git LFS for several log file extensions under datasets/; retrieve the actual file at the pinned revision and verify the LFS object rather than importing its pointer.
- The current keys differ from the brief's requested sample schema. The adapter preserves the source schema and converts fields into the project format with explicit provenance. The inspected manifest has no references list; preserve one when present and add the pinned manifest URL to our references.

| Project sample fields | Upstream mapping |
| --- | --- |
| id | Generate stable owned sample ID; retain upstream manifest id separately in provenance. |
| name | Selected datasets[].name, or reviewed meaningful atomic name. |
| date, description, environment | Retain upstream metadata in provenance and use the local review/date and sample description for our owned item. |
| technique | mitre_technique list |
| dataset | Own-zone file paths for the reviewed derived sample, retaining original datasets[].path in provenance |
| references | Upstream references when available, plus pinned manifest and relevant documentation |
| sourcetypes | datasets[].sourcetype when supplied; preserve upstream source label separately |

The sample schema reuses the requested legacy names and allows an adapter to translate supported upstream variants. Source metadata and log paths do not substitute for neutral source/event classification. Preserve upstream technique tags as provenance or sample context. The canonical ATT&CK analytic relationships are resolved from the pinned KB through mappings/attack/; a sample tag alone does not establish an input mapping or validated detection.

### Elastic integrations

Verified on 2026-12-21 at the pinned revision. Packages are grouped in `packages/<integration>/` with package-level manifest.yml. For the inspected AWS and MongoDB integrations, data streams reside under `data_stream/<stream>/` and have their own manifest.yml. These files describe the package and a stream's input type/configuration.

- [AWS package manifest](https://github.com/elastic/integrations/blob/9343d4e39e95f09ae93438756253cfae9020eb20/packages/aws/manifest.yml) and [CloudTrail stream manifest](https://github.com/elastic/integrations/blob/9343d4e39e95f09ae93438756253cfae9020eb20/packages/aws/data_stream/cloudtrail/manifest.yml) identify the AWS package and log stream. Its [pipeline test fixtures](https://github.com/elastic/integrations/tree/9343d4e39e95f09ae93438756253cfae9020eb20/packages/aws/data_stream/cloudtrail/_dev/test/pipeline) include raw test inputs such as test-add-permission-json.log and matching -expected.json outputs, plus test configuration YAML.
- [MongoDB log manifest](https://github.com/elastic/integrations/blob/9343d4e39e95f09ae93438756253cfae9020eb20/packages/mongodb/data_stream/log/manifest.yml) specifies a logfile stream. Its [fixture directory](https://github.com/elastic/integrations/tree/9343d4e39e95f09ae93438756253cfae9020eb20/packages/mongodb/data_stream/log/_dev/test/pipeline) contains test-mongodb-debian.log, test-mongodb-ubuntu-4-4-4.log and corresponding expected JSON outputs.
- The [CloudTrail](https://github.com/elastic/integrations/tree/9343d4e39e95f09ae93438756253cfae9020eb20/packages/aws/data_stream/cloudtrail) and [MongoDB](https://github.com/elastic/integrations/tree/9343d4e39e95f09ae93438756253cfae9020eb20/packages/mongodb/data_stream/log) stream directories each include sample_event.json. Recognise sample events as candidate examples and pipeline expected JSON as parser reference outputs; establish which artifacts represent raw producer inputs before selecting them as replay fixtures.

Map package, stream, fixture path and test kind to reviewed neutral source/event IDs selected by the compiled baseline. Do not assume every integration contains the same layout or a relevant audit sample. Availability, exact fixture content safety and licence of the initial worked-example product subset remain UNVERIFIED until the selection review in Phase 5.

### Excluded provider

OTRF Mordor / Security-Datasets is out of scope per the user's finding of outdated material, recorded on 2026-12-21. The user's investigation date and independent current recency are UNVERIFIED. Keep the decision and provider abstraction separate, as described in [ADR 0006](adr/0006-provider-scope.md).

## Fixture adapter interface

The Phase 5 fixture sync tool (separate from the Phase 2 ATT&CK KB acquisition/index process) will provide a shared contract. Each fixture provider adapter must:

1. Resolve a default-branch or chosen revision to a full immutable commit SHA and expose its commit date.
2. Discover candidate manifest/test paths and interpret provider metadata, with stable upstream keys.
3. Resolve per-file applicable licence evidence from the repository, file and subtree.
4. Retrieve exact approved file bytes at that revision, including LFS payloads as applicable.
5. Produce a normalised candidate record (provider, source path, IDs, revision, candidate format, provenance/licence reference), without altering content.
6. Report adds, updates, removals, errors and unchanged bytes for review.

Shared selection, security, hash verification, mapping and lockfile logic belongs outside individual adapters. Unknown manifest versions and unresolved licence evidence block import; a removed provider leaves existing reviewed provenance available until explicitly retired. Scenario rendering uses own-zone IDs and is independent of provider implementation.

## Sync and freshness

```mermaid
flowchart TD
  Schedule["Scheduled or approved manual run"] --> Discover["Discover pinned provider changes"]
  Discover --> Select["Filter for approved Tier 1/2 product sources"]
  Select --> Test["External review: licence, actual file bytes, sensitive-data scan"]
  Test -->|rejected| Skip["Exclude and report redacted reason"]
  Test -->|eligible| Snapshot["Stage exact files and lockfile diff"]
  Snapshot --> PR["Open diff PR with mappings and attribution changes"]
  PR --> CI["Integrity/provenance and other required checks"]
  CI --> Review["Human review; approve changes"]
  Review --> Merge["Merge through protected branch"]
```

The sync job compares current pinned records with upstream candidate revisions on a schedule. It may propose a diff PR but never auto-merge. Reviewers inspect selected paths, original metadata and hashes, applicable licensing, relevance, data safety, deletions and impact on owned derivatives. Do not overwrite a known-good locked snapshot when retrieval or checks fail. The tool writes the approved snapshot and lock metadata together; subsequent CI recomputes every lock digest and rejects unexpected content, stale path references and mismatched bytes. Only the empty Phase 1 directory placeholders are exempt from upstream file accounting, and the sync tool removes them when their directories receive approved imports. Own samples are not regenerated silently; changes to their generator, source or provenance require a separate reviewed update.

Propose a monthly provider freshness review and a 90-day evidence review target pending approval. policy/freshness.yaml will record cadence and thresholds by applicable type and provider. A scheduled fixture freshness check reports stale review dates, new upstream commits, removed sources and unresolved provider availability. New ATT&CK releases follow the separate pinned-KB comparison and review in [knowledge base](10-attack-knowledge-base.md#release-updates). Freshness warnings are non-blocking, whereas integrity, licence/provenance and sanitisation failures are blocking. The initial subset comes only after the licence review and required guardrails have passed.
