# DHCPv6 Server Identifier byte comparison — qualified investigation

Reviewed/accepted/certified: **false**. This package investigates functional length checks, byte equality, memory, frames, dependencies and termination. It makes no authentication, DUID-decoding or cryptographic claim.

The actual target reads the option's network-order length and the stored server length. Mismatched lengths return FALSE without reading either byte array. Matched lengths call actual `memcmp`, including zero. The option code, interface, state, callbacks and other context fields are not read by this target.

The candidate requires readable initialized length fields, then guards byte validity/initialization and the declared130-byte capacity by length equality. It requires no payload initialization for a mismatch or zero length, no whole-context initialization, no writable context, and no blanket separation. Mismatch permits stored lengths above130, including SIZE_MAX. The field-only domain does not by itself settle all C pointer provenance/object-layout obligations; those proof gaps remain explicit.

## Proof and model evidence

6 stable inner/SDK captures; each full capture contains 751 installed files and 32,376 SDK files. The original 15-second diagnostic baseline has no SDK fingerprint. There are 37 completed nonempty WP exports and 0 incomplete attempts, 18/18 Eva completions, 120 actual argv, and 55 literal seven-column CSVs/97929 rows. Individual goal identities and behavior/function/property keys remain in the result. Solver success is separate from target/helper/caller scope and warning qualifications.

| Phase / schedule | Valid / exported |
|---|---|
| proof-01/target-original | 8/17 |
| proof-01/target-scoped | 38/47 |
| proof-01/target-inline | 48/57 |
| proof-01/endian | 4/4 |
| proof-01/getter-status | 20/32 |
| proof-01/false-target | 38/50 |
| proof-01/missing | 29/38 |
| proof-01/proofDifferent-modular | 14/14 |
| proof-01/proofZero-modular | 14/14 |
| proof-01/proofEqual-modular | 17/23 |
| proof-01/proofUnequal-modular | 17/23 |
| proof-01/proofReplyLength-modular | 12/18 |
| proof-01/proofReplyBytes-modular | 14/20 |
| proof-01/proofDifferent-combined | 23/23 |
| proof-01/proofZero-combined | 23/26 |
| proof-01/proofEqual-combined | 23/30 |
| proof-01/proofUnequal-combined | 23/30 |
| proof-01/proofReplyLength-combined | 32/36 |
| proof-01/proofReplyBytes-combined | 34/41 |
| bounded-proof-01/target-scoped | 40/47 |
| bounded-proof-01/target-inline | 50/57 |
| bounded-proof-01/guard-value | 7/8 |
| bounded-proof-01/guard-false | 5/6 |
| bounded-proof-01/false-target | 40/50 |
| bounded-proof-01/missing | 29/38 |
| bounded-proof-01/proofDifferent-modular | 14/14 |
| bounded-proof-01/proofZero-modular | 14/14 |
| bounded-proof-01/proofEqual-modular | 17/23 |
| bounded-proof-01/proofUnequal-modular | 17/23 |
| bounded-proof-01/proofReplyLength-modular | 12/18 |
| bounded-proof-01/proofReplyBytes-modular | 14/20 |
| bounded-proof-01/proofDifferent-combined | 23/23 |
| bounded-proof-01/proofZero-combined | 24/26 |
| bounded-proof-01/proofEqual-combined | 24/30 |
| bounded-proof-01/proofUnequal-combined | 24/30 |
| bounded-proof-01/proofReplyLength-combined | 32/36 |
| bounded-proof-01/proofReplyBytes-combined | 35/41 |

The initial arithmetic endian guard and the actual-helper inline schedule remain separate. Any refined exact-endian-expression candidate and its independently attempted arithmetic-equivalence/false controls are recorded in the domain map. The initial target has 38/47 exported goals Valid, and the refined target has 40/47; inline results are 48/57 and 50/57. Seven pointer, memcmp validity/initialization and comparison-post obligations remain open. The independent guard-value schedule is 7/8 with its arithmetic post open; the false-guard schedule is 5/6 with its false post open. Thus the actual-helper-aligned domain is not certified equivalent to the original arithmetic guard. A new expression is not an assumed equivalence lemma. The full uint16 native enumeration is platform evidence, not a transfer of an unproved library or memory-model theorem.

Actual swap16/32, GetOption/GetStatusCode and the complete ParseReply body are retained. The copied volatile clock body/global is unchanged and supplies no equality or initialization bridge. Existing helper/header/merged-contract assumptions remain source-bound; no earlier partial proof becomes an accepted provider. Console automatic Terminating/Unreachable categories are not additional exported goal identities.

The consumed C11 `memcmp` specification requires `object_pointer` even at zero length and initialized character ranges, with an installed logical byte-equality axiom. Its generated exit/termination assumptions, unsigned-to-signed casts, packed pointer checks and any Typed union warnings remain visible in complete multiline warning blocks. Successful native checks do not discharge those obligations. The impossible result2 control checks the function's boolean result, not general model soundness. Missing-requirement fixtures can violate coupled clauses and do not establish minimal necessity.

## Native and actual caller scope

Each successful native view observed 158,054 target entries, 1,040 actual ParseReply returns, 65,536 direct endian cases and 540,738 checks, independently validated from raw outputs. The initial phase tests original and candidate views; the refinement tests the candidate only. Direct mismatches enumerate every16-bit network length against length+1 and SIZE_MAX using header-only options. Equality/mismatch cases cover lengths0..130, three byte patterns and every differing byte position. Four readonly-context/option cases check actual return and byte frames. There is no successful replacement for libc comparison or an endian helper.

The real ParseReply fixtures reach this target in REQUEST, RENEW, RELEASE and DECLINE, checking length and byte mismatch returns for option lengths1..130. Context, packet and unused interface frames distinguish writes. Native frames initialize full objects to known patterns; formal fixtures initialize only reached fields. Modular caller proofs remain conditional on the candidate and library assumptions; combined contexts and ordinary target reachability are separately reported.

Candidate-only controls preserve actual NULL/short-header/payload failures. The short-header load begins at offset2 while the reported first invalid byte is offset3 of a3-byte allocation. A short payload fault in the libc interceptor is distinguished from the target's calling statement, with source hashes/lines and actual widths/regions. A valid mismatch with a deliberately false TRUE assertion is a functional control. A matching Reply reaches an explicit aborting parse callback, which proves neither callback preservation nor full parser completion. The matched131-byte observation remains outside the declared array/candidate, even if the whole allocation contains those bytes. It is not a sanitizer safety result or established public-caller defect.

## Provenance and replay

Complete selected C/H files, original body spans, exact new declaration/definition/private contracts and inherited helper differences are archived. Native target-entry instrumentation is disclosed; removing exactly that observer restores the actual body byte identity. Strict native fixture/caller/unit/backend syntax, preprocessing, consumed headers, layout, symbol rows and libc linkage are checked. Whole original source and installed models remain unchanged.

First 31 policy and 15 feature tests run only after proof/native captures close. All 23 prior packages remain immutable. The earlier relay Stop repair is unrelated and remains pending serialized main integration. No new confirmed production defect is asserted here. The first recorded initial validator failed with unchanged inputs because a control-literal variable shadowed the command table. Fresh recorded reader02 uses a localvariable rename and passes; neither proof nor native was repeated. An earlier unexecuted reader draft syntax error and its narrow correction are retained as preparation history. Failed or missing attempts and original tool versions remain preserved.

Portable source drivers accept fresh `--run/--assets/--out/--phase`; the read-only validator accepts explicit fresh baseline, phase and SDK paths and allows genuine solver-result variance. Fixed substantive limits remain 120 seconds wall, 1 second per prover, one analyzer/prover. Read the exact result/domain map for unresolved goals and refinement scope; no helper/frame/result initialization is silently assumed.
