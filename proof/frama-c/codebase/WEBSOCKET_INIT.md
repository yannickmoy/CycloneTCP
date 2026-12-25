# WebSocket global initialization

[Evidence](websocket-init-results.json), [annotation patch](websocket-init-annotations.patch).

**webSocketInit remains unproved at5/9 independent goals.** Both the main run and a fresh run without tactics leave the initialized-byte postcondition, zero-byte postcondition, byte frame and memset destination validity open. Typed reports structure-to-byte mapping warnings. Region aborts in existing string logic with “Attempt to load int without region”; no alternate model was adopted.

The contract has no preconditions. It specifies NO_ERROR, all bytes of the actual global table initialized and zero (including padding), and no writes outside that table. The separate random callback is preserved by the frame. It makes no claim that zero bytes form usable semantic states for every pointer or protocol field. A late proof declaration supplies the real global table's extern declaration after WebSocket is complete; its full contract duplicates the definition. The ordinary header retains the termination/exit subset. Executable C is unchanged.

WebSocket and TLS are enabled, with four slots and10,496 native table bytes. The actual-body caller makes three calls from initial global storage, arbitrary constant byte patterns, and the already cleared table. All12 caller assertions,25 selected combined properties,4 supplemental goals and both target From clauses pass. The callback is tested asNULL and a function symbol which is never called. A negative caller rejects the false claim that initialization clears that callback, while all12 genuine assertions pass. These stated-context checks retain the memory-model limitations and are not an unrestricted certificate.

ASan/UBSan pass3,073 actual initializer calls: initial global state, every256 constant and patterned byte seeds, three callback choices and repeated calls. Byte-by-byte checks include padding; the callback remains unchanged and is never invoked. Native compilation disables builtin memset substitution. Strict caller types, token/preprocessing equality, frozen input checks,31 policy tests and14 feature tests pass. The reviewed flag remains false.

A separate trust diagnostic found a **false memset value contract shared by the installed and local library models**: the axiomatic predicate equates signed-char destination bytes to integer c without the actual byte conversion. Both models prove value==255 after memset(&value,255,1), and value==256 for256, on the pinned signed-char profile. Those equalities are false in native execution: the values are-1 and0. Subsequent false assertions in those same functions are discharged after the preceding false equality is assumed. Fresh isolated direct-false assertions do not prove; neither does a false nonzero-after-zero assertion. The positive arbitrary signed-char fill assertion does prove. This demonstrates a false external function contract outside the representable char range, not a proof that every unrelated logical goal is automatically derivable.

An independent native conversion check passes1,029 calls spanning-512..512, INT_MIN/MAX and the two explicit counterexamples. The production initializer always fills with zero. Its maintained caller covers all256 byte patterns using signed-char fill values, for which the stated equality matches native conversion. No installed or local library model changed, and no blanket reclassification of historical results is made. The memset implementation and generated termination/exit defaults remain explicit library assumptions.

Replay from CycloneTCP into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/websocket-init-selection.json --out FRESH --jobs 2 --prover-jobs 2 --timeout 1 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
~~~

Companions: verify_websocket_init_{context,dependencies,native,native_contexts}.py with --run FRESH --out FRESH_MODE. Exact independent, Region, negative and model diagnostic commands and drivers are preserved under out-websocket-init-next.
