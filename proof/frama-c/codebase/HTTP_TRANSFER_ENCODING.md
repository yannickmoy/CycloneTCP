# HTTP Transfer-Encoding parsing

The installed `strcasecmp` contract prevents a full functional proof of `httpClientParseTransferEncodingField`. It specifies readable strings and an unconstrained integer result, with unbounded input dependencies. No library model or production code was changed.

The general candidate preserves the actual no-write path, allowing NULL/read-only contexts for nonmatches. It closes **17/23 independent goals**; both runtime writes remain unresolved because the comparison model cannot connect its result to the input. Requiring writable output fields closes **19/23**, including both runtime checks. Exact matching posts and the nonmatch frame remain open. Combined runs are 10/16 and 10/15 respectively.

A separate **safety contract closes 16/16**, including both runtime checks: readable initialized input, writable output fields, bounded writes, constant successful return, preservation of existing initialization, and outputs either unchanged or jointly set to TRUE/zero. It does not specify which strings trigger the update. The full caller closes **6/6**, with 31 Valid properties, two Unknown field dependencies and one deliberately false assertion. Adding a checked pre-call initialization assertion supplies the missing metadata in an earlier 5/6 caller attempt; the independent requirements are unchanged. Generated library exit/termination defaults remain assumptions.

**252,987 native calls** pass ASan/UBSan: 84,681 writable-context calls, 84,153 NULL-context calls and 84,153 read-only-context calls. These use the actual source and libc in the C locale, all 128 ASCII case variants, byte substitutions, length boundaries, generated strings, partial initialization, 384 aliased inputs and whole-context byte frames. Lists such as `gzip, chunked` do not equal the single supported token and leave the context unchanged; this records the implementation's behavior, not a proof of HTTP protocol compliance.

Eight strict caller compilations, three rejected false postconditions, parsed-body/source/preprocessing audits, stable hashes, 31 policy tests and 15 feature tests pass. Initial selection/syntax errors, baseline timeout, earlier caller failure and raw property statuses remain archived. No general review or accepted registry entry was added.

[Evidence](http-transfer-encoding-results.json); candidate patches: [general](http-transfer-encoding-general-proof.patch), [writable](http-transfer-encoding-writable-proof.patch), [safety](http-transfer-encoding-safety-proof.patch). Each patch includes a forced profile containing the defined ASCII predicate; the replay driver creates and supplies the exact profile automatically.

Replay from CycloneTCP into fresh directories (choose general, writable or safety):

~~~sh
python3 proof/frama-c/codebase/verify_http_transfer_encoding.py --run proof/frama-c/codebase/out-http-transfer-encoding-baseline-second --scope safety --out FRESH_PROOF
python3 proof/frama-c/codebase/verify_http_transfer_encoding_native.py --run proof/frama-c/codebase/out-http-transfer-encoding-baseline-second --out FRESH_NATIVE
~~~
