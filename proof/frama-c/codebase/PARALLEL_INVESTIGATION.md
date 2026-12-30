# Parallel investigation coordination

Installed-input provenance qualification: [full note](PARALLEL_MODEL_COVERAGE.md). Earlier extension-filtered manifests omitted some Why3 driver/configuration files; complete historical installed-share coverage is unestablished. Original results and limits remain recorded.

The user authorized one coordinator and three LLM investigators on 2026-12-27. The [side-chat pilot](/home/moy/framac_parallel_20261227_053738/HANDOFF.md) established source isolation; its four timeouts were not certificates. The main-chat investigator workspace is [/home/moy/framac_parallel_llm_20261227_054649](/home/moy/framac_parallel_llm_20261227_054649/partition.json).

Coordinator-reproduced batches are indexed in the [investigation queue](eva-first-investigation-queue.json). The [current work log](CURRENT_PROOF_WORK.md) tracks completed batches, active targets and pending handoffs. Every new candidate remains reviewed=false, with its exact scope, open obligations and model qualifications preserved. A closed scoped schedule does not certify the general API. Main production C/H and installed models remain unchanged.

| Investigator | Partition | Ownership and pending work |
| --- | --- | --- |
| DHCP/DHCPv6 | Client/server lifecycle, options and actual protocol helpers | [Current lease](parallel-investigation-leases.json) |
| NTP/DNS/mDNS | Client state, logging, address checks and actual helpers | [Current lease](parallel-investigation-leases.json) |
| IGMP | Host, router and snooping operations with actual helpers | [Current lease](parallel-investigation-leases.json) |

Each worker owns a complete snapshot of CycloneTCP, Common, CycloneCRYPTO and CycloneSSL, including private changed headers, proof runners, Git indices and outputs. Only immutable Git object storage and installed executables are shared. Source snapshots matched the captured dirty working tree. Each worker and the coordinator use at most one active Frama-C process and one prover job.

The coordinator alone imports reviewable proof assets and changes the central queue/reports. Candidate contracts are replayed in the separate coordinator-validation snapshot and remain proof candidates rather than general public interfaces. Replays check source/profile identity, exact nonempty schedules, helper/caller scope, negative controls, native behavior and frozen inputs. Installed model/header coverage was strengthened with explicit outer manifests; earlier narrower captures remain labeled historical evidence. The installed Bytes model remains untrusted; see COPY_MODEL_REVIEW.md and BYTES_CODEC_REVIEW.md.

Compare captured project C/H manifests across worker and coordinator snapshots, including headers reached through preprocessing. Matching explicit translation units and executable tokens does not establish identical annotation inputs. Preserve historical header differences, source hashes and raw diffs; audit their effect on selected properties and distinguish absent Dead rows from lost live obligations. The [Release qualification](PARALLEL_DHCP_RELEASE.md) records such a difference without borrowing worker successes. Exact scope and fresh outcomes remain authoritative.

The [latest source check](/home/moy/framac_parallel_llm_20261227_054649/integration-source-check-62.json), referencing the [full baseline manifest](/home/moy/framac_parallel_llm_20261227_054649/integration-source-check-7.json), confirms all 3,324 original project/dependency C/H files still match the captured integration baseline. Every recorded import passed 31 proof-policy and 15 feature tests. These checks do not certify unresolved obligations or excluded configurations.

[Leases, pending handoffs and acceptance scope](parallel-investigation-leases.json) identify current ownership. Acceptance means qualified investigation evidence only; it never implies reviewed=true or installation of a production contract. Raw failed runs, input manifests, private candidate views and worker handoffs are retained. The standing user instruction is to continue while unproved functions remain to investigate.
