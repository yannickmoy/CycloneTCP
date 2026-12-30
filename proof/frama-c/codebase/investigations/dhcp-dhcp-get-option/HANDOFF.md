# Repaired DHCP option getter investigation

Self-reviewed local submission; reviewed, accepted and certified remain false. Retained and guarded-domain candidates have separate schedules and limitations.

## Exported schedules

| Selection | Valid / exported |
| --- | --- |
| proof-01/independent | 149/151 |
| proof-01/advance-arithmetic | 5/5 |
| proof-01/modular-callers | 104/131 |
| proof-01/combined-proofShort | 44/44 |
| proof-01/combined-proofFirst | 51/51 |
| proof-01/combined-proofSecond | 57/57 |
| proof-01/combined-proofMalformed | 45/45 |
| proof-01/combined-proofEnd | 39/39 |
| proof-01/combined-proofReadonly | 43/43 |
| proof-01/combined-proofUnusedPayload | 15/15 |
| proof-01/ordinary-offer | incomplete: exit -9, timeout True |
| proof-01/false-target | 0/6 |
| proof-01/missing-requirements | 23/32 |
| reached-proof-01/independent | 86/103 |
| reached-proof-01/advance-arithmetic | 5/5 |
| reached-proof-01/modular-callers | incomplete: exit -9, timeout True |
| reached-proof-01/combined-proofShort | 17/17 |
| reached-proof-01/combined-proofFirst | 27/29 |
| reached-proof-01/combined-proofSecond | 38/41 |
| reached-proof-01/combined-proofMalformed | 23/29 |
| reached-proof-01/combined-proofEnd | 15/15 |
| reached-proof-01/combined-proofReadonly | 19/21 |
| reached-proof-01/combined-proofUnusedPayload | 33/39 |
| reached-proof-01/combined-proofHugeEnd | 17/25 |
| reached-proof-01/combined-proofHugeFirst | 23/27 |
| reached-proof-01/ordinary-offer | incomplete: exit -9, timeout True |
| reached-proof-01/false-target | 0/6 |
| reached-proof-01/missing-requirements | 18/29 |

## Native observations

- native-01/original: actual_calls=4456933; subtraction-bounded first-match oracle, full code/selector and length-octet pairs, byte frames, no-access and read-only input passed
extra_actual_calls=3; two huge-length early-return and one unread-payload observations outside retained candidate requirements.
- native-01/view: actual_calls=4456933; subtraction-bounded first-match oracle, full code/selector and length-octet pairs, byte frames, no-access and read-only input passed
extra_actual_calls=3; two huge-length early-return and one unread-payload observations outside retained candidate requirements.
- reached-native-01/original: guarded_actual_calls=247; finite source observations, no universal contract proof.
- reached-native-01/view: guarded_actual_calls=247; finite source observations, no universal contract proof.

## Scope and limitations

The complete getter proof remains conditional on its actual exported obligations. The first independent run uses the exact current C/H contract, including whole-option readability/initialization and the residual-length cap `SIZE_MAX-255`. That cap excludes the top fifteen size_t input lengths in this 240-byte-header profile. It is retained historical specification, not a new caller guarantee. The getter reads no fixed header fields, returns without message access for lengths through 240, skips PAD, stops at END or a malformed/truncated ordinary option, and reads only reached code/length bytes. Payload bytes are never inspected. The unread-payload initial Eva fixture is rejected by initialized_options and has Dead successors; its combined result is not coverage of that legitimate source path.

The single alternative contract uses an inductive traversal predicate and guards origin/code/length requirements by actual reachability and header guards. It removes the obsolete size cap and whole-payload initialization requirement. Origin/provenance and reached-byte initialization remain explicit; it does not promise every pointer representation is a valid C call argument. The least-reachability definition follows PAD advancement, END termination and complete nonmatching ordinary-option advancement. It is not an assumed helper certificate. Stronger first-match, not-found and returned-header posts are conjectures until individually discharged. The old whole-range From expression is removed: assigns-result frames and finite computed dependencies must not be reported as a universal new From theorem. No running, allocation-success, output-writability, separation, callback or initialization bridge is added.

The guarded independent run also emits Undefined array-size (uint8[]) at the typed origin requirement and a missing result-From warning. These model/translation and dependency limits qualify its exported counts. New finite unread-payload and huge early-return paths are live, but quantified entry requirements and traversal facts remain Unknown; reaching a return is not contract validation. The retained and guarded schedules have different domains and posts, so their counts are not combined.

The actual loop remains unchanged. Its three existing pointer/code-address/length-address assertions remain proof obligations and potential cuts; downstream Valid goals do not discharge an open pointer identity. The initial exported pointer task leaves the converted pointer address independent of the original byte pointer, while the length-read initialization task relates nested shifts to a quantified initialized range. These are retained Typed proof/model or instantiation gaps, not newly asserted production defects. The separate scalar advancement function mirrors `i += count+1; i++` under the actual remaining-length guard and proves conditional arithmetic only. It is not an initialization or whole-parser theorem. Generic unsupported alignment/function-pointer checks and packed pointer warnings are retained verbatim; byte fields and actual body operations must be distinguished from global warnings. No Bytes result or installed-model change is used.

Actual caller/combined and independent selections remain separate. The ordinary Offer body, actual NIC source and endian source are supplied, with current helper contracts and their unresolved domains; neither its timeout nor its stronger helper requirements constitute getter caller closure. Full-Wall native compilation of the ordinary client source fails its existing unused parameters, so this batch makes no native ordinary-Offer execution claim. Finite direct fixture bodies retain sparse fixed headers, readonly storage, PAD/END, malformed lengths, first/later matches and skipped payloads. Runtime source behavior with very large declared lengths and small early-return backing is not an ordinary network-reachability claim.

The first formal fixture includes resolved through Frama-C's implicit current-directory search to the snapshot dhcp_common.c/h. Those bytes and contracts were identical to the initial copied view and were captured; do not rewrite that historical source-path provenance. The first guarded setup exposed the distinction: caller parsing succeeded on the old body while the new direct target failed at unsupported ACSL const pointer spelling. A fresh copy removes only the four unsupported logic qualifiers and uses explicit -iquote selection. The new parsed declaration/definition/private contracts are checked for the guarded clauses and absence of the old whole-range requirements before substantive execution. Native preprocessing and executable-token comparisons remain independently recorded. The pure annotation include is a required companion, so the view patch is not a standalone adopted public-header certificate.

Initial native original/view runs each execute 4,456,933 subtraction-bounded byte-oracle cases plus three extra source observations. The latter use early END/first match at SIZE_MAX and skipped uninitialized payload; they are outside the retained initial specification. Their second output line has no trailing newline because the preserved fixture contains a C backslash-newline splice. This is a reporting detail, not a failed logical oracle. The guarded native fixture separately executes 247 boundary calls per view if its strict build/run succeeds. Raw byte-array/flexible-header representation and the measured GNU C/packed ABI remain limitations; ASan/UBSan do not prove ISO C effective type, pointer provenance, or absence of uninitialized reads in arbitrary code. Source inspection and formal initialization checks remain separate. No huge traversal allocation is fabricated, and these early-return cases do not reproduce the original extreme-offset overflow.

The first negative optimized build fails maybe-uninitialized on the allocated 240-byte prefix, after both positive native variants passed. No runtime controls ran there; the orchestration's expected-command-count assertion then failed after the independent capture had closed. Both failures are retained. A fresh controls-only fixture initializes exactly that existing allocation with calloc(1,240), preserving its size and missing-code boundary; it runs only the four previously unexecuted controls. No production change, positive-native repeat or warning suppression repairs the history. First null-member and heap read faults bind actual source line/hash/function and width/region, with unknown width left unknown. All storage faults are excluded-domain controls, not new remotely reachable defects.

The initial strict fixture checks also exposed eight ACSL-only unused local results. A fresh fixture adds only eight (void)x uses; only affected caller setup checks repeat. Failed guarded setup and all three failed interface readers remain preserved. The first reader misclassified a global inductive declaration adjacent to a bare prototype. A mistaken escaping diagnosis introduced a tab in reader02; reader03 fixed the global-block classification but retained that tab. Reader04 separately retains the global annotation and explicitly constructs the correct backslash. Earlier inaccurate correction explanations are superseded by the exact literal-hex history. Routine preparation/reader corrections do not count as new semantic refinements. False-post and missing-requirement reports remain weak controls if they time out, translate unsuccessfully, omit the named property or discharge an intended violation; native success cannot rehabilitate them.

Every separate setup, proof, native or controls phase captures the source/header/configuration and actual commands, all 751 installed share inputs, resolved tools and 32,376 SDK files before and after. The automatic fixed-15-second baseline has no SDK fingerprint; no retroactive SDK claim is made. Full captures do not mean every host library or Python module was frozen. Substantive limits remain 120 seconds wall, one second per prover and one analyzer/prover job. Nonzero/timeout/empty JSON is diagnostic; only nonempty successful exports with exact unique goal identities and boolean Valid results count as completed schedules. Full seven-column CSV continuations and duplicates, finite From, entry preconditions and body/callee checks remain separate.

The subtraction repair is already indexed in fixes/dhcp-runtime-boundaries-20261228. This batch identifies conservative contract requirements and proof/model limits, not another confirmed executable defect. No shared production source/model/registry was changed. All submitted reviewed, accepted and certified flags remain false; self-review is distinct from coordinator review. Earlier sealed packages and the initial getter seal are preserved byte-for-byte.

## Runtime controls

- controls-01/negative-null-code: excluded reached-code or length storage domain; actual fault attribution separate; first intended site matched=True.
- controls-01/negative-missing-code: excluded reached-code or length storage domain; actual fault attribution separate; first intended site matched=True.
- controls-01/negative-missing-length: excluded reached-code or length storage domain; actual fault attribution separate; first intended site matched=True.
- controls-01/negative-missing-next-code: excluded reached-code or length storage domain; actual fault attribution separate; first intended site matched=True.
- reached-native-01/negative-null-code: excluded reached-code or length storage domain; actual fault attribution separate; first intended site matched=True.
- reached-native-01/negative-missing-code: excluded reached-code or length storage domain; actual fault attribution separate; first intended site matched=True.
- reached-native-01/negative-missing-length: excluded reached-code or length storage domain; actual fault attribution separate; first intended site matched=True.
- reached-native-01/negative-missing-next-code: excluded reached-code or length storage domain; actual fault attribution separate; first intended site matched=True.

## Replay

Use a matching CycloneTCP/sibling source root. Generate a fresh diagnostic profile using run_baseline.py --assets --out. Run primary-fixed/run_getter.py and reached-fixed/run_getter.py with explicit --run, --assets, --out and --phase setup/proof/native; launch.py supplies full SDK capture. The retained failed controls build and separate primary-controls controls phase remain distinct. Never load a historical saved state into a fresh source run. Fixed limits are120s wall/1s prover/par1.

The read-only final-tools/validate_replay.py accepts --baseline, repeated --phase, --assets and a fresh --out. It checks captures, independently reconstructed ordered argv, nonempty successful exports, bool verdicts, exact two/four-field keys, full CSVs and actual native controls without rerunning analysis or tests; genuine solver variance is allowed.

The first31policy/15feature tests ran after substantive captures. Prior task seals and the initial getter seal were rehashed. DHCP NAK is the next reserved independent target.
