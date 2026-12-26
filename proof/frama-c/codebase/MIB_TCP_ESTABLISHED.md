# MIB established TCP counters

`tcpMibGetTcpCurrEstab` and `mib2GetTcpCurrEstab` pass **46/46 and60/60 independent goals**, including44 runtime checks in total. **Typed-model union warnings remain**, so neither is marked generally proved. Region aborts while translating existing string logic and produces no proof report. Production sources remain unchanged.

The enabled profile has both MIB families, TCP,16 socket slots,64-bit size_t and32-bit counter fields. The actual private default-context getter is inlined through native-equivalent amalgamations. The baseline closes13/25 and15/31. The contracts establish termination, NO_ERROR, initialized output, count at most16 and a bounded write frame; they do not assert an exact entry-state count when output aliases mutate scanned fields.

Requirements cover the fields read, with conditional state/address-length initialization. Output overlap with controlling fields is retained, and its possible effect is included in downstream read requirements. Output must be separate from the private default-context pointer object itself. No whole-context validity or blanket separation from the socket table is imposed. Null/unused descriptor, OID and length parameters remain allowed; read-only input contexts and inactive sockets with unwritten state fields are exercised.

The first precise conditional dependency sets remained Unknown. The final clauses conservatively include every scanned field while retaining the same conditional input requirements. All12 dependency rows validate across six callers. Their **30/30 supplemental goals**,226 call preconditions and22 genuine assertions pass; raw statuses are554Valid,24Dead and six deliberately false assertions. This is bounded caller coverage, separate from the general source proof and its unresolved model warning.

**281,092 ASan/UBSan calls** pass using original counter/getter bodies: all65536 established masks with both counted states, the MIB2 address-length filter, fullwidth field edges, packed offsets0/1/3,512 outputs overlapping scanned fields, read-only and partial contexts, and complete byte frames. Known-mask controls check exact ordinary counts; an allocation clone follows sequential mutations for alias controls. These finite checks do not resolve the union-model warning.

An earlier companion attempt changed `lib-entry` after Eva. That caused Eva to recompute with a large synthesized private-global context, rather than merely changing WP initialization. Three callers completed; the run was stopped during the fourth and the remaining two were not started. Logs and cancellation metadata remain intact. The final six callers keep the original `no-lib-entry` context throughout.

Twelve strict native caller checks, two false-postcondition controls,31 policy and15 feature tests pass. Token/native equivalence and parsed-body audits confirm annotation-only views and actual getter inlining. [Evidence](mib-tcp-established-results.json) preserves failures, warnings and hashes. The [candidate/replay patch](mib-tcp-established-proof.patch) is not applied; contracts reference private state visible only in the proof amalgamation and are not standalone header annotations.

Replay from `CycloneTCP` into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_mib_tcp_established.py --run proof/frama-c/codebase/out-net-mac-third --out FRESH_PROOF
python3 proof/frama-c/codebase/verify_mib_tcp_established_context.py --run proof/frama-c/codebase/out-net-mac-third --proof-run FRESH_PROOF --out FRESH_CONTEXTS
python3 proof/frama-c/codebase/verify_mib_tcp_established_native.py --run proof/frama-c/codebase/out-net-mac-third --proof-run FRESH_PROOF --out FRESH_NATIVE
~~~
