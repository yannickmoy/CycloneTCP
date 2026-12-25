# HTTP hex encoder: byte-alias model limitation

[Evidence](http-hex-results.json), [annotation patch](http-hex-annotations.patch), [native replay](verify_http_hex_native.py), [caller replay](verify_http_hex_context.py).

`httpEncodeHexString` remains **unproved and unregistered**. Independent WP passes **53/57 scheduled goals**. The four open goals concern exact encoding, preservation of its loop invariant, and two table-index bounds. Mixed signed/unsigned byte-pointer warnings remain; passing goals do not certify legal in-place storage under this model.

The candidate contract requires initialized readable input and writable output through the trailing NUL. It promises lowercase hex characters, initialization, termination, and a bounded write frame for every permitted overlap; exact encoding of the entry bytes is conditional on disjoint storage or identical starting addresses. It does not impose blanket input/output separation. Six loop invariants and checked assertions describe the backward traversal and nibble table; the two logic definitions introduce no axioms. The original C remains unchanged.

The independent printed Typed obligations distinguish `Mchar` and `Mint` value maps. The signed-character output and unsigned-byte input can denote the same bytes in actual callers, so this representation is not accepted as a proof of overlapping behavior. Rewriting the specification's equality through void pointers still produces incompatible-pointer warnings after normalization. An explicit alias setting for the static table removes the earlier table-separation hypotheses but does not close these failures. A Region comparison aborts on a string-library logic term with `Attempt to load int without region`; it exports no production certificate. The installed Bytes model is not used as a fallback because its separately recorded copy and 128-bit codec discrepancies remain unresolved. No installed model changed.

The ordinary generated caller run passes **17/19 supplemental goals**, leaving output initialization and preservation of input initialization open. The supplemental caller replay passes 27/31 goals; selected properties are {'Valid': 136, 'Partially proven': 16, 'Unknown': 5}. It retains incompatible byte-pointer warnings and is not an accepted certificate.

The From clause remains **Unknown**. All 56 caller-precondition instances in the ordinary run are Valid. Eva validates 26 of the 39 caller assertions and leaves thirteen Unknown; no combined certificate is claimed. Controls cover separate constant lengths zero through four, arbitrary bytes, disjoint and in-place storage, canaries, untouched storage, empty NULL/one-past inputs, and a concrete left overlap. Unrelated whole-report Dead properties are not counted as evidence for this function.

Native GCC/UBSan checks execute **17,411 actual calls**. For lengths zero through sixteen and every starting byte value in a varying-byte pattern, 13,056 disjoint/in-place/right-shift cases match an independent `snprintf` oracle. Another 4,352 left-overlap cases check only hex characters, termination and the write frame. Three additional calls cover empty NULL/one-past inputs and a left overlap whose original bytes `ab cd ef` produce `6bcdef`, not `abcdef`. This explains why arbitrary overlap does not receive an exact-original-input postcondition. Finite tests are not a universal proof.

On the pinned profile, `int_t` is signed 32-bit and `size_t` unsigned 64-bit. The candidate length bound is **1,073,741,824** (`INT32_MAX/2+1`), one above the former header bound. The first excluded length, **1,073,741,825**, initializes `i` to 1,073,741,824 and overflows the signed expression `i*2`. A separate source-linked arithmetic control reproduces that UBSan overflow and validates the preceding safe boundary and zero-length index conversion. The huge-buffer function itself was not executed. This is an explicit out-of-contract implementation limit, not a proof for larger lengths.

The two current production callers use in-place buffers, so disjoint-only reasoning would not establish their use. Their authentication logic and any cryptographic primitives are outside this encoding-only investigation. The surrounding callers are not certified here.

The first attempt failed parsing because a C-local index was referenced at function entry; binding it as a logic variable repairs the annotation. Both parsed Typed runs pass 53/57 goals. Native preprocessing equivalence, unchanged-input checks, 29 policy tests and nine feature tests pass. Results are source-bound historical evidence.

Replay from the CycloneTCP root into fresh output directories (proof commands intentionally report unresolved obligations):

```sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/http-hex-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_http_hex_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_http_hex_dependencies.py --run FRESH --out FRESH_DEPENDENCIES
python3 proof/frama-c/codebase/verify_http_hex_native_context.py --run FRESH --out FRESH_NATIVE_CONTEXT
python3 proof/frama-c/codebase/verify_http_hex_native.py --run FRESH --out FRESH_NATIVE
```

The Region and Qed-print diagnostics retain exact JSON/text commands and input hashes. For a replay, redirect every report and session output to a fresh directory before executing those commands.
