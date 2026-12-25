# CoAP message-ID generation

[Evidence index](coap-mid-results.json), [annotation patch](coap-mid-annotations.patch), [actual-body replay](verify_coap_mid_body.py), [context replay](verify_coap_mid_context.py).

`coapClientGenerateMessageId` has a complete independent actual-body proof: **27/27 goals**, including its byte-swap operation and initialization checks. The original modular proof remains **15/17**, with two initialization obligations open. Its registry flag remains `reviewed: false` so the ordinary runner does not silently equate these proof paths. The actual `swapInt16` helper separately passes **2/2 goals**. These are serialization and counter-update results.

The contract requires valid context storage, writable header ID storage, and an initialized incoming context ID. Other context/header fields may be unwritten. All 65,536 identifier values, wraparound, and overlapping fields remain allowed. When the two ID fields are separate, the header receives the previous ID in network byte order and the context ID increments modulo 65,536. With overlap, the general guarantees cover safety, initialization, termination and the two-field frame; the usual two independent output values are not asserted.

The initial Typed attempt passed 14/17 goals and warned about the header's flexible array. Requiring only its written ID field removed that irrelevant array-size issue. Bytes passed 15/17. The printed modular initialization goal contains an unconstrained initialization flag for the scalar byte-swap return. Composing with the actual helper body removes that uncertainty but leaves 13/15 because partial-overlap initialization is not discharged automatically. Eight explicit byte assertions give 19/23; adding two proved whole-word facts gives 24/25. The final replay adds the corresponding two post-update context-byte facts and proves every obligation. None of these assertions is assumed or admitted.

The replay temporarily removes only the already-verified `swapInt16` declaration/definition contracts before inlining its exact body, preserving the target contract. It checks that no callee statement contract survives in the selected body, avoiding skipped statement specifications. It adds twelve checked assertions in a C-identical target view. Token and native preprocessing comparisons pass for the target and helper. The inliner warns about an unrelated function-pointer call elsewhere in the source; the selected function contains only the fully inlined scalar helper, as confirmed in the retained parsed body. Unsupported generic WP guard classes, including alignment, remain outside this checkpoint.

The original combined analysis has **14 Valid target properties** and **15 Valid caller requirements**. The complete same-process replay passes **9/9 supplemental goals** and all **54 selected properties**, including the actual helper, caller requirements, three From clauses and twelve controls. Eva proves ten controls directly and WP closes the two arbitrary-value equalities. Contexts cover arbitrary ID, zero, wraparound, exact overlap (0x1234 becomes 0x3413 in the selected little-endian profile), and one-byte partial overlap. Unrelated fields remain unwritten. The initial malformed indirect-dependency labels are corrected; the final dependency clauses are validated by From.

Native preprocessing matches the pre-annotation production source; accepted input hashes remain unchanged during each run. The 29 policy tests and nine feature tests pass. No executable production C changed. The profile is x86_64, little-endian, CoAP client enabled with the recorded project defaults. Other machine/feature profiles and the larger production caller are not certified by these isolated contexts.

Replay from the CycloneTCP root:

```sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/coap-mid-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_coap_mid_body.py --run FRESH --out FRESH_BODY
python3 proof/frama-c/codebase/verify_coap_mid_context.py --run FRESH --out FRESH_CONTEXT
```

The first command reports the two unresolved modular goals; the following commands validate the stated actual-body and context results. Exact dependency and diagnostic commands are indexed above.
