# TFTP OpenConnection and OpenFile — qualified investigation

The measured profile is x86_64/noRTOS with TCP, UDP and VLAN enabled; undefined TFTP_TRACE_LEVEL disables debug logging. Both targets have original-source assessment and fresh repaired-source final independent WP plus Eva-to-WP attempts. Neither is accepted as fully proved. One production error-propagation repair is independently tested and delivered privately for coordinator integration.

| Final independent target | Valid / exported | Complete export |
|---|---:|---|
| tftpClientOpenConnection | 29 / 51 | True |
| tftpClientOpenFile | — / — | False |

Final named false-post control: 5 Valid split pieces out of 15. Neither whole false post proved. Individual Valid split-path pieces may be infeasible or contract-pruned; their aggregate alone is not an unsoundness finding.

The original OpenFile discards request-send errors. Actual overlong names return INVALID_PARAMETER from the helper but OpenFile proceeds and returns WOULD_BLOCK with changed state. The repaired body propagates the error, closes the allocated socket and restores CLOSED. The original fails the fixed-result regression. This is separate from all contract-relative proof counts.

| Native phase / view | Checks |
|---|---:|
| initial-native / original | 1686 |
| initial-native / candidate | 1686 |
| final-native / original | 1678 |
| final-native / candidate | 1678 |

Original/candidate refers to annotations within a phase: both initial views retain the original executable body; both final views contain the explicitly repaired body. Ten candidate-only controls per native phase comprise three excluded storage controls, five admitted unsafe-domain witnesses and two deliberately false oracles. Exact first fault frames/source hashes, complete command order, full seven-column CSV continuations and From rows are retained by the read-only validator.

Totals across the six validated native/analysis phases: `{"phases": 6, "initial_support_only": true, "argv": 98, "complete_wp": 28, "incomplete_wp": 16, "completed_eva": 18, "failed_eva": 0, "csv_files": 46, "csv_rows": 173286}`. All eleven setup/import/native/analysis stages contain 270 inner commands; runtime discovery and recorded postprocessing are separate.

Scope, provenance and remaining gaps:

- Measured x86_64/noRTOS profile with TCP, UDP and VLAN enabled; TFTP_TRACE_LEVEL is undefined and debug logging is absent. Alternate logging callbacks, RTOS and ABI profiles remain outside this result.
- Initial assessment uses the captured original bodies. Final native, independent WP and Eva-to-WP use an explicitly repaired OpenFile body; no original result is promoted to the repaired snapshot. OpenConnection, all six interfaces and actual helper bodies are unchanged.
- OpenFile ignores four SendRrq/SendWrq return values in the original. Four finite overlong-name cases observe helper INVALID_PARAMETER but actual OpenFile WOULD_BLOCK and advanced RRQ/WRQ state. The private repair propagates any nonzero send error after actual CloseConnection and CLOSED; cleanup of all nonzero errors, including transient ones, is an integration design choice. Successful transport and arbitrary callbacks remain outside native closure.
- Broad active candidate domains remain unsafe: readonly active state, invalid socket/network/name pointers are admitted by the target requirements and fail actual-body native controls. These are candidate-domain holes, not rejected-precondition successes. Formal admittedOpenSocket initializes less than its native counterpart: its closed_network requirement remains open; five of six Valid entry requirements do not certify its full entry.
- NULL arguments and ready read/write states retain guarded unused and readonly fields. Available/full socket fixtures are finite actual-body contexts. A full table can reclaim TCP TIME_WAIT state; the all-DGRAM fixture does not establish a general full-table failure theorem.
- Actual helper schedules are initial-only support diagnostics. Allocator, socket close/receive, connection, event and functional random-wrapper contracts retain unresolved requirements, frames or model gaps. No prior helper certificate, allocation-success or initialization bridge is supplied. No random primitive/security property is analyzed.
- The first reached Eva boundary is the absent explicit netGenerateRandBit assigns/body in the functional wrapper chain; generated clauses and From Unknown stay separate from actual native implementation observations. Installed logic memset, Typed unions and skipped checks remain explicit. Dead rows do not count as caller coverage.
- Modular NULL/ready caller frame exports can be literal false because the active behavior has no bounded assigns. This is an abstraction gap, not just solver time. Final false_post-only selection is a negative diagnostic; unselected RTE/helper cuts are not proved by it.
- Actual no-RTOS volatile clock is retained with a weak interface, without sample equality or value guarantee. Native empty UDP/no-RTOS error paths use real helpers. Excluded TCP/raw/nonempty receive/multicast/send backends abort and supply no successful result.
- Initial SDK/runtime composition omitted librt.so.1 used by native binaries and did not enumerate the whole Python standard-library tree (the interpreter itself was pinned). A later current hash check is not contemporaneous provenance. Fresh final phases use the expanded full Frama/Opam/GCC/Python/ELF runtime wrapper plus the native SDK capture; old captures are not recertified.
- Automatic diagnostic baseline has no SDK fingerprint. Initial canonical lookup covered targets and key helpers; supplemental event/receive/init/endian and clock lookup was recorded later, explicitly not retroactive. All actual imported six C/H interfaces and other retained source/model contracts remain source-bound.
- Private sidecars, six candidate revisions and affected consumer lists are reusable source artifacts. Main canonical integration and invalidation remain coordinator-owned and pending. Lane-private publication is not project-wide acceptance.
- Finite native checks and solver goal counts are not universal API certificates. Both selected functions remain reviewed=false, accepted=false, certified=false; full-function proof sets are empty.

The annotation-only patch applies to the repaired baseline; the separate production patch applies to the captured dirty original. First policy/feature checks: 31 + 15. Rehashed 51 prior seals / 113894 files unchanged.

Reusable source is in `proof/frama-c/specs/{contracts,runners}/packages/tftp-client-open`; generated evidence remains outside specs. From CycloneTCP run `run_baseline.py --assets PACKAGE/baseline-profile --out FRESH_BASELINE`, then `replay_v4.py --run FRESH_BASELINE --out FRESH_ROOT`. The explicit-path validator does not rerun proofs or tests. Historical incomplete schedules and runtime qualifications stay immutable.

SendRrqPacket and SendWrqPacket are reserved next, subject to fresh queue/history dedup. Shared main source and central proof status were not changed by this package.
