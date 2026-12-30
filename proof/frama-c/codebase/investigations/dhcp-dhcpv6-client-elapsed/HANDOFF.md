# Repaired-snapshot DHCPv6 elapsed-time investigation

Self-reviewed local submission; reviewed, accepted and certified remain false. Broad target and finite caller contexts remain distinct.

## Exported schedules

| Selection | Valid / exported |
| --- | --- |
| proof-01/independent | 37/37 |
| proof-01/helpers | 4/4 |
| proof-01/actual-clock-body | 40/40 |
| proof-01/modular-callers | 67/83 |
| proof-01/combined-proofElapsedRange | 9/9 |
| proof-01/combined-proofElapsedReadonly | 8/8 |
| proof-01/combined-proofElapsedWrap | 8/8 |
| proof-01/combined-proofElapsedSaturation | 8/8 |
| proof-01/combined-proofElapsedFirstSparse | 8/8 |
| proof-01/ordinary-send | incomplete: exit 1, timeout False |
| proof-01/false-target | 0/3 |
| proof-01/missing-requirements | 20/28 |

## Native observations

- native-01/original: calls=3538960 checks=10616867.
- native-01/view: calls=3538960 checks=10616867.

## Scope and limitations

This is fresh revalidation of the current repaired snapshot. Historical elapsed-time reports and saved states are not imported as certificates. The existing target C and H contracts match byte for byte and remain unchanged. Under the measured no-RTOS profile they require readable whole-context storage and initialized retransmitCount; exchangeStartTime and systemTicks initialization are required only when that count is nonzero. Readonly contexts and unrelated uninitialized fields remain allowed. Whole-object readability is a conservative existing restriction. No new separation, writable-context, unconditional start/clock initialization or output-clock equality premise is added.

The actual zero-count branch reads the count, sets the local time to zero, then uses the real htons/swap path. It does not read exchangeStartTime or call osGetSystemTime. The nonzero branch uses the actual volatile clock, computes uint32 modular subtraction from exchangeStartTime, divides by 10, caps at 65535 and converts through swapInt16. C does not order the clock call relative to the start-field read within their subtraction expression. No claim uses equality to a later clock sample, physical clock accuracy, another OS backend or elapsed wall time across multiple counter wraps.

Independent target WP, the independently selected actual no-RTOS clock/swap bodies, and the actual-clock-body inline selection are separate exports. The existing project clock declaration has initialization, termination, frame and dependencies, but no exact-return-time postcondition. The inline variant removes only its private declaration contract; parsed inspection checks that the actual volatile read remains with no residual callee call or statement contract. Public helper C/H and installed models remain unchanged. No earlier helper certificate or successful generated provider is transferred; baseline callee-contracts.c is omitted from all new substantive sources. The fixed-shift/mask swap body may generate no RTE goal, which does not become an extra obligation or proof count.

Five finite program-entry contexts use actual target/helper bodies: arbitrary uint32 count/start/tick inputs, a readonly context, wrap, saturation, and a first-message context initializing only count. The range fixture includes writes permitted by the installed Frama-C interval input model in its assigns/from clause from the outset; this does not assert that the model state changes on every call. This is a functional analysis input, not a production RNG implementation or security claim. The first-message native observation uses an actually C-initialized clock global and cannot itself prove absence of a clock read. Source and formal branch evidence remain distinct from that finite observation.

The target's existing From clause names exchangeStartTime and systemTicks even though the zero-count branch does not read them. Initialization/From model results, fixture assertions, call requirements and target properties remain separately visible in all seven raw CSV fields, including multiline continuations and duplicates. Valid, Unknown, Invalid and Dead statuses are not conflated. Finite dependency reports apply to their modeled terminating contexts; they do not prove arbitrary heap or caller closure. Readonly, sparse and all-uint32 fixtures impose their own entry setup and do not establish an unstated functional postcondition for every client call.

The ordinary dhcpv6ClientSendMessage selection contains actual source units. It reaches the elapsed computation after allocation, header/options and IA processing, and before addOptionsCallback. Its allocation, buffer, options, interface and backend requirements remain independent obligations, with no success or initialization bridge. Existing source/helper contracts used modularly are not accepted providers. There is no native ordinary-SendMessage execution or general network-path claim. The actual ordinary-send attempt exited 1 during Typed translation with Undefined array-size (uint8[]) after incompatible-pointer model warnings; it produced no WP JSON export. This is a model/translation failure, not a proved caller or production execution failure.

Both native views execute unchanged target, no-RTOS clock and endian bodies. The matrix covers three uint32 start partitions, every uint16 seed, six delta patterns around division/saturation/wrap boundaries and three counts (zero, one and UINT_MAX). Twelve actual static-const calls and four partial-context calls supplement it. The independent uint64 modular-subtraction/division/saturation and arithmetic byte-swap oracle checks values. Fully initialized pattern contexts have whole-byte context and tick frames; readonly and partial contexts retain only their explicitly checked frames. Counts are read from successful actual logs, not forecasts. These are sequential finite observations, not a formal volatile-clock equality theorem.

Only the annotated view executes the three runtime controls: NULL context, a buffer ending inside retransmitCount, and a buffer ending inside exchangeStartTime with a valid stored nonzero count. They violate the existing entry domain and do not establish a production defect or external reachability. Each actual first diagnostic is bound to the exact target source line/hash and read site. Load start, reported invalid address, width and allocation region remain distinct. Null-member diagnostics have no invented access width. Formal false-post and missing-count/start/storage controls preserve actual goal identities, including any ineffective or partial checks. Dead successors never count as caller coverage.

Preparation failures are retained: the fresh automatic baseline stops at unreviewed_target and has no SDK fingerprint. Full setup retains original/view full-Wall unused-parameter failures plus an unused result in the sparse fixture, where the value initially appeared only in ACSL assertions. A fresh copy adds only the discarded expression (void)value to that fixture and reruns the three affected diagnostics. All target, helper, native fixture and other clauses remain unchanged. Actual format/type/native-unit checks stay strict, with no production warning suppression. Each separate completed setup, proof and native phase captures source/config/tool inputs, all 751 installed-share files and 32,376 SDK files from its start. The outer wrapper's historical no_retroactive_primary_or_parse_capture schema is retained; it does not mean these separate phases lacked capture.

No new implementation defect or code fix is established. Excluded invalid-storage controls, fixture compile correction and remaining caller/model requirements are separate findings. Existing repaired capacity/arithmetic/parser findings remain in the dedicated main fixes records. Current production C/H and installed models are unchanged. Self-review and local sealing do not grant acceptance: reviewed, accepted and certified remain false.

## Runtime controls

- native-01/negative-null-context: annotated-view-only excluded elapsed entry-domain control; first intended memory site matched=True; reported width=None.
- native-01/negative-short-count: annotated-view-only excluded elapsed entry-domain control; first intended memory site matched=True; reported width=4.
- native-01/negative-short-start: annotated-view-only excluded elapsed entry-domain control; first intended memory site matched=True; reported width=4.

## Replay

Generate a fresh matching profile with run_baseline.py --assets --out from CycloneTCP. primary-fixed/run_elapsed.py accepts --run --assets --out and --phase setup/fixture-setup/proof/native under capture_native_sdk.py. Never load a historical saved state into a fresh source run. Fixed120s wall/1s prover/par1 limits remain unchanged. Initial formal/native assets are primary-fixed. No substantive refinement was executed. All finite Eva fixtures use program entry (-no-lib-entry). Five contexts include an initialized-count-zero context with uninitialized start/state. Native has no ordinary SendMessage run.

The read-only final-tools/validate_replay.py accepts explicit --baseline, repeated --phase, --assets and a fresh --out. It checks full captures, exact ordered argv, nonempty successful exports, bool verdicts, unique two-/four-field goal keys, full CSVs and actual source-bound native controls without rerunning analysis or tests; solver variance is allowed.

The first31policy/15feature tests ran after substantive captures. All preceding local seals were rehashed.
