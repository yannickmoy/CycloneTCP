# DHCPv6 Auth option logger: qualified investigation

The selected function remains **unaccepted/unproved**. Its native target is blocked by an unchanged strict PRIuSIZE format mismatch; formal accepted paths are translated-call diagnostics. This work concerns only opaque bytes, logging, memory and contracts.

## Scope and evidence

The candidate preserves short-error inputs and records conservative accepted payload/level requirements. Actual no-RTOS, endian and array helper bodies were checked afresh. Entry validity does not establish lifetime across logging callbacks.

| Attempt | Valid/exported | Exit |
| --- | --- | --- |
| formal/assess-wp / helper-noRTOS | 2/2 | 0 |
| formal/assess-wp / helper-endian | 2/2 | 0 |
| formal/assess-wp / helper-array | Incomplete/failed attempt; any report is diagnostic | -9 |
| formal/assess-wp / false-array | 0/1 | 0 |
| formal/assess-wp / false-noRTOS | 0/2 | 0 |
| formal/assess-wp / target-original | Incomplete/failed attempt; any report is diagnostic | -9 |
| formal/assess-wp / target-entry | Incomplete/failed attempt; any report is diagnostic | -9 |
| formal/assess-wp / false-target | 0/2 | 0 |
| formal/assess-wp / missing | Incomplete/failed attempt; any report is diagnostic | 1 |
| formal/assess-wp / false-post | Incomplete/failed attempt; any report is diagnostic | 1 |
| formal/assess-wp / proofNoRtos-modular | 2/2 | 0 |
| formal/assess-wp / proofEndian-modular | 3/3 | 0 |
| formal/assess-wp / proofArrayZero-modular | 4/4 | 0 |
| formal/assess-wp / proofArrayByte-modular | 2/4 | 0 |
| formal/assess-wp / proofRejected-modular | Incomplete/failed attempt; any report is diagnostic | 1 |
| formal/assess-wp / proofMinimum-modular | 9/14 | 0 |
| formal/assess-wp / proofBytes-modular | 11/18 | 0 |
| formal/assess-wp / proofOptions-modular | 6/11 | 0 |
| formal/assess-wp / proofNoRtos-combined | Incomplete/failed attempt; any report is diagnostic | -9 |
| formal/assess-wp / proofEndian-combined | Incomplete/failed attempt; any report is diagnostic | -9 |
| formal/assess-wp / proofArrayZero-combined | Incomplete/failed attempt; any report is diagnostic | -9 |
| formal/assess-wp / proofArrayByte-combined | Incomplete/failed attempt; any report is diagnostic | -9 |
| formal/assess-wp / proofRejected-combined | Incomplete/failed attempt; any report is diagnostic | 1 |
| formal/assess-wp / proofMinimum-combined | 44/62 | 0 |
| formal/assess-wp / proofBytes-combined | Incomplete/failed attempt; any report is diagnostic | -9 |
| formal/assess-wp / proofOptions-combined | Incomplete/failed attempt; any report is diagnostic | 0 |
| count-invariant/support-wp / helper-array | Incomplete/failed attempt; any report is diagnostic | -9 |
| count-invariant/support-wp / false-array | 0/1 | 0 |
| count-invariant/support-wp / proofArrayZero-combined | 25/25 | 0 |
| count-invariant/support-wp / proofArrayByte-combined | 33/35 | 0 |
| count-invariant/final-wp / dhcpv6DumpAuthOption-independent | Incomplete/failed attempt; any report is diagnostic | -9 |
| count-invariant/final-wp / proofRejected-combined | Incomplete/failed attempt; any report is diagnostic | 1 |
| count-invariant/final-wp / proofMinimum-combined | 44/62 | 0 |
| count-invariant/final-wp / proofBytes-combined | Incomplete/failed attempt; any report is diagnostic | -9 |
| count-invariant/final-wp / proofOptions-combined | 44/62 | 0 |

Totals: `{"phases": 8, "argv": 141, "complete_wp": 18, "incomplete_wp": 17, "completed_eva": 14, "failed_eva": 0, "csv_files": 33, "csv_rows": 61695}`. Exact goal identities, unresolved formulas, warnings, complete multiline CSV/From rows and actual ordered argv are retained in the validation package. Native programs executed: **0**; strict failures are setup evidence, not runtime control success.

## Qualifications

- Native PRIu8/PRIu16 expand to u and PRIX8 to X, while Frama uses narrow hhu/hu/hhX formatting models. Native original/candidate preprocessing identities do not establish native-versus-Frama semantic identity; the separate size_t cast boundary is also retained in format-boundary.json.

- Known findings deduplicate to fixes/PENDING.md P14 and fixes/dhcp-pending-callback-profile-findings.md (native64 format profile), plus P01 source-derived callback-lifetime scope. The local finding-reconciliation.json pins these existing records; no Auth-specific runtime callback witness or new shared fix is claimed.

- Functional byte/length/logging/memory/frame investigation only. No authentication, cryptographic primitive, secrecy, security-strength or hardness claim.

- The actual target itself has a strict native ABI format mismatch: size_t n is passed to PRIuSIZE, which expands to %u on the measured x86_64 profile. Both unchanged original and candidate extracted targets fail -Werror=format, as do the whole translation units. No warning suppression, executable fix or successful provider was added. Native target programs and their positive/sanitizer/runtime controls were not executed; no native output or callback witness is claimed.

- Frama-C translates that call by inserting an unsigned-int cast. Accepted-path WP/Eva therefore describe the translated source under installed stdio/variadic models; they cannot establish unchanged native semantic equivalence. Rejected paths return before logging, but their independent obligations and export status remain separately reported.

- Rejected decoded lengths below sizeof(Dhcpv6AuthOption) require only readable initialized length storage and a nonnull option. Payload, code and recursion level are unused. Accepted lengths conservatively require readable initialized entry payload and level<6 because actual replay/info array calls use prefix[level+2]. No writable input or blanket separation was imposed. Entry initialization excludes legitimate contexts where an earlier callback initializes later-read bytes; this candidate is not a minimal domain.

- Accepted execution caches the payload pointer and n before the first log, then rereads protocol/algorithm/rdm and array contents after distinct logging calls. Entry storage does not preserve callback lifetime or data. No arbitrary callback, output string, initialization, normal-return frame or accepted termination bridge exists. First-callback mutation/free consequences are source-derived boundaries only in this batch, not native observations.

- Actual debugDisplayArray, swapInt16 and no-RTOS bodies remain available for Eva/From; independent helper WP is separate from target/caller checks. Array entry data and prefix conditions are conservative; the actual stream argument is unused and TRACE_PRINTF uses global stderr. Logging callback preservation and finite frames remain unresolved. Prior lane helper contracts were resolved by exact source/header/body/revision hashes, with no inherited successful certificate.

- Initial Eva first obstructions are symbolic endian postcondition/assertion Unknown and the rejected target From indirect-dependency Unknown. Finite accepted calloc contexts include real OOM early returns; Valid/Dead counts do not cover every allowed allocation or callback. Dead successors and helper-only contexts do not count as target reachability.

- The initial proofOptions-combined command has exit0 but timeout=true and a present JSON. It remains nonpositive; command completion and export presence are checked separately.

- Raw Typed/Hoare/packed-field warnings, unsupported alignment/function-pointer checks, library specifications and missing loop/stdio effects remain attached to each attempt. Missing, empty, translation-aborted, timed-out or failed exports are nonpositive. Literal seven-column CSVs retain multiline continuations and duplicates.

- One helper-body refinement adds only count_unchanged: length == \at(length,Pre) to the array loop, preserving every interface, callback/data domain and executable byte. It retains a by-value local count, not pointed storage or caller fields. Establishment/preservation are independent obligations; no helper guarantee follows merely from adding the hint. Fresh support checks and both final target modes use the successor snapshot; initial assessment remains separate. Support combined scopes select the array/no-RTOS bodies, excluding the unreached target/dispatcher; their denominators are not a matched comparison with the broad initial combined scopes.

- Automatic diagnostic baseline timed out at its fixed15-second limit and has no SDK fingerprint. Every separate setup/assessment/final phase has complete current 751 installed-share and 32,376 SDK before/after captures. This is not a whole-host or library-source freeze.

- Original-view bytes differ from captured sources only by exact blank-line insertions in Common/os_port_none.c/.h and Common/debug.c/.h. Byte identity is false for those four files; string/comment-aware token identity is separately checked. The initial final-audit reader failed at its byte assertion before any tests. Its failed record is preserved; final-audit-02 verifies exact differences and provides both the historical view patch and captured-source-candidate.patch. No analysis/native/source rerun or mutation occurred.

- Original source-resolution KeyError and setup-audit module lookup failure remain immutable failed readers; fresh reporting-only successors passed. The earlier unrecorded inline metadata inspection failure is explicitly retained in source-inspection-history.json, without retrospective execution capture.

- Private target/helper revisions and matching C/H/private views, normalized adjacent effective clauses and consumer manifests are lane-local publication. Root owns project canonical integration/invalidation. The selected lexical reverse-consumer inventory is not a resolved whole-project graph; stale-header/drop-contract pipeline tests remain missing infrastructure.

- No executable implementation or installed model change. First31 policy plus15 feature tests check tooling policy, not full target correctness. Worker self-review is distinct from coordinator review and acceptance; reviewed/accepted/certified remain false.

## Replay and preservation

Analysis: `/home/moy/framac_parallel_repaired_20261228_082231/worker-dhcp/tmp/dhcpv6-auth-logging/formal-assets-count/run_auth.py --run FRESH_BASELINE --assets COPIED_FORMAL_ASSETS --out FRESH_OUTPUT --phase PHASE` (WP phases additionally `--eva FRESH_EVA`), always inside the pinned SDK wrapper. Read-only validator: `/home/moy/framac_parallel_repaired_20261228_082231/worker-dhcp/tmp/dhcpv6-auth-logging/final-tools/validate_replay_v4.py`. The audit checks44 prior seals and first31+15tests. Next source-only work is the Options/Relay/IA recursive SCC, followed by its Message parent; no helper closure is transferred. Shared integration and acceptance remain coordinator-owned.
