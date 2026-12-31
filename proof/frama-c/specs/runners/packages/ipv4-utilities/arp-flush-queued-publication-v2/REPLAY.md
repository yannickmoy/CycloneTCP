# ARP queued cleanup replay

Reusable files are in the adjacent `arp-flush-queued-*` runner packages and
`specs/contracts/packages/ipv4-utilities/arp-flush-queued-v{1,2}`. Raw evidence is
external. Maps bind exact source revisions and commands; they are not proofs.

The drivers accept explicit `--evidence`, `--root`, `--baseline`, `--consumption`
and `--out` paths as applicable. A replay evidence root has the private source
tree at `snapshot01/project/CycloneTCP`, with its sibling Common library. Obtain
a fresh diagnostic baseline with `arp-flush-queued-baseline-v1/baseline.py`.
Do not replay historical absolute argv against a different checkout or reuse
saved analyzer states. Generated maps are deliberately specific to the chosen
fresh evidence root and its source hashes.

The historical final chain uses preparation-v3, consumption-v2 and formal-v3.
The preparation wrapper records reuse of three immutable initial native
profile checks. A fresh replay may instead run `arp-flush-queued-portable-v1/prepare.py`
(which has no `--prior`) to perform its profile checks freshly, then use the explicit
`consume.py`, `prepare_formal.py` and `replay_formal.py` interfaces. It must bind
all generated views, profile and dependency inputs before substantive analysis.
Only the two `indirect:entry` behavior From clauses distinguish revision2 from
revision1. Public helper contracts and executable source stay unchanged.

Formal scopes: eight independent actual helpers, 29 finite original-body
Eva/From contexts (including four original-contract diagnostics), three finite
combined Eva/WP contexts, five target/caller/false-post schedules, two selected
behavior schedules, one original-contract target schedule and one zero-goal
parse. The 49 stages overlap; they are not a disjoint goal partition. Preserve
90-second wall, one-second prover and one prover job. Missing or empty reports,
nonzero exits and pruning remain nonpositive, even if a partial export exists.

Native-v3 with native-source-v2 preserves the 104-command actual-body schedule.
It uses the original revision1 candidate view; final source/header byte identity
is separately checked. Four original/candidate plain/sanitized programs and
20 controls are finite observations. No allocator, free or network success
provider is substituted. Object symbols and disassembly qualify inlining;
they do not imply every helper is a separate runtime call.

`arp-flush-queued-audit-v5/validate.py` reads explicit `--formal`, `--map`,
`--freeze` and fresh `--out` paths, allows genuine solver-result variance, and
retains full goal identities, literal seven-field TSV, duplicate multiplicity,
source locations, control reachability and diagnostic exports. Its companion
`preflight.py` uses synthetic reader controls plus two actual false-context
tables; synthetic files are never analyzer evidence. `native_audit.py` binds
the actual native map, output and fixture. Reporting never combines initial
and final proof totals. Seal only after closed captures, reader checks and
captured policy/feature tests; all review/acceptance/certification flags remain
false pending coordinator review.
