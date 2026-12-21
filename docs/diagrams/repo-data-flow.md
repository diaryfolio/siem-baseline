# Repository and data flow

```mermaid
flowchart TD
  subgraph EX["Outside repository"]
    Up["Public providers, pinned revisions"]
    Raw["Raw production captures / unsanitised working files"]
    Map["Protected pseudonymisation mapping table"]
    Prep["Authorised local sanitiser and review"]
    Raw --> Prep
    Map <--> Prep
  end
  subgraph REPO["siem-baseline"]
    Model["model/ taxonomy and schemas"]
    Catalog["catalog/ requirements and events"]
    Apps["apps/ inventory, supplier relationships and evidence"]
    SIEM["siem/ platform bindings"]
    Reports["reports/ gap reports and D6 supplier view"]
    Sync["tools/sync/ + approved import checks"]
    Vendor["data/vendor/ verbatim snapshots"]
    Lock["data/vendor.lock.yaml"]
    Mapping["mappings/ external to catalog IDs"]
    Own["data/own/ atomic samples"]
    Scenarios["scenarios/ sequences and expectations"]
    Policy["policy/ deterministic controls"]
    CI["Required PR checks and human review"]
    Model --> Catalog
    Catalog --> Reports
    Apps --> Reports
    SIEM --> Apps
    Sync --> Vendor
    Sync --> Lock
    Vendor --> Mapping
    Catalog --> Mapping
    Catalog --> Own
    Scenarios -->|"Own sample IDs"| Own
    Policy --> CI
    Vendor --> CI
    Lock --> CI
    Own --> CI
    Scenarios --> CI
    Model --> CI
    Catalog --> CI
  end
  Up --> Sync
  Vendor -->|"Reviewed derivative preparation"| Prep
  Prep -->|"Sanitised, reviewed outputs only"| Own
  Scenarios -. "Later validation evidence" .-> Apps
```

Candidate upstream bytes that fail safety, provenance, or licence review remain outside the repository. The vendor zone holds exact approved snapshots and the lockfile records their integrity. Sequences resolve owned sample IDs only. The gap report works independently of later fixture tooling. Its D6 supplier view links to existing source coverage derived from the application inventory. See [datasets](../04-datasets-and-vendoring.md) and [sanitisation](../05-sanitisation.md).
