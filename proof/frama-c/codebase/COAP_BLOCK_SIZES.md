# CoAP transmit and receive block-size setters

[Evidence](coap-block-sizes-results.json), [annotation patch](coap-block-sizes-annotations.patch), [caller replay](verify_coap_block_sizes_context.py), [actual-body configuration matrix](verify_coap_block_sizes_matrix.py), [native boundaries](verify_coap_block_sizes_profiles.py).

`coapClientSetTxBlockSize` and `coapClientSetRxBlockSize` each pass **70/70 independent modular WP goals** in the default 1152-byte message profile and are registered as proved. The selected field is initialized and stores the exact requested-size mapping, limited by the compiled maximum. NULL requests return ERROR_INVALID_PARAMETER. Every unsigned 32-bit size is retained: exact 16, 32, 64, 128, 256 and 512 select their corresponding exponents; all other values, including zero and unsupported sizes, initially select 1024 before clamping. This is the actual body behavior, not rejection or rounding of unsupported inputs.

A successful call requires valid request storage and an initialized valid parent-context pointer, needed for the mutex address. The old selected field, other request fields, message bytes and mutex storage need not be initialized. No request/parent separation is imposed. Contracts match at declarations and definitions. The existing maximum-size helper contract now gives its exact compile-time result; it and the two actual empty no-RTOS mutex helpers pass **5/5 closure goals**, without being counted as new meaningful functions.

The default caller runs have **58 Valid body properties and 78 Valid caller requirements**, plus two unreachable clamp-store guards that are excluded from positive evidence. Full replay passes **24/24 supplemental goals**, **234 Valid selected properties** and all **50 controls**; ten equalities initially Unknown to Eva are closed by WP. All **six From clauses** validate. The first dependency attempt used a direct dependency for the input-size selector; the corrected clause expresses its actual indirect control dependency. Native preprocessing and both native caller type checks pass.

Smaller buffers exercise the clamp path that is unreachable at maximum capacity. The initial modular 16-byte run reaches 69/70 per setter: the remaining postcondition concerns initialization after storing a helper's return value. The actual-helper replay closes this gap without changing executable C, weakening the postcondition or assuming statement contracts. An annotation-only view removes the helper's verified, precondition-free contract solely for inlining; parsed output and native preprocessing are checked.

At capacities **16, 36, 68, 132, 260, 516 and 1028**, both actual setters pass **160/160 goals per configuration**, totaling **1120/1120**. These are repeated configurations of the same two functions. Their fourteen caller replays pass **162/162 supplemental goals**, all **350 controls**, **42 From clauses** and **1592 Valid selected properties**. Four dead rows—the second helper return and clamp store in each maximum-capacity caller—are explicitly excluded from positive evidence. All guards on live clamping paths validate in the smaller configurations. The first matrix acceptance check correctly stopped when it encountered the additional dead helper-return guard; its successful proof artifacts are retained and the final replay records both excluded guards explicitly.

Native GCC/UBSan controls pass at **16 buffer-size boundaries**, including immediately below and at the thresholds, for **1536 successful calls and 768 NULL calls**. They cover both directions, standalone/parent-embedded requests, full-width endpoints, unsupported sizes and preservation of the other direction/state/parent metadata. The minimum-capacity fallback remains a 16-byte block even for message buffers of size 16–19; this checkpoint describes the setter and does not claim that a header plus such a payload fits those buffers.

All accepted inputs stayed unchanged. The 29 policy tests and nine feature tests pass. No executable C or installed model changed. The scope is the recorded enabled CoAP/block features, x86_64 layout, seven explicit alternate capacities and actual no-RTOS backend; other configurations and RTOS effects are not certified. The original modular small-buffer initialization gap remains documented alongside the complete actual-body result.

Replay from the CycloneTCP root into fresh directories:

```sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/coap-block-sizes-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_coap_block_sizes_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_coap_block_sizes_dependencies.py --run FRESH --out FRESH_DEPENDENCIES
python3 proof/frama-c/codebase/verify_coap_block_sizes_helpers.py --run FRESH --out FRESH_HELPERS
python3 proof/frama-c/codebase/verify_coap_block_sizes_native_contexts.py --run FRESH --out FRESH_NATIVE
python3 proof/frama-c/codebase/verify_coap_block_sizes_profiles.py --run FRESH --out FRESH_BOUNDARIES --native-only
python3 proof/frama-c/codebase/verify_coap_block_sizes_matrix.py --run FRESH --out FRESH_MATRIX --jobs 2
```

Running the profiles driver without `--native-only` additionally reproduces the unresolved modular small-buffer diagnostic; the matrix driver is the accepted actual-body replay.
