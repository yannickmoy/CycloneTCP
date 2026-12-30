# UDP initialization handoff

Measured noRTOS C-only nonNULL/object-pointer/writable callback-table storage domain. Return NO_ERROR and table byte initialization/zero/frame obligations; no typed callback-null guarantee. Original whole-context contract and public H remain distinct. Standard memset model, generated default termination/exits and actual noRTOS/registration/caller gaps retained. No public API or libc-body closure.

Reviewed, accepted and certified are false. Zero substantive refinements; no production executable/model changes.

Result `/home/moy/framac_parallel_repaired_20261228_082231/worker-sntp/result-udp-init.json` SHA256 `07101180e6a7fa17eb38ca86627d1d5f2bd28974678c586a26d677eafe4f2cb3`.
Annotation patch `/home/moy/framac_parallel_repaired_20261228_082231/worker-sntp/candidate-udp-init.patch` SHA256 `7ee89d8f4d4f15a471cf4cbb01487265a1c74b668722faaa6d7daff31f4e36e8`.

| Schedule | Completed | Valid / goals | RTE valid / goals |
|---|---:|---:|---:|
| pilot/wp-target-original | True | 6 / 10 | 1 / 1 |
| pilot/wp-target-scoped | True | 6 / 10 | 1 / 1 |
| pilot/wp-target-false | True | 6 / 11 | 1 / 1 |
| pilot/wp-target-missing_valid | True | 5 / 10 | 0 / 1 |
| pilot/wp-target-frame_false | True | 6 / 10 | 1 / 1 |
| pilot/wp-target-scoped-result | True | 1 / 1 | 0 / 0 |
| pilot/wp-target-scoped-ensures | True | 1 / 3 | 0 / 0 |
| pilot/wp-target-scoped-assigns | True | 2 / 3 | 0 / 0 |
| pilot/wp-target-scoped-requires | True | 0 / 1 | 0 / 0 |
| pilot/wp-target-scoped-runtime | True | 1 / 1 | 1 / 1 |
| pilot/wp-caller-netInit | False | 0 / 0 | 0 / 0 |
| pilot/wp-caller-netInit-requirements | True | 1 / 6 | 0 / 0 |
| pilot/wp-caller-udpRegisterRxCallback | True | 70 / 71 | 21 / 22 |
| pilot/wp-caller-udpRegisterRxCallback-requirements | False | 0 / 0 | 0 / 0 |
| pilot/wp-helper-osCreateMutex | False | 0 / 0 | 0 / 0 |
| pilot/wp-helper-osCreateEvent | True | 0 / 1 | 0 / 1 |
| pilot/wp-helper-osGetSystemTime | True | 1 / 1 | 1 / 1 |
| pilot/wp-fixture-bytes | True | 22 / 25 | 0 / 0 |
| pilot/wp-fixture-pointer-observation | True | 5 / 7 | 0 / 1 |
| pilot/wp-fixture-consumer | True | 9 / 13 | 0 / 0 |
| pilot/wp-fixture-early-callers | True | 0 / 6 | 0 / 0 |
| combined/unwritten-target | True | 2 / 2 | 0 / 0 |
| combined/unwritten-caller | True | 2 / 2 | 0 / 0 |
| combined/neighbor-target | True | 2 / 2 | 0 / 0 |
| combined/neighbor-caller | True | 2 / 2 | 0 / 0 |
| combined/pointerObservation-target | True | 2 / 2 | 0 / 0 |
| combined/pointerObservation-caller | True | 2 / 2 | 0 / 0 |
| combined/registerConsumer-target | True | 2 / 2 | 0 / 0 |
| combined/registerConsumer-caller | True | 2 / 2 | 0 / 0 |
| combined_failed/unwritten-target | False | 0 / 0 | 0 / 0 |
| combined_failed/unwritten-caller | False | 0 / 0 | 0 / 0 |
| combined_failed/neighbor-target | False | 0 / 0 | 0 / 0 |
| combined_failed/neighbor-caller | False | 0 / 0 | 0 / 0 |
| combined_failed/pointerObservation-target | False | 0 / 0 | 0 / 0 |
| combined_failed/pointerObservation-caller | False | 0 / 0 | 0 / 0 |
| combined_failed/registerConsumer-target | False | 0 / 0 | 0 / 0 |
| combined_failed/registerConsumer-caller | False | 0 / 0 | 0 / 0 |

Schedules overlap. Independent/combined/failed-export, helper/caller/control, finite From and native scopes cannot be summed into a certificate. Missing/failed/empty exports remain nonpositive.

Captured policy31/feature15 passed. Sealed 1581 assets / 883 raw files / 21 input manifests / 29 reports; 29695 prior hashes verified.

Final replay/publication plan is in tmp/udp-init/PUBLICATION_PLAN.json; use explicit phase/setup/baseline paths for a fresh read-only validator, never historical solver substitution.

This is an unresolved, source-bound investigation of core/udp.c:udpInit:1. Reviewed, accepted and certified are false. No production executable, public header, helper specification or installed model was changed. No substantive contract refinement was attempted; preparation syntax corrections and one combined-output-directory correction are retained separately.

The original body unconditionally zeroes only udpCallbackTable with osMemset and returns NO_ERROR. The original C contract requires the entire NetContext writable. The private C-only candidate instead requires nonNULL/object-pointer context and writable storage for all20 callback entries. It imposes no previous initialization or separation. Its effects are byte initialization/zeroing and a byte-table frame; it does not assert typed NULL callback pointers. Public udp.h remains byte-identical with its original termination/exit clauses. Partial-storage member-address formation/provenance and Typed byte/structure conversion remain open; the proposed domain is not a public API theorem.

Measured profile: noRTOS, UDP/IPv4/IPv6/TCP and mDNS client enabled, mDNS responder disabled, UDP trace0,20 callback entries, captured64-bit little-endian compiler. Source includes actual udp.c/net.c/noRTOS C bodies for formal analysis. Generated interface callee-contracts.c and two strategy units are exactly enumerated in each profile's omitted_units; no silent successful providers. All original helper contracts and loops are unchanged. Whole-net.c task-callback conversion warning at netStart428 is not a reached udpInit or early netInit callback.

Formal osMemset maps to the captured standard libc memset declaration/model, not a C implementation. The parsed supplementary -print-libc view binds its actual valid_or_empty/frame/initialization/result clauses. Its header lacks explicit exits/terminates; WP logs generated defaults. Raw library exit false is Unknown, generated termination true is Valid by Populated status, and other extern clauses are considered valid. Target termination/exit proofs remain conditioned on those model/default semantics. No independent libc-body or byte-to-typed-pointer guarantee is claimed.

Full original and scoped independent WP each6/10, RTE1/1. Four scoped obligations remain open: initialized_bytes, zero_bytes, normal byte frame, and memset valid_s. Typed incompatible UdpRxCallbackEntry-to-byte-pointer warnings and unsupported alignment/function-pointer RTE checks are retained. The selected result1/1, posts1/3, frame2/3, call0/1 and pointer-RTE1/1 overlap full results; none closes the four open obligations. Missing-valid5/10 and false-frame6/10 do not establish completeness. The false-post goal remains unproved. No aggregation of overlapping schedules is a certificate.

All22 original/scoped/negative Eva stages completed. Concrete unwritten contexts preserve unrelated fields as UNINITIALIZED while table bytes become0. Finite frame/From/posts and the pointer-null assertion are model observations. Assertions are actual 'user assertion' rows bound to exact fixture source/line/hash; all seven fields, literal continuations, duplicates and statuses remain preserved. A source-bound false post has an Invalid alarm and its own non-bottom NO_ERROR target exit; the enclosing caller becomes nonterminating after that false post. This is a finite effective false-post control, not universal safety. Removed-writability short/readonly contexts retain Invalid-or-unreachable memset valid_s and Dead target effects; short-array alignment is Unknown. False-frame Eva is Unknown, not Invalid. All controls retain raw categories without relabeling Unknown/Dead as success.

Ordinary caller netInit caches/clears/rereads its settings/context, clocks, mutex/event and interface/socket/routing helpers before udpInit. Context/settings aliases, helper success, lifecycle, initialized typed pointers and later protocol calls remain unresolved. Its full WP hit90s/noJSON; selected requirements1/6 and early-caller fixture0/6 remain separate. The two early netInit Eva entries do not reach udpInit. Actual udpRegisterRxCallback70/71, one empty selected-requirement export, osCreateMutex empty, osCreateEvent0/1 and clock1/1RTE1/1 are separate helper/consumer evidence. Constructed registration after init does not establish an ordinary caller proof; byte-zeroing does not become an assumed typed-pointer bridge.

Combined01's eight fresh source Eva→WP invocations failed exit125 before nested Eva CSV output, with zero scheduled WP and no report. All raw logs/captures are preserved. Combined02 changes only output-directory creation, repeats no successful WP schedule, and loads no saved state. Combined02 exported exactly2/2 termination/exit goals in each of eight contexts, all zeroRTE. Those Eva-filtered default/library-qualified globals do not export byte/frame/typed-pointer closure. It cannot replace independent byte/frame/call obligations or prove general caller safety.

Native original/scoped plain/sanitized runs use actual udpInit, udpRegisterRxCallback and noRTOS bodies, strict builds with no warning allowance, twelve actual GCC-M sets before/after, and equal executable tokens/preprocessing. NetInit/general UDP receive/process bodies are absent from linked binaries. No delegation wrapper, excluded backend or successful provider is installed. A fixture-supplied exact-type callback is only stored on positive paths; its abort-only body has a direct negative control. Formal unused empty callback and native abort-only callback fixtures are distinct, both explicit.

The four native outputs each observed512byte-pattern/repeated-init cases, one unwritten allocation, one readonly-non-table mapping and two actual registration operations. Captured ABI geometry is table offset18056, table640bytes, wholecontext20432bytes. Readonly-non-table behavior is outside the original whole-context-writability contract; it supports a finite proposed field-storage observation, not portable effective-type/provenance or typed NULL representation theorems. Actual libc/compiler/ASan bindings and observed symbol maps are not exhaustive runtime identity.

Fourteen negative native runs calibrate NULL, one-byte, one-byte-short table, readonly, freed storage, a false-byte-preservation assertion and direct callback abort. NULL is a UBSan member diagnostic without width. One-byte storage yields ASan WRITE640/wild-pointer classification without an allocation-region base. The one-byte-short bulk write reports the first invalid byte at offset18695; its requested source/ABI interval is [18056,18696), not [reported-address,reported-address+640). Readonly storage is libc WRITE SEGV with no reported width. Freedcontext reports WRITE640 at offset18056 inside20432freedbytes. First fault is actual libc/interceptor; later owned udpInit source frames and exact fixture lines are bound separately. These invalid-storage/lifetime observations are outside both initializer storage domains, not ordinary-caller or network reachability findings.

No new confirmed production defect is reported. Broad helper/model/caller and partial-storage/typed-pointer guarantees remain unresolved. Source, annotations, config, actual consumed system headers, installed751share files and resolved8tools are captured before/after. Actual-M coverage is not an exhaustive SDK/runtime freeze. Diagnostic baseline15s timeout is not a certificate and no baseline saved state is loaded by substantive drivers.

Retained preparation history includes range-token/false-frame annotation parse failures, optional-header driver correction, default-printer omission of memset and supplementary print-libc correction, and an uncaptured failed auxiliary boundary reader with its exact provenance qualification. Additive prior UpdateEvents portability/assertion-extraction supplements preserve all old seals; no retroactive proof or capture claim. Read-only validator accepts explicit phase/plan/setup/baseline paths and optional path-map, checks exact inputs/goal identities/argv/full raw properties, and permits fresh solver verdict/export differences without substituting historical outputs.
