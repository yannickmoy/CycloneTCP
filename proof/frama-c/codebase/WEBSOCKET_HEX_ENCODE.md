# WebSocket hexadecimal encoder: dependency check open

[Evidence](websocket-hex-encode-results.json), [annotation patch](websocket-hex-encode-annotations.patch).

**65/65 independent WP goals and 35/35 supplemental caller goals pass.** The caller has 100 Valid properties and one Unknown From clause, with no Dead selected property. The full contract remains unregistered.

The executable function body is identical to the existing HTTP encoder after renaming its function identifier; a token comparison is archived. Its checked annotations were transferred and independently replayed for WebSocket. The contract covers safety, unconditional termination, exact lowercase hexadecimal output, initialization, a trailing NUL and the write frame. All initialized input octets are permitted, subject to inputLen <= (SIZE_MAX-1)/2 and separate writable output of 2*inputLen+1 bytes. Empty input permits NULL or one-past pointers. No helper call, new axiom or executable change is involved.

WP uses the actual constant-table initializer and explicit alias-variable setting. Two arithmetic assertions connect shifts/masks with division/remainder. Each checked Wp.range split retains all 256 octet values and both out-of-range branches; all 258 children close with Qed. Nine loop invariants and eleven body assertions are checked. The primary contract and matching header copy each have five requirements, four postconditions, one From statement, termination and no exit.

From analysis retains the private static digit table as a direct dependency. Explicit input/control and output SELF dependencies do not close this clause, and the function-local table cannot simply be named in the declaration contract. This unresolved dependency is not certified by the successful WP frame and output proofs. No installed model was changed.

The caller covers arbitrary octets, boundary nibbles, NULL/one-past empty inputs, initially unwritten output, exact digits, terminator and source/marker preservation. Eva proves seven of twelve assertions directly; WP closes the remaining five. ASan/UBSan tests pass 82,179 calls: every octet pair, 65 lengths with 256 patterns each, a complete 256-octet vector and two empty cases, with complete source/output frame comparisons and a separate digit-table oracle.

Stable input hashes, preprocessing/token equivalence, one strict native caller check, 31 policy tests and twelve feature tests pass. Generic WP messages say alignment and function-pointer guards are unsupported; this byte-only function contains neither a wider aligned access nor a callback. No selected incompatible-cast, union or implicit-separation warning was accepted.

Replay from CycloneTCP into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/websocket-hex-encode-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_websocket_hex_encode_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_websocket_hex_encode_dependencies.py --run FRESH --out FRESH_DEPENDENCIES
python3 proof/frama-c/codebase/verify_websocket_hex_encode_native.py --run FRESH --out FRESH_NATIVE
python3 proof/frama-c/codebase/verify_websocket_hex_encode_native_contexts.py --run FRESH --out FRESH_NATIVE_CONTEXT
~~~
