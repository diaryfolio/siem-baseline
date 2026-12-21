# siem-baseline

An application-agnostic, SIEM-neutral assessment of required security telemetry and actual onboarding, powered by the complete MITRE ATT&CK® knowledge base.

![ATT&CK-first logging assessment](docs/diagrams/attack-first-pipeline.svg)

Use all three pinned collections (Enterprise, Mobile and ICS) to discover detection-oriented telemetry. A small local policy classifies and selects requirements, including genuine upstream gaps. Compare them with application-specific evidence to identify missing or incomplete collection.

## Run locally

Python 3.10+ and PyYAML are the only requirements. Create the ignored local virtual environment and fetch the official pinned files into the external verified cache.

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python tools/siem_baseline.py fetch
python tools/siem_baseline.py stats
```

The default cache is ~/.cache/siem-baseline/attack (or the equivalent XDG cache). Set SIEM_ATTACK_CACHE or pass --cache-dir before the subcommand to choose another external location. Only fetch requires network access.

```sh
python tools/siem_baseline.py query --collection enterprise-attack --id DET0210 --related
python tools/siem_baseline.py query --collection mobile-attack --type x-mitre-analytic --limit 3
python tools/siem_baseline.py query --collection ics-attack --type x-mitre-asset
python tools/siem_baseline.py issues
python tools/siem_baseline.py validate --as-of 2026-12-21
python tools/siem_baseline.py assess apps/mortgage-app.yaml --as-of 2026-12-21
python tools/siem_baseline.py assess apps/synthetic-windows-pilot.yaml --as-of 2026-12-21
python -m unittest discover -s tools -p 'test_*.py' -v
```

Query returns original STIX records, including historic objects. Use --active for current versions and --related with an ID for one-hop relationship traversal. The full JSON and Markdown assessment for each app are generated under reports/&lt;app&gt;/. The fixed as-of date reproduces the fictional examples. Choose the actual assessment date for current evidence.

## Minimal repository

| Path | Purpose |
| --- | --- |
| [attack.lock.yaml](attack.lock.yaml) | Pinned ATT&CK release and integrity metadata |
| [baseline.yaml](baseline.yaml) | Reporting taxonomy, shared policy, reusable source rules and local additions |
| [apps/](apps/) | Inventory, scope decisions and collection evidence |
| [tools/siem_baseline.py](tools/siem_baseline.py) | Acquisition, query, validation and assessment command |
| reports/ | Generated gap reports and full discovery JSON (ignored by Git) |

## Reporting taxonomy

![Seven domains, fourteen producing layers and three cross-cutting categories](docs/diagrams/layer-model.svg)

The initial examples are a fictional mortgage application and a synthetic Windows application. All evidence and local approvals are illustrative.

## Design

- [Taxonomy](docs/01-taxonomy.md)
- [Baseline and gap assessment](docs/02-baseline-method.md)
- [Minimal data contracts](docs/03-data-model.md)
- [ATT&CK source verification and acquisition](docs/10-attack-knowledge-base.md)
- [Roadmap, decisions and approval gates](docs/08-roadmap.md)
- [Security and data handling](SECURITY.md)

Phase 2 is implemented. Review the generated first reports before approving Phase 3 governance controls. See [AGENTS.md](AGENTS.md) and [NOTICE](NOTICE).
