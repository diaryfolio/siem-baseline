# Third-party sources and licences

The root LICENSE is the project licence. The applicable MITRE licence and required notices accompany the pinned external ATT&CK cache. Track the exact licence digest and source in attack.lock.yaml. The [knowledge base verification](../docs/10-attack-knowledge-base.md#licensing-and-attribution) records the licence reviewed on 2026-12-21.

## Optional validation references

These primary sources were checked on 2026-12-21 for the earlier design. Reuse them when an approved validation need arises. No fixtures were selected, copied or executed.

| Source | Checked reference and rights |
| --- | --- |
| Splunk attack_data | [Apache-2.0 root licence](https://github.com/splunk/attack_data/blob/5950536c6392deaf5332da997ce41c48f4ac4e05/LICENSE), [dataset template](https://github.com/splunk/attack_data/blob/5950536c6392deaf5332da997ce41c48f4ac4e05/datasets/TEMPLATE.yml), [LFS attributes](https://github.com/splunk/attack_data/blob/5950536c6392deaf5332da997ce41c48f4ac4e05/.gitattributes). Latest observed commit 2026-12-18. Copying/redistribution under Apache-2.0 requires preserving the terms and applicable notices. Exact data-file scope UNVERIFIED. |
| Elastic integrations | [Root licence](https://github.com/elastic/integrations/blob/9343d4e39e95f09ae93438756253cfae9020eb20/LICENSE.txt) and [Elastic License 2.0](https://github.com/elastic/integrations/blob/9343d4e39e95f09ae93438756253cfae9020eb20/licenses/Elastic-2.0.txt). Latest observed commit 2026-12-21. Multiple licensing arrangements apply, with restrictions on ELv2 covered files. Individual fixture rights UNVERIFIED. |
| MITRE CTID Attack Flow | [Reviewed revision](https://github.com/center-for-threat-informed-defense/attack-flow/commit/5f904bb759786d57268e0517a360add8a8c50243), 2026-11-16. Existing behaviour sequence representation. |
| Atomic Red Team | [Reviewed revision](https://github.com/redcanaryco/atomic-red-team/commit/a0e3f9bc69fed2fd711bd1f1aa87a40c33482fe6), 2026-11-06. Existing ATT&CK-mapped tests; T1136.001 example [YAML](https://github.com/redcanaryco/atomic-red-team/blob/a0e3f9bc69fed2fd711bd1f1aa87a40c33482fe6/atomics/T1136.001/T1136.001.yaml). |
| Stratus Red Team | [Reviewed revision](https://github.com/DataDog/stratus-red-team/commit/2b63bed6d0d976b03e5124011ac9d53a9e6ecdf2), 2026-12-14. Cloud/Kubernetes execution tests, including [credential access](https://github.com/DataDog/stratus-red-team/blob/2b63bed6d0d976b03e5124011ac9d53a9e6ecdf2/v2/internal/attacktechniques/k8s.credential-access.steal-serviceaccount-token/main.go). |

Splunk's inspected dataset template references log paths and sourcetypes; verify actual LFS bytes if importing. Elastic package streams contain fixtures and expected results where available. Exact candidate relevance, safety, file-level licence, derivatives and GPL compatibility remain UNVERIFIED. Prefer reference-only reuse until the relevant legal/OSS and safety review is complete. OTRF Mordor/Security-Datasets remains excluded by prior user direction.
