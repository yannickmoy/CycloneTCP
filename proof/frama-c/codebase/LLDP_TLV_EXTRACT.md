# LLDP TLV extraction

[Evidence](lldp-tlv-extract-results.json), [annotation patch](lldp-tlv-extract-annotations.patch).

**Both functions remain unproved and unregistered.** Fresh complete independent replay gives lldpGetFirstTlv23/23 goals (1 runtime check) and lldpGetNextTlv59/71 (41/48 runtime checks). The wrapper depends on the unresolved actual Next body. Combined callers remain26/30 and21/25, with182 and166 selected Valid properties and4Unknown each. All12 target From clauses validate. Native ASan/UBSan checks pass **2,031,624 actual calls**.

The original candidate incorrectly promised whole-structure output initialization. Its padding is not written, so Eva rejected the postcondition on the first call and marked later calls unreachable. Contracts now promise initialization of the four named TLV fields. They require only length metadata and the two header bytes actually read, never payload initialization. First overwrites the cursor before reading it; its old cursor need not be initialized. Next preserves its cursor on errors, allows read-only objects on those paths, and retains EOF cursors beyond the packet, includingSIZE_MAX. Existing packet/output separation and packet-length capacity bound are retained. The bound prevents the position-plus-header overflow reachable outside this contract; no claim is made for oversized advertised PDU lengths.

Status, type, nine-bit length, returned pointer, cursor advance and error zeroing follow the actual order of checks. A type-zero header with an excessive length returns INVALID_SYNTAX before the end marker check; a fitting type-zero header may have a nonzero length and returns END_OF_STREAM. Nonzero types with zero length succeed and may return a one-past buffer pointer. Payload bytes are readable within the bounded PDU on success but need not be initialized. Only cursor and named output fields are in the write frame. No executable C, installed model or proof axiom changed.

Typed hides the byte-buffer-to-packed-header cast definition. The printed obligations retain an unconstrained header pointer, leaving wire-value, field initialization/access, promoted shift, payload/frame and conditional cursor-writability goals open. Region aborts in an existing signed-byte string axiom. The known-untrusted Bytes model is not substituted. The first broad SMT strategy run hit its wall limit. The second completes at59/71, matching a fresh complete source replay without that strategy; both retain the entire goal schedule. Failed/time-limited logs are preserved separately.

The output-position From clauses initially omitted the control dependencies of a second store on the success path. Adding indirect header/length/cursor controls validates both; this changes no precondition, postcondition or executable statement. Other ten clauses already validated. Callers cover arbitrary two-byte headers at separate lengths0..6, fresh output, uninitialized payload and First cursor, plus readonly Next EOF atSIZE_MAX. All28/29 caller assertions validate after combined WP, while four selected function obligations remain open per context. These bounded callers do not replace the universal proof.

The native arithmetic oracle uses division/remainder to decode every65536header value at offsets0,1,7 and empty/truncated/exact/extra/capacity lengths. First is called with an arbitrary stale cursor; additional controls use read-only Next errors, uninitialized payload and First cursor, and a zero-length payload at the buffer end. Patterned calls check complete input/output frames including unchanged padding, without promoting that finite observation to a padding-initialization guarantee. The profile's capacity is500; an initial>=520layout assertion failed before compilation and was corrected, with lengths clamped to the admitted capacity. ASan/UBSan do not themselves detect uninitialized reads; Eva supplies those checks.

Fresh positive/negative controls validate genuine decoding and reject an incorrect type with every call precondition Valid. An initial control-checking script expected names in CSV properties and the wrong status spelling; its raw successful analysis and checker failure are retained. Strict native caller typing, preprocessing/token equivalence, frozen input checks,31 policy tests and14 feature tests pass. Ordinary lldp_tlv.h declares LldpDataUnit while incomplete, so exact field-bearing declarations live in a late proof header after lldp.h completes the type; source and declaration contracts are checked equal.

Replay from CycloneTCP into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/lldp-tlv-extract-selection.json --out FRESH --jobs 2 --prover-jobs 2 --timeout 1 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_lldp_tlv_extract_independent.py --run FRESH --out FRESH_INDEPENDENT
python3 proof/frama-c/codebase/verify_lldp_tlv_extract_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_lldp_tlv_extract_dependencies.py --run FRESH --out FRESH_DEPENDENCIES
python3 proof/frama-c/codebase/verify_lldp_tlv_extract_native.py --run FRESH --out FRESH_NATIVE
python3 proof/frama-c/codebase/verify_lldp_tlv_extract_native_contexts.py --run FRESH --out FRESH_NATIVE_CONTEXTS
~~~

Formal nonzero exits and unresolved goals are expected; do not mark either target reviewed.
