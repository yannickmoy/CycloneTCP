# DHCPv6 DNS Servers option: qualified investigation

The selected function remains **unaccepted/unproved**. The candidate preserves rejected-length error paths, empty-list level 7 and nonempty lists, while retaining actual logging, byte copies and IPv6 formatting. No production implementation was changed.

## Scope and dependencies

The original repaired body copies each 16-byte address from the variable-length byte payload into a local IPv6 object. The cached count survives logging changes to the header; the payload lifetime and contents can still change across real callbacks. The formatter and installed copy/stdio contracts remain explicit dependencies. Current C/H contracts were resolved before generation, with matching private views and fresh callee-first checks.

## Evidence

| Attempt | Valid/exported | Exit |
| --- | --- | --- |
| formal/assess-wp / helper-noRTOS | 2/2 | 0 |
| formal/assess-wp / helper-endian | 2/2 | 0 |
| formal/assess-wp / helper-formatter | No complete nonempty export | -9 |
| formal/assess-wp / false-formatter | 0/4 | 0 |
| formal/assess-wp / target-original | 8/27 | 0 |
| formal/assess-wp / target-entry | No complete nonempty export | -9 |
| formal/assess-wp / false-target | 0/2 | 0 |
| formal/assess-wp / missing | No complete nonempty export | 1 |
| formal/assess-wp / false-post | No complete nonempty export | 1 |
| formal/assess-wp / proofNoRtos-modular | 2/2 | 0 |
| formal/assess-wp / proofEndian-modular | 3/3 | 0 |
| formal/assess-wp / proofFormatter-modular | 5/6 | 0 |
| formal/assess-wp / proofRejected-modular | No complete nonempty export | 1 |
| formal/assess-wp / proofZero-modular | No complete nonempty export | 1 |
| formal/assess-wp / proofBytes-modular | 9/14 | 0 |
| formal/assess-wp / proofTwo-modular | 12/20 | 0 |
| formal/assess-wp / proofOptions-modular | 6/11 | 0 |
| formal/assess-wp / proofNoRtos-combined | 37/48 | 0 |
| formal/assess-wp / proofEndian-combined | 39/50 | 0 |
| formal/assess-wp / proofFormatter-combined | 37/46 | 0 |
| formal/assess-wp / proofRejected-combined | No complete nonempty export | 1 |
| formal/assess-wp / proofZero-combined | No complete nonempty export | 1 |
| formal/assess-wp / proofBytes-combined | 32/40 | 0 |
| formal/assess-wp / proofTwo-combined | No complete nonempty export | -9 |
| formal/assess-wp / proofOptions-combined | 32/40 | 0 |
| refined/refine-wp / target-entry | No complete nonempty export | -9 |
| refined/refine-wp / false-target | 0/2 | 0 |
| refined/refine-wp / missing | No complete nonempty export | 1 |
| refined/refine-wp / false-post | No complete nonempty export | 1 |
| refined/refine-wp / proofRejected-modular | No complete nonempty export | 1 |
| refined/refine-wp / proofZero-modular | No complete nonempty export | 1 |
| refined/refine-wp / proofBytes-modular | 9/14 | 0 |
| refined/refine-wp / proofTwo-modular | 12/20 | 0 |
| refined/refine-wp / proofOptions-modular | 6/11 | 0 |
| refined/refine-wp / proofRejected-combined | No complete nonempty export | 1 |
| refined/refine-wp / proofZero-combined | No complete nonempty export | 1 |
| refined/refine-wp / proofBytes-combined | 32/40 | 0 |
| refined/refine-wp / proofTwo-combined | No complete nonempty export | -9 |
| refined/refine-wp / proofOptions-combined | 32/40 | 0 |
| refined/final-wp / dhcpv6DumpDnsServersOption-independent | No complete nonempty export | -9 |
| refined/final-wp / proofRejected-combined | No complete nonempty export | 1 |
| refined/final-wp / proofZero-combined | No complete nonempty export | 1 |
| refined/final-wp / proofBytes-combined | 32/40 | 0 |
| refined/final-wp / proofTwo-combined | No complete nonempty export | -9 |
| refined/final-wp / proofOptions-combined | 32/40 | 0 |

Totals: `{"phases": 10, "argv": 199, "complete_wp": 24, "incomplete_wp": 21, "completed_eva": 18, "failed_eva": 0, "csv_files": 42, "csv_rows": 95686}`. Exact exported unresolved properties are retained in `unproved-properties.json` and the read-only validation summary. Failed, empty, missing and timed-out exports remain nonpositive.

Native observations: `{"cases_per_view": 87, "matrix_checks_per_view": 87103, "other_positive_modes_per_view": 4, "excluded_controls": 5, "admitted_lifetime_controls": 2, "false_oracle_exit": 40}`. The native section of the result contains source/hash/first-fault and allocation-geometry records. Finite output/frame tests and real stream/callback controls do not establish a general callback theorem.

## Qualifications

- The historical setup reader used the nearest preceding ACSL block without checking adjacency. It overcaptured unrelated text for the two original no-RTOS definitions, which have no attached specification. A fresh reporting-only adjacency reader checks all six parsed views per snapshot, exact clause/label counts and caller/negative definition interfaces. Candidate blocks were attached; no proof/native rerun or specification change follows from this correction.

- One interface-only refinement changes the two flexible-array validity/initialization terms from option->value to &option->value[0] in matched C/H/private views. Guards and intended domains are unchanged, but equivalence to the unsupported original ACSL encoding is not independently proved. Original assessment translation failures are preserved. The successor missing-requirement and false-post attempts still abort with Undefined array-size(uint8[]), so this is not a successful workaround; the catalog revision note describes the tested hypothesis, not a proven resolution. Fresh affected-consumer assessment and final Eva/independent plus combined WP use the same refined snapshot; unchanged helper attempts remain initial evidence, not final certificates. Native executions used the previous annotation spelling; separately checked refined preprocessing has identical executable body tokens, without transferring any contract proof.

- Rejected lengths that are not multiples of 16 read only option.length; payload/code and recursion level are unused. Empty lists permit level 7 and require no payload storage, but still log. Positive lists require level below 7 and conservatively initialized readable entry bytes. No writable input or blanket separation was added.

- The target caches n before logging. Its first real callback can change length without changing n, alter subsequent bytes, or free the payload before memcpy. Entry validity/initialization does not establish lifetime across callbacks. The two actual native free-callback controls satisfy entry storage requirements and fail at the subsequent copy: admitted candidate-domain holes, not rejected-precondition successes. Native callback observations are finite and direct-target only; no external-reachability or universal callback safety claim.

- The IPv6 formatter candidate requires readable initialized word storage and optional writable 40-byte output. The 40-byte output restriction excludes legitimate shorter-buffer calls for short text; DNS uses NULL, so this does not further restrict DNS entry inputs. Entry initialization also conservatively excludes callbacks that initialize bytes before their eventual read. The formatter guarantees only the explicit nonnull output pointer on normal return. String contents, initialization, static-buffer frames and termination remain open. No unproved valid-string or copy/union initialization bridge is supplied.

- Initial Eva proofTwo reaches pointer-creation uncertainty at p += sprintf result. The all-zero formatter path avoids that formatting branch. Symbolic endian Unknowns and rejected From indirect-dependency Unknown remain distinct. All literal CSV rows, including Dead successors and multiline properties, are retained.

- Helper-only combined contexts do not reach DNS or the dispatcher. Their target clauses do not supply caller coverage; Valid and Dead property hypotheses remain separately exported. Modular callers consume unaccepted candidate interfaces; successful caller postconditions alone do not close helper bodies or their preconditions.

- Installed Typed union/Hoare warnings, memcpy representation and initialization obligations, variadic stdio models, missing frames and loop assigns remain explicit per attempt. No Bytes model or imported helper certificate is used.

- Whole-TU native PRIuSIZE/%u versus size_t format failures at DumpOptions/Auth remain unchanged. Formal frontend inserts unsigned-int casts. Ordinary dispatcher WP/Eva is translated-call diagnostic; actual whole dispatcher native execution is not claimed.

- Native setup SDK01 failed before launching its child because generated native assets lacked selection.json. The original assets and incomplete wrapper inventory remain intact; a fresh copy adds only selection metadata and its correction record. The first audit reader failed importing approved_baseline before its checks; a fresh reader adds the module search path. Neither failed attempt supplies positive evidence.

- Native setup02 consumed private formal headers outside its captured asset root. Body identity was checked, but no contemporaneous native-header freeze is claimed for that setup. Source-exact self-contained native views and setup03 correct the capture scope before the first native program run; all earlier files remain intact.

- Automatic diagnostic baseline has no SDK fingerprint. Every final-selected separate setup, assessment, final and native phase has 751 installed-share and 32,376 SDK before/after hashes. Native execution additionally pins actual linked libraries. This is not a whole-host or library-source freeze.

- Private target/helper candidates, effective C/H/private specifications and revision/consumer inventories are published locally. Consumer hints are selected-scope; broader lexical occurrences are not a fully resolved call graph. Root owns project canonical integration/invalidation and stale-header/drop-contract infrastructure.

- No executable implementation or installed model change in this task. Source-bound native regressions and 31 policy plus 15 feature tests do not certify every contract-allowed input. All reviewed/accepted/certified flags remain false.

- The candidate-only native false-oracle mode executes CHECK(0) before any target call. Its exit40 checks harness failure detection only; it is not a target-output or contract-validity control. The separate formal false_effect properties and actual excluded/admitted memory controls retain their own scopes.

## Replay and preservation

Read-only validator: `/home/moy/framac_parallel_repaired_20261228_082231/worker-dhcp/tmp/dhcpv6-dns-servers/final-tools-v4/validate_replay_v2.py`. Analysis/native plans and actual ordered argv are pinned. The final audit checks 43 previous seals, actual dependency headers and effective candidate interfaces, then records the first 31 policy and 15 feature tests for this task. Shared integration and acceptance remain coordinator-owned.

For source-guarded asset relocation, run `python3 -B /home/moy/framac_parallel_repaired_20261228_082231/worker-dhcp/tmp/dhcpv6-dns-servers/final-tools-v4/materialize_replay_assets.py --assets /home/moy/framac_parallel_repaired_20261228_082231/worker-dhcp/tmp/dhcpv6-dns-servers --out FRESH_VIEW`. Use `FRESH_VIEW/formal` and `FRESH_VIEW/native` with fresh baseline/output paths and the unchanged drivers. This copies exact inputs and rebinds native metadata paths; it does not transfer a proof or native result.
