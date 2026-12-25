# CoAP token-generation memory effects

[Evidence](coap-token-generation-results.json), [annotation patch](coap-token-generation-annotations.patch).

`coapClientGenerateToken` remains **unproved at 17/18 independent goals**. Its remaining goal is pointer validity for the flexible token array: Typed does not derive that pointer fact from the packed header's readable byte span in the zero-length case. The memory-effect contract, initialization postconditions and other runtime obligations pass subject to that open check. No complete independent certificate is claimed.

The contract retains all sixteen four-bit token lengths, arbitrary state/entropy values and signed running flags. It initializes only the token-length bitfield on input; code, message ID, other header bits and unrelated client fields need not be initialized. Output/state overlaps are allowed, with no separation precondition. Output bounds and postconditions use entry values of the token length and network-context pointer: generating data may overwrite either through legal byte aliases. Positive lengths inherit the existing callee's writable network-context/state/output requirements. Other RTOS configurations remain unresolved.

`netGetRandData` had an unnecessarily strong unconditional writable-context precondition. For no-RTOS calls, zero length reads running and invokes only empty lock operations, so its C/H requirement now uses `valid_read(context)`. Positive length still requires writable context. This expands the accepted domain to read-only zero-length calls. Its fresh independent proof passes **18/18 goals**. No executable implementation changed, and historical source-bound results are not silently recertified.

The actual helper chain is rechecked: **88/88 data-wrapper/helper goals, 118/118 bit-helper goals and 12/12 lock/mutex goals**. The first data run was87/88 because the root prover budget was one second. The prior accepted unfiltered Z3 partition proof took2.67seconds; restoring its existing three-second root setting closes88/88 before Memory filtering. This changes neither assumptions nor the theorem. Empty no-RTOS mutex bodies are checked, with explicit no-RTE exceptions only for those two empty functions.

The symbolic-length caller completes Eva with **236 Valid and eight Unknown properties**, then its49-goal combined WP run reaches the120-second wall timeout without a final JSON certificate. That attempt remains incomplete.

A separate generated caller partitions the complete length domain into all16 fixed call sites, with fresh output arrays and arbitrary36-byte states/uint32 entropy reset at each call. It yields **478 Valid properties, including76 selected assertions, and three Unknown output dependency clauses**. Five From clauses validate. All reached runtime, initialization, frame and caller assertions pass, including read-only client/header/network objects at zero length. Output From clauses in the wrapper and two data callees remain Unknown, so the complete caller contract is not accepted. No old-output dependency was invented to force validation. The maintained replay driver matches the recorded driver's bytes.

ASan/UBSan pass **303,106 actual calls**:151,554 token-wrapper calls and151,552 direct callee comparisons. These cover256 state/entropy patterns, five signed running flags, three context slots, all16 lengths and two packed offsets; all32 state offsets4..35 at zero/one/max≤15 lengths; and outputs overlapping the client network-context pointer. Full byte frames and delegation results are checked. Minimal unwritten header/state fields and fully read-only zero-length inputs pass. These are implementation/memory checks, not a randomness-quality or security-strength claim.

A negative zero-length control proves three real preservation properties and rejects the false assertion that the untouched state becomes initialized. Native caller typing, executable-token/preprocessing checks, frozen-input checks,31 policy tests and15 feature tests pass. No library model or axiom changed; both registry flags remain false.

Replay from CycloneTCP into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/coap-token-generation-selection.json --out FRESH --jobs 2 --prover-jobs 2 --timeout 1 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_coap_token_generation_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_coap_token_generation_partitioned.py --run FRESH --out FRESH_PARTITIONED
python3 proof/frama-c/codebase/verify_coap_token_generation_helpers.py --run FRESH --out FRESH_HELPERS
python3 proof/frama-c/codebase/verify_coap_token_generation_native_contexts.py --run FRESH --out FRESH_TYPES
python3 proof/frama-c/codebase/verify_coap_token_generation_native.py --run FRESH --out FRESH_NATIVE
~~~

The full wrapper remains unresolved; the partitioned check reports its three open dependency clauses. Historical helpers and the changed zero-length callee precondition are explicitly distinguished above.
