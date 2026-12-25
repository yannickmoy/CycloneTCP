# HTTP hexadecimal encoder: WP complete, dependency validation open

[Evidence](http-hex-encode-results.json), [annotation patch](http-hex-encode-annotations.patch), [caller replay](verify_http_hex_encode_context.py), [native checks](verify_http_hex_encode_native.py).

`httpConvertArrayToHexString` closes **65/65 independent WP goals** and **35/35 supplemental caller goals**. The caller has **100 Valid properties and one Unknown From clause**, with no Dead selected property. The stronger contract remains unregistered as a full proof. The previous safety-only selection is retained in the before snapshot and historical reports.

The proof covers runtime safety, unconditional termination, exactly two lowercase hexadecimal characters per input byte, a trailing NUL, output initialization, the hexadecimal alphabet and the write frame. Inputs are arbitrary initialized octets, including embedded zero and high-bit bytes. The representability bound is inputLen <= (SIZE_MAX-1)/2; callers provide 2*inputLen+1 writable output bytes separate from input. Empty input allows NULL or a one-past pointer. No helper function or new library axiom is used by the selected C body.

The static digit table is taken from its actual initializer, using WP constant initialization and its explicit alias-variable option. Two checked arithmetic assertions equate shift/mask operations to division/remainder. Each is split over all 256 byte values with the built-in Wp.range tactic, retaining both out-of-range branches. All 258 children of each assertion close with Qed in the saved caller proof. The complete independent run also proves both assertions. The first broad application of this range strategy exceeded the wall limit; a property-scoped proof hint now applies it only to the two arithmetic assertions, leaving the memory proofs on their usual strategy. This changes proof search, not assumptions. The syntax follows the [WP strategy documentation](https://www.frama-c.com/download/frama-c-wp-manual.pdf), and the actual replay uses the installed Frama-C 33 toolchain. Five new loop invariants retain the table values, source values, alphabet and separate upper/lower output prefixes. All existing safety hints remain checked. No admitted fact, executable C change or input-value restriction was introduced.

From analysis still includes `httpConvertArrayToHexString_hexDigit[0..15]` as a direct dependency. The function-local static table cannot simply be named in the function's declaration contract. Explicit input control dependencies and a conservative output SELF dependency do not close this remaining table dependency. No claim is made that WP validates this From relation; full registration stays false. The source-local constant table and the original failed attempts are retained for further investigation.

The caller exercises 32 arbitrary bytes, representative nibble boundaries, empty NULL and one-past inputs, initially unwritten output, exact digits, terminator, alphabet and source/marker preservation. Eva proves seven of twelve assertions directly; WP closes the remaining five. The ASan/UBSan campaign passes **82,179 actual calls**: all 65,536 octet pairs, 65 input lengths with 256 byte patterns each, a complete 256-octet vector, and two empty-storage cases. It compares all source/output bytes and the final NUL with a separate table-based oracle.

The first caller attempt had an ACSL array-to-pointer syntax error; it is retained as a parse failure. The first independent run left the combined output invariant open. Separate upper/lower invariants, explicit digit-table facts and the checked finite split close that proof. A variadic-format warning remains in the unselected HTTP response-header formatter; that function is not called by this encoder or certified here. No selected incompatible-cast, union, implicit-separation or unsupported-array warning is accepted.

Stable input hashes, native preprocessing equivalence, strict native caller checks, 30 policy tests and eleven feature tests pass. The primary contract and matching header copy have five requirements, four postconditions, one From statement, termination and no exit. The final body has nine invariants, one frame and variant, and eleven checked assertions (three added in this investigation).

Replay from the CycloneTCP root into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/http-hex-encode-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_http_hex_encode_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_http_hex_encode_dependencies.py --run FRESH --out FRESH_DEPENDENCIES
python3 proof/frama-c/codebase/verify_http_hex_encode_native.py --run FRESH --out FRESH_NATIVE
python3 proof/frama-c/codebase/verify_http_hex_encode_native_contexts.py --run FRESH --out FRESH_NATIVE_CONTEXT
~~~
