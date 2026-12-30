# UDP header logger handoff

Separate inherited trace0 empty body with no input requirements, and explicit trace5 C-only four field readability/initialization domain. Active no termination/output/frame promise. Private guarded noRTOS scheduler declarations independently checked against actual empty bodies; public H and all executable C unchanged. No general libc/ordinary caller closure.

Reviewed, accepted and certified are false. One private helper-contract refinement; no production executable/model changes.

Result `/home/moy/framac_parallel_repaired_20261228_082231/worker-sntp/result-udp-dump-header.json` SHA256 `1feb5bad6682fc2727f6fbc7a4c4cfe83256bb601c880266bf2eecbfdc07bced`.
Annotation/profile artifact `/home/moy/framac_parallel_repaired_20261228_082231/worker-sntp/candidate-udp-dump-header.patch` SHA256 `edbf66836a9b6cdd74b6c5baec184dad09ffbe1c043b60012b629cfa311b29cb`.
Detailed scope/replay `/home/moy/framac_parallel_repaired_20261228_082231/worker-sntp/tmp/udp-dump-header/final02-tools/SCOPE.md`.

| Schedule | Completed | Valid / goals | RTE valid / goals |
|---|---:|---:|---:|
| pilot/wp-measured-scoped | True | 1 / 1 | 0 / 0 |
| pilot/wp-measured-original | True | 1 / 1 | 0 / 0 |
| pilot/wp-measured-false | True | 1 / 2 | 0 / 0 |
| pilot/wp-measured-missing_init | True | 1 / 1 | 0 / 0 |
| pilot/wp-measured-missing_valid | True | 1 / 1 | 0 / 0 |
| pilot/wp-debug-scoped | True | 2 / 14 | 0 / 8 |
| pilot/wp-debug-original | True | 2 / 14 | 0 / 8 |
| pilot/wp-debug-false | True | 2 / 15 | 0 / 8 |
| pilot/wp-debug-missing_init | True | 2 / 14 | 0 / 8 |
| pilot/wp-debug-missing_valid | True | 2 / 14 | 0 / 8 |
| pilot/wp-helper-swapInt16 | True | 2 / 2 | 0 / 0 |
| pilot/wp-helper-osSuspendAllTasks | False | 0 / 0 | 0 / 0 |
| pilot/wp-helper-osResumeAllTasks | False | 0 / 0 | 0 / 0 |
| pilot/wp-caller-udpProcessDatagram | False | 0 / 0 | 0 / 0 |
| pilot/wp-caller-udpProcessDatagram-requirements | False | 0 / 0 | 0 / 0 |
| pilot/wp-caller-udpSendBuffer | False | 0 / 0 | 0 / 0 |
| pilot/wp-caller-udpSendBuffer-requirements | False | 0 / 0 | 0 / 0 |
| pilot/wp-disabled-fixtures | True | 8 / 8 | 0 / 0 |
| pilot/wp-active-fixtures | True | 24 / 30 | 0 / 0 |
| pilot/wp-ordinary-fixture | True | 0 / 2 | 0 / 0 |
| final/wp-measured-scoped | True | 1 / 1 | 0 / 0 |
| final/wp-measured-original | True | 1 / 1 | 0 / 0 |
| final/wp-measured-false | True | 1 / 2 | 0 / 0 |
| final/wp-measured-missing_init | True | 1 / 1 | 0 / 0 |
| final/wp-measured-missing_valid | True | 1 / 1 | 0 / 0 |
| final/wp-debug-scoped | True | 7 / 14 | 5 / 8 |
| final/wp-debug-original | True | 2 / 14 | 0 / 8 |
| final/wp-debug-false | True | 7 / 15 | 5 / 8 |
| final/wp-debug-missing_init | True | 7 / 14 | 5 / 8 |
| final/wp-debug-missing_valid | True | 6 / 14 | 4 / 8 |
| final/wp-helper-swapInt16 | True | 2 / 2 | 0 / 0 |
| final/wp-helper-osSuspendAllTasks | True | 1 / 1 | 0 / 0 |
| final/wp-helper-osResumeAllTasks | True | 1 / 1 | 0 / 0 |
| final/wp-caller-udpProcessDatagram | False | 0 / 0 | 0 / 0 |
| final/wp-caller-udpProcessDatagram-requirements | False | 0 / 0 | 0 / 0 |
| final/wp-caller-udpSendBuffer | False | 0 / 0 | 0 / 0 |
| final/wp-caller-udpSendBuffer-requirements | False | 0 / 0 | 0 / 0 |
| final/wp-disabled-fixtures | True | 8 / 8 | 0 / 0 |
| final/wp-active-fixtures | True | 24 / 30 | 0 / 0 |
| final/wp-ordinary-fixture | True | 0 / 2 | 0 / 0 |
| final/wp-helper-false-osSuspendAllTasks | True | 1 / 2 | 0 / 0 |
| final/wp-helper-false-osResumeAllTasks | True | 1 / 2 | 0 / 0 |
| combined/measured-nullHeader-target | False | 0 / 0 | 0 / 0 |
| combined/measured-nullHeader-caller | True | 2 / 2 | 0 / 0 |
| combined/debug-zeroHeader-target | True | 2 / 2 | 0 / 0 |
| combined/debug-zeroHeader-caller | True | 0 / 2 | 0 / 0 |
| combined/debug-fullHeader-target | True | 2 / 2 | 0 / 0 |
| combined/debug-fullHeader-caller | True | 0 / 2 | 0 / 0 |

These schedules overlap and cannot be summed. Initial/refined/combined profiles, independent/helper/caller evidence and finite native matrices remain distinct. Empty/missing/failed exports are nonpositive. Standard stdio contracts and unproved caller/library initialization cuts remain explicit.

Each native phase: eight positive processes each MATRIX2401/READONLY1/UNALIGNED1; disabled profiles additionally UNUSED3. Fourteen memory/oracle abort controls; actual logger/endian/noRTOS/library execution, no wrappers/providers/exclusions. Ordinary callers are absent after linker GC, with their known two active-format diagnostics retained.

Captured policy31/feature15 tests passed. Sealed 1501 assets / 3747 raw files / 32 input manifests / 42 reports; 21740 prior hashes verified.

Portable replay: initial task INITIAL_ARGV.json; refinement EXECUTION_MAP.json (explicit baseline/assets/header paths); separate combined source-based driver; final validate.py accepts explicit fresh phase/plan/capture paths and optional path mapping. Publication plan pins actual entrypoints.

# UDP header logger scope

Target core/udp.c:udpDumpHeader:1 on the repaired private snapshot. Reviewed, accepted and certified remain false. One substantive refinement adds guarded private no-RTOS scheduler declarations; no production executable C/H or installed model changes. Initial and refined phases remain separately source-bound.

The inherited measured UDP_TRACE_LEVEL=0 makes the function empty. Its candidate has no input requirements, assigns nothing, terminates true and exits false. Only the single exported assigns goal is counted; automatic/unexported clauses and zero-RTE coverage are not invented as additional goals. NULL, uninitialized, short, readonly and unaligned storage in this disabled profile does not validate active reads.

The separately generated UDP_TRACE_LEVEL=5 profile reads exactly srcPort, destPort, length and checksum, with independent field readability and initialization requirements. No whole-object/padding initialization, encoded-length bound, field-value restriction or separation requirement is introduced. The encoded length is only formatted. C-only placement is a deliberate private-body diagnostic, not a public matched-H/API guarantee. The active contract deliberately has terminates false/exits true and no output/frame/preservation claim. Its two vacuous global obligations are not evidence of logging termination or absence of exits.

Initial active WP exported2/14 with0/8RTE; the no-effect frame of actual empty noRTOS scheduler functions was absent, and their independently selected schedules exported empty arrays. Refinement loads actual os_port_config.h then guards two exact void(void) declarations with USE_NO_RTOS, adding terminates true/exits false/assigns nothing. Public os_port_none.h and real os_port_none.c remain byte-identical; parsed canonical definitions carry the merged private clauses while preceding normalized declarations are bare. Original views retain bare private declarations. Independent actual-body and false-helper schedules are separate; a helper_false header never appears in any positive target schedule. No RTOS/concurrency theorem follows.

The fresh refined active target exported7/14 with5/8RTE: all four field memory accesses and the first initialization pass. Three later initialization checks and four generated fprintf valid-string requirements remain open. No new separation/initialization bridge was added to force library preservation. Standard Frama-C stdio/variadic contracts, frame/From clauses and generated termination/exits specifications are assumptions; they are not proofs of actual libc bodies. Full raw warnings, parsed fprintf_va declarations and actual consumed installed model files are retained. The final fixed phase is not a union with initial successes.

Actual swapInt16 and selected empty scheduler C bodies are supplied. NetBuffer/IP and other ordinary UDP caller helpers are not supplied as bodies in this logger closure; original header/default contracts remain open. Omitted strategy/generated interface units are read from actual baseline argv and recorded. Both ordinary ProcessDatagram and SendBuffer full and call-requirement schedules remain separate from target/helper evidence. The constructed callerProcessShort fixture passes NULL interface and reaches interface->netContext before buffer/length handling; its Invalid memory access occurs before the target, so it is not a positive short-message caller test.

The whole-UDP active native translation unit has two original PRIuSIZE/%u versus size_t diagnostics at lines262/993 in ordinary callers. Only these exact warning logs are allowed for that one debug object; all other source/fixture objects are strict. This is the existing P14 profile family, recorded under worker fixes/udp-trace-size-format without a production fix. Native linker symbols confirm both affected ordinary callers are discarded and unexecuted. Frama-C inserts unsigned-int casts in those callers, which is not a native ABI repair. Its target format transformations %hu/%04hX versus native PRIu16=u/PRIX16=X are explicitly model-bound.

Each initial/refined native phase has194 commands,32 actual optimized/sanitized/plain dependency sets, eight positive processes and14 negative processes. Each positive process compares all7^4=2401 numeric tuples against independently assembled expected text, plus readonly and packed unaligned live headers. Disabled profiles additionally call NULL, one-byte and uninitialized storage, all unused by the empty function. There are no wrappers, providers or backend exclusions. Real fprintf(stderr), swapInt16 and noRTOS scheduler bodies execute; temporary-file/dup2 observation uses the captured host libc. Finite native success is not a universal availability, initialization, provenance, threading or formatting theorem.

Active native memory controls reach NULL-member access without inferred width, checksum READ2 at offset6 in a6-byte allocation after three earlier prints, and source-port READ2 at offset0 straddling a1-byte allocation. These violate active candidate field requirements; original ordinary-caller validity remains open. False-output and false-endian assertions provide separate effective oracle controls in both profiles. Source hashes/first frames/line shifts/geometry are bound to each actual phase, not inferred from fixture intention.

Fresh combined contexts are disabled NULL and active zero/full headers, each target and caller in a separate source-based Eva→WP process, with no saved-state reuse. Their surviving paths, library assumptions and inactive/global properties are retained separately; they do not discharge independent obligations. No explicit active target From guarantee is proposed. All finite frame/From rows retain statuses, duplicates, inactivity and pruning qualifications.

The reader preserves exact seven-column TSV bytes and only recognized complete/disjoint behavior continuations. Completed WP requires rc0, no timeout, a nonempty actual report, exact announced inventory, unique(goal,behavior), full function/goal/behavior/property identities, and passed iff verdict=valid. Failed/partial/empty/missing exports stay diagnostic; genuine solver/export variance is allowed without historical substitution. Named false controls require their own reachable target exit and exact source/alarm, rather than a later caller exit. Unknown requirements are not relabeled Invalid; NON TERMINATING analysis-bottom is not source nontermination.

Full project/sibling inputs, actual consumed headers/configs, all751 installed share files and eight resolved tools are hashed before/after. Native actual-M coverage is not exhaustive SDK/runtime capture. Why3 provider path-line normalization preserves provider binary hashes; no model/config edits. Initial preparation failures and unexecuted draft corrections retain exact lineage. Captured31 policy and15 feature tests are run only after substantive captures close.

Closed fixed outcomes: initial125 commands comprise67diagnostics/38Eva/20WP, with14completed nonempty WP,2empty scheduler helpers and4caller90s missing exports. Final143 commands comprise79diagnostics/42Eva/22WP, with18completed nonempty and4caller90s missing exports. Refined selected scheduler bodies export one valid assigns goal each; their false-helper controls export1/2 and each own Eva normal exit plus named Invalid negative_helper. Missing-init target WP remains insensitive7/14; missing-valid falls to6/14 with4/8RTE, distinct from the reached Eva controls. Disabled fixtures8/8; active fixtures24/30 with six open termination/exits checks; invalid-interface fixture0/2zeroRTE.

The six combined invocations closed: disabled NULL target has an empty export, its caller2/2; active zero/full target2/2 each are only the deliberately vacuous termination/exits obligations, both callers0/2. All six havezeroRTE in exported JSON. Eva filtering/context assumptions are not a replacement independent runtime inventory. Combined results are neither a partition nor an aggregate certificate. Both initial/refined native phases completed194 commands and64external header-discovery commands, each with eight2401-tuple positive processes and14aborts. All substantive source/model captures closed unchanged; no substantive retry after the single refinement.

Read-only validation01 failed on the reader assumption that ASan region-description addresses equal access starts. All four mode3 logs actually report READ2 at allocation offset0 and a region-description address at offset1 (0bytes after the1-byte region). The final reader separately checks both addresses and the straddling bounds, preserving exact source lines/categories. Validation01 and its stable input capture remain; only the reader was corrected. Expectations were already generated successfully and are reused byte-identically. The continuation uses PUBLICATION02_PLAN.json and fresh validation02; tests are still their first invocation. No proof/native rerun or oracle/source change.
