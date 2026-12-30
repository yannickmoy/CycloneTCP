# Repaired-snapshot DHCP elapsed-time investigation

Self-reviewed local submission; reviewed, accepted and certified remain false. Broad target and finite caller contexts remain distinct.

## Exported schedules

| Selection | Valid / exported |
| --- | --- |
| proof-01/independent | 27/27 |
| proof-01/helpers | 4/4 |
| proof-01/actual-clock-body | 30/30 |
| proof-01/modular-callers | 43/59 |
| proof-01/combined-proofElapsedRange | 17/21 |
| proof-01/combined-proofElapsedReadonly | 7/7 |
| proof-01/combined-proofElapsedWrap | 7/7 |
| proof-01/combined-proofElapsedSaturation | 7/7 |
| proof-01/ordinary-send | 67/228 |
| proof-01/false-target | 0/2 |
| proof-01/missing-requirements | 9/14 |
| range-proof-01/modular-range | 17/20 |
| range-proof-01/combined-proofElapsedRange | 8/8 |

## Native observations

- native-01/original: calls=1179655 checks=3538958.
- native-01/view: calls=1179655 checks=3538958.

## Scope and limitations

This is fresh revalidation of the current repaired snapshot, not an import of the historical elapsed-time proof or its saved states. The target's existing C and H contracts are byte-matched and unchanged. Under the measured no-RTOS profile they require readable whole-context storage and initialized configStartTime and systemTicks, and propose termination, no exits, no writes and the stated result dependencies. Unrelated context fields need not be initialized; actual readonly contexts are allowed. Whole-object readability remains a conservative existing restriction. No new target precondition, alias separation, output-clock equality or initialization bridge is introduced.

The implementation takes the actual osGetSystemTime value, computes uint32 modular subtraction from configStartTime, divides by1000, caps at65535, and converts through the real swapInt16/htons path. C does not specify the relative evaluation order of the clock call and context-field read within the subtraction expression. No claim relies on clock-before-field-read ordering or equality to a later volatile sample. Other OS backends, concurrent context lifetime changes, real-clock accuracy and elapsed wall time across multiple counter wraps are outside these results.

Independent target WP, the independently selected actual clock/swap bodies, and the actual-clock-body inline selection are separate exports. The ordinary project clock interface has initialization/termination/frame/dependencies but no exact-return-time postcondition. The inline selection removes only that private declaration contract, retains the actual source body, and was parsed to check that no residual callee statement contract or clock call remains. Installed models are unchanged. The pure fixed-shift/mask swap helper can have no generated RTE goal; its bounded uint16 arithmetic and actual clauses remain separately visible. No previous helper certificate is transferred.

All finite entry contexts use program entry (-no-lib-entry), actual target/helper bodies and the existing Frama-C interval builtin declaration. The initial range fixture's frame omitted effects permitted by that builtin's declared model-state writes. This is an unsupported fixture frame under the declared model, not merely a slow prover and not a claim that the model state changes on every call. One fixture-only refinement includes that state in the range fixture's assigns/from clause. Target/helper C/H, native fixture and all other callers are unchanged; only the affected range parse/Eva/From/modular/combined checks run again. The initial evidence and its four open combined frame obligations remain preserved. The builtin is a functional analysis input model, not a production RNG provider or a security claim.

Finite From clauses and assertions are preserved with all seven raw CSV fields, including multiline continuations and duplicates. Valid, Unknown, Invalid and Dead statuses are separate. Caller entry requirements, callee checks, fixture frame/dependency statements and target body properties are not conflated. The exact all-uint32 range fixture and constant readonly/wrap/saturation contexts are not universal heap/caller proofs. Modular initialization and other remaining cuts are reported rather than assumed. The ordinary SendDiscover selection contains the actual source and support units, but its resource, callback and backend obligations remain open; there is no native ordinary-Send execution or full-network closure claim. Automatically generated baseline callee-contracts.c is omitted from all new substantive sources.

Both native views execute unchanged target, no-RTOS clock and endian bodies. Each observed matrix covers three uint32 start partitions, every uint16 seed and six delta patterns around division, saturation and wrap boundaries, plus four actual static-const contexts and three partially initialized contexts. The independent uint64 modular-subtraction/division/saturation and arithmetic byte-swap oracle checks values. Fully initialized pattern contexts have whole-byte context and tick frames; readonly and partial contexts have their explicitly tested frames. These are sequential finite observations, not an exact volatile-clock postcondition or universal mathematical proof. Counts are taken from successful actual logs, not forecasts.

Only the annotated view executes the two negative native controls. NULL context and the short start-field buffer violate the existing entry domain; they are not production defect or reachability claims. The actual first source statement, four-byte short-buffer read, load start, first reported invalid byte and allocation region are bound separately. The null-member report has no invented width. Formal false-post and missing-requirement controls keep their actual goal identities and unresolved or invalid conditions; Dead successors never count as caller coverage.

Preparation histories remain intact: the automatic original baseline stops at unreviewed_target and has no SDK fingerprint; the first separate setup wrapper stopped before its child on missing asset-local selection metadata. A fresh copy added only that file. Full setup retained two existing full-Wall unused-parameter failures and one rejected two-assertions-per-comment fixture parse. Another fresh copy split only the two comment delimiters and ran the three affected diagnostics. Actual format/type/native-unit checks remain strict; no warning suppression or production fix was used. Complete contemporaneous source/config/tool, all751 installed-share files and32,376 SDK files are captured for each separate completed phase. Failed partial setup is not promoted to a complete capture.

No new implementation defect or code fix is established. Excluded invalid-storage controls, fixture/model frame correction and outstanding caller/model requirements are recorded separately from production findings. Existing repaired capacity/arithmetic/parser findings remain in the dedicated main fixes record. Current production C/H and installed models are unchanged. Self-review and local sealing do not grant acceptance: reviewed, accepted and certified remain false.

## Runtime controls

- native-01/negative-null-context: annotated-view-only excluded elapsed entry-domain control; first intended memory site matched=True; reported width=None.
- native-01/negative-short-start: annotated-view-only excluded elapsed entry-domain control; first intended memory site matched=True; reported width=4.

## Replay

Generate a fresh matching profile with run_baseline.py --assets --out from CycloneTCP. primary-fixed2/run_elapsed.py accepts --run --assets --out and --phase setup/fixture-setup/proof/native under capture_native_sdk.py. Never load a historical saved state into a fresh source run. Fixed120s wall/1s prover/par1 limits remain unchanged. Initial formal/native assets are primary-fixed2. range-fixed/run_elapsed.py --phase range-proof selects only the corrected range fixture Eva/modular/combined checks; fixture-setup selects only the three affected diagnostics. All finite Eva fixtures use program entry (-no-lib-entry). There is no repeated independent or native claim.

The read-only final-tools/validate_replay.py accepts explicit --baseline, repeated --phase, --assets and a fresh --out. It checks full captures, exact ordered argv, nonempty successful exports, bool verdicts, unique two-/four-field goal keys, full CSVs and actual source-bound native controls without rerunning analysis or tests; solver variance is allowed.

The first31policy/15feature tests ran after substantive captures. All preceding local seals were rehashed.
