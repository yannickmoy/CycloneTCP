# DHCPv6 RelayStop — source-bound repair and qualified proof investigation

Reviewed/accepted/certified: **false**. Self-reviewed worker evidence; no full API closure.

The actual no-RTOS Stop clears sockets but leaves `running` true. Actual DefaultSettings→Init→Start→Stop→Start reproduces `ERROR_ALREADY_RUNNING` (581) for 1, 3 and 8 clients. The guarded implementation candidate clears `running` after cleanup only when RTOS support is disabled. Original observation: 79,924 checks; repaired desired behavior: 145,495 checks. Original desired-state control aborts at the post-Stop flag assertion. These are functional lifecycle/frame observations, not memory-sanitizer rejections or live networking claims.

Patch `/home/moy/framac_parallel_repaired_20261228_082231/worker-dhcp/tmp/dhcpv6-relay-stop/implementation-candidate.patch` SHA `e048ba57a31145bd736ce073fc3d76dfbda2e4a22247fb68c4b4e3c76b8ce404`. Original source SHA `645316584f357b9508e0e3eba0f27fc5689432ba37dd6424d750af04d5957734`, repaired `63dde451f9dd49fd9524c6e46fb692c84ece42e809962c58dc6b1017b5e1fc52`. Main integration was separately reported to the coordinator for the authorized dedicated `fixes/dhcp-relay-stop-running/` record; this package does not certify main application. Immutable worker production sources and all 19 prior sealed packages remain unchanged.

## Proof scope

The broad candidate specifies direct target reads/writes and return effects but leaves general socket/callback/backend domains unresolved. Its invalid non-NULL socket witness is an admitted-domain hole, not a rejected-precondition success. The separate scoped candidate permits NULL, already-stopped (including readonly storage), and active contexts with only NULL socket pointers, count 0..8 and initialized/writable fields actually reached. Unused network/interface fields are unconstrained. It explicitly excludes legitimate active non-NULL socket cleanup, including the successful native Init/Start lifecycle cases; those native observations are outside the scoped candidate, not its proof.

`socketClose` uses its actual body and a separately checked conditional NULL-only frame/termination contract. No successful general helper provider, clock equality or initialization bridge is introduced. Actual volatile clock bodies and existing functional RNG declaration-only boundary are preserved; no primitive analysis or security claim. RTOS signaling/waiting, live task service, arbitrary callbacks and logging-enabled profiles remain outside this theorem. The guarded repair has identical RTOS-branch preprocessed tokens, which is not an RTOS ABI/native proof.

## Evidence

6 closed inner/SDK phases; each with 751 installed-share files and 32,376 SDK files. Automatic 15-second baseline is diagnostic and has no SDK fingerprint. Completed nonempty WP exports: 13; incomplete WP attempts: 1; 6/6 Eva completions; 82 actual argv; 19 literal seven-column CSVs/38578 rows. Exact IDs, warnings, frames, From rows and entrypoint status rows are in the portable validation summary. No missing/empty/failed JSON counts as success. Typed model warnings and open helper/caller cuts remain qualifications even for Valid rows.

| Schedule | Valid / exported |
|---|---|
| target-broad | 61/78 |
| target-scoped | 80/96 |
| helper-close | No completed nonempty export |
| original-desired-control | 76/92 |
| false-post | 80/99 |
| missing-requirements | 42/67 |
| proofNull-modular | 18/18 |
| proofStopped-modular | 20/21 |
| proofEmptyZero-modular | 26/26 |
| proofEmptyEight-modular | 43/43 |
| proofReadonlyStopped-modular | 18/18 |
| proofCloseNull-modular | 3/4 |
| proofEmptyZero-combined | 132/133 |
| proofEmptyEight-combined | 132/133 |

Native NULL/stopped/readonly cases and nine active NULL-socket counts retain partial initialization and unused-pointer paths. Public lifecycle fixtures use actual socketInit/event/allocation/UDP/multicast/no-RTOS helpers with zero enumerated interfaces; named abort-only backends provide no successful behavior. Native task creation returns its actual dummy ID and does not invoke the task. Network/context/interface/settings byte frames are checked separately. Declared-array overflow, invalid non-NULL socket and readonly-active controls retain exact first source fault/diagnostic qualification in the validator.

The two combined contexts each retain the target loop-assigns obligation; modular NULL-socket successes depend on the unresolved target contract. The stopped caller postcondition and Close(NULL) caller frame also remain open. No production Stop caller exists in the searched DHCP/DHCPv6 sources; synthetic modular/combined contexts do not establish application coverage. Original and repaired native builds have actual nm/libc checks. Original broader helper models/contracts and declaration merging remain explicit.

## Preserved preparation history and replay

Three caller parses failed because multiple ACSL statement annotations shared a comment. A fresh fixed copy only splits those comments; all target/helper contracts/executable tokens stay identical. Only affected parse/syntax checks rerun. No substantive refinement/retry or limit increase. Fixed substantive bounds: 120 seconds wall time, 1 second per prover, one analyzer/prover. The first 31 policy and 15 feature tests pass after captures close.

Read-only validator `/home/moy/framac_parallel_repaired_20261228_082231/worker-dhcp/tmp/dhcpv6-relay-stop/final-tools/validate_replay.py` accepts explicit `--baseline`, `--assets`, repeated `--phase`/`--sdk`, and fresh `--out`; it checks exact ordered argv/goal identities/full CSVs/native source controls and allows solver-result variance. Plans `/home/moy/framac_parallel_repaired_20261228_082231/worker-dhcp/tmp/dhcpv6-relay-stop/repair-execution-plan.json` and `/home/moy/framac_parallel_repaired_20261228_082231/worker-dhcp/tmp/dhcpv6-relay-stop/formal-fixed-plan.json` preserve original commands; drivers accept fresh `--run`/`--assets`/`--out`. Use a fresh selected diagnostic baseline for portability, not historical absolute commands.

Result `/home/moy/framac_parallel_repaired_20261228_082231/worker-dhcp/tmp/dhcpv6-relay-stop/preview-final/result.json`; validation `/home/moy/framac_parallel_repaired_20261228_082231/worker-dhcp/tmp/dhcpv6-relay-stop/final-validation/summary.json`; source/contract/annotation audit `/home/moy/framac_parallel_repaired_20261228_082231/worker-dhcp/tmp/dhcpv6-relay-stop/final-audit/source-audit.json`. All runtime/model/control failures remain raw; this handoff is an unreviewed qualified investigation, not a certificate.
