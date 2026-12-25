# BSD first ancillary-data header

[Evidence](bsd-first-header-results.json), [annotation patch](bsd-first-header-annotations.patch).

**socketCmsgFirstHdr remains unresolved: 15/17 independent goals and 4/5 supplemental caller goals.** The independent pointer-value guard and exact returned-pointer postcondition remain Unknown. Typed reports an incompatible signed-byte/structure pointer conversion and void-object warnings. The caller retains the pointer-value gap (57 Valid, one Unknown selected property). Region aborts in existing signed-byte string logic without a region. The registry remains unreviewed.

The contract specifies the actual behavior: NULL message or msg_controllen smaller than sizeof(CMSGHDR) returns NULL; otherwise the original msg_control pointer is returned, including NULL. Length is unrestricted size_t. Only the length field needs initialization for a short message; msg_control needs initialization only on the long path. No header-content fields are read or required initialized, and no memory is written. Messages and header storage may be read-only; no separation requirement is introduced.

The previous reached-cast requirement is retained: non-NULL control must point to a readable CMSGHDR. This sufficient typed-storage condition is deliberately documented, not claimed to be the minimal precondition for a pointer conversion. One-past and arbitrary opaque control pointers on the long path are outside this contract. The previous unconditional msg_control initialization requirement was weakened under the actual length guard. All new requirements are caller obligations; no helper function, axiom or executable change is introduced.

All three From clauses and all twelve caller assertions are Valid in Eva. Controls cover NULL, all short lengths with an unwritten pointer, full-width long lengths with NULL and live unwritten header content, exact pointer preservation and actual static-const message/header objects. These context results do not resolve the independent pointer-model warnings.

ASan/UBSan tests pass **589843 calls**. Three size_t partitions cover every uint16 low part with NULL, live and read-only control pointers. Full message/header byte frames are checked for these patterned calls. Additional cases use a NULL message, every short length with an unwritten control field, an unwritten header and an actual read-only message. Finite tests complement the formal attempts; they do not discharge their model gaps.

One strict native caller check, executable-token/preprocessing equality, stable hashes, 31 policy tests and twelve feature tests pass. BSD support is active, with 64-bit size_t and a 16-byte CMSGHDR in the recorded profile. Errno macro-redefinition warnings arise from project/libc headers; this selected helper does not use those macros. Generic unsupported alignment-guard messages remain visible alongside the relevant pointer-model warnings. Installed models and production executable C are unchanged.

Replay from CycloneTCP into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/bsd-first-header-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_bsd_first_header_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_bsd_first_header_dependencies.py --run FRESH --out FRESH_DEPENDENCIES
python3 proof/frama-c/codebase/verify_bsd_first_header_native.py --run FRESH --out FRESH_NATIVE
python3 proof/frama-c/codebase/verify_bsd_first_header_native_contexts.py --run FRESH --out FRESH_NATIVE_CONTEXTS
~~~
