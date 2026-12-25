# NetBIOS name encoder

[Evidence](nbns-name-encode-results.json), [annotation patch](nbns-name-encode-annotations.patch).

**nbnsEncodeName remains unproved.** An ordinary independent portfolio completes **170/183 goals**, including67 runtime/initialization checks. The primary strategy hits its120-second wall limit without a complete report. Thirteen ordinary goals remain open: output initialization/letter bounds, wildcard/empty-name guarantees, six loop preservation/establishment properties, and validity of the literal passed to strcmp. No executable C or model was changed.

The contract requires a valid input string and34 writable output bytes. Strings shorter than15 characters require disjoint input/output; longer strings allow overlap except the initial output byte on the original terminator. This is an explicit sufficient domain, not all safe alias configurations. It admits long-name self-aliasing. Guarantees cover the34-byte length, initialized output, label/suffix/terminator envelope, encoded-letter bounds, wildcard encoding and empty-name padding. Arbitrary names are truncated to15 characters and uppercased through the existing unsigned-byte cast before toupper. The external strcmp/toupper specifications remain assumptions; native validation uses the default C locale.

A crucial isolated model control adds an intentionally false unchanged-first-source-byte postcondition. **Typed proves it1/1**, but a native call within the contract changes that byte from97 to32 when source and destination alias. The first encoded pair is consequently CA (the overwritten space), not the original character. Printed Typed obligations use distinct signed/unsigned character memories. This refutes interpreting its green goals as a proof over all permitted character aliases. The false property is never adopted. There is no claim of an implementation defect merely because overlapping output changes its source.

Before annotations, Eva reaches every statement and reports82 Valid and2 Unknown selected properties; all generated runtime checks validate. Annotated ordinary Eva crashes internally in builtins_string.ml while operational-input analysis evaluates a string-length annotation. Removing From does not avoid it. Kernel loop unfolding16, with residual loops retained, completes the same analysis. Integer-set precision256 preserves all255 nonzero byte values in the overlap caller and removes spurious caller-precondition Unknowns. Final Eva/From has **355 Valid,96 Dead and5 Unknown** selected properties. All nine caller assertions and all active preconditions validate; no stopping propagation is observed. Three string-specific postconditions and both From clauses remain Unknown. Dead residual cases are not counted as successes. Supplemental WP schedules nine goals but times out before exporting a complete report, so context acceptance remains false.

ASan/UBSan pass **907,402 native calls**, plus the1-call model counterexample. Tests use exact input allocations of lengths0..64 at three destination offsets, every nonzero byte at every name position through15, and source/destination offsets0..32 at lengths15,16,31, excluding the overwritten-terminator case. A separate division-based nibble oracle preserves actual sequential overlap effects; complete arena/output byte comparisons validate frames. Fresh wildcard/empty outputs are checked separately. A negative proof control validates the genuine wildcard result and rejects a deliberately false first-byte assertion; active preconditions are Valid and unreachable branches are recorded Dead.

Native caller type checking, native preprocessing equality, executable token equality, frozen input checks,31 policy tests and14 feature tests pass. The initial runner failure from an omitted empty context-units list, two Eva crashes, primary/context timeouts, complete diagnostic report and all controls are retained. The registry entry remains unreviewed. Final driver-only changes adopt the checked precision settings; source/model hashes match the diagnostic evidence and do not recertify earlier investigations in this translation unit.

Replay from CycloneTCP into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/nbns-name-encode-selection.json --out FRESH --jobs 2 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_nbns_name_encode_independent.py --run FRESH --out FRESH_INDEPENDENT
python3 proof/frama-c/codebase/verify_nbns_name_encode_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_nbns_name_encode_dependencies.py --run FRESH --out FRESH_DEPENDENCIES
python3 proof/frama-c/codebase/verify_nbns_name_encode_native.py --run FRESH --out FRESH_NATIVE
python3 proof/frama-c/codebase/verify_nbns_name_encode_native_contexts.py --run FRESH --out FRESH_NATIVE_CONTEXTS
~~~
