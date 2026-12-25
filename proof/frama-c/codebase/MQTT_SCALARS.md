# MQTT scalar encoding with explicit position bounds

[Evidence](mqtt-scalars-results.json), [annotation patch](mqtt-scalars-annotations.patch), [caller replay](verify_mqtt_scalars_context.py), [native boundary controls](verify_mqtt_scalars_native.py).

Four functions pass **137/137 independent WP goals** and are registered as proved under their stated contracts:

| Function | Independent goals | Supplemental caller goals |
| --- | ---: | ---: |
| `mqttSerializeByte` | 32/32 | 12/12 |
| `mqttSerializeShort` | 42/42 | 9/9 |
| `mqttDeserializeByte` | 29/29 | 13/13 |
| `mqttDeserializeShort` | 34/34 | 9/9 |

The position must satisfy **`*pos <= SIZE_MAX - width`**, where width is one or two. All four original bodies compute `n + width` before comparing it with the buffer length. Outside this bound the unsigned addition can wrap, allowing an out-of-bounds access. Actual-body AddressSanitizer controls reproduce an invalid write in each serializer and an invalid read in each deserializer with buffer length zero: position `SIZE_MAX` for byte operations and `SIZE_MAX-1` for short operations. These are explicit out-of-contract implementation defects. Their reachability from network protocol callers is not established by this investigation. No executable C was changed.

Within the nonwrapping domain, insufficient capacity returns `ERROR_BUFFER_OVERFLOW` without writing memory. Buffer and decoded-output pointers may be NULL or one-past on that branch. Successful calls access only the selected one or two input/output bytes and advance the position by exactly the width. The contracts state exact byte values or high/low-byte concatenation, initialization of written outputs, and bounded frames. Input initialization is required only for successful decoding. Unused buffer bytes and old decoded outputs may remain unwritten. Successful calls require position metadata separate from the byte span; decoding also requires the output separate from position metadata. There is no output/input separation requirement, and a byte-decoder caller writes to the next byte of its input array.

The final declarations and definitions match. Short values are specified directly as high and low bytes in network order. Earlier division/remainder and multiplication specifications left two arithmetic rewrite assertions unresolved in the recorded tactic attempts. Those diagnostics are retained. The final contracts express the same exact byte representation without additional arithmetic assertions, helper lemmas or axioms. The installed models remain unchanged; the short decoder uses the existing checked shift tactic. A temporary view initially picked up the original header and merged both postcondition forms; that attempt is retained. Routing quoted includes to the matching view header closed 42/42 and 34/34 before applying the annotations to the production paths. Native preprocessing was identical.

The final same-process caller/From replays pass **43/43 supplemental goals** and **all 1,402 selected properties**. All **16 From clauses** validate. The **489 caller assertions** cover every position zero through five at separate call sites for lengths 0, 1, 2 and 4, full byte/short values, exact results and position changes, unwritten outputs and untouched bytes, maximum nonwrapping positions, empty NULL/one-past cases, and output in the same input array. Eva validates 466 assertions directly; WP closes the remaining 23. The ordinary generated replay has 526 Valid caller-precondition instances, but leaves the short decoder's initialized-output postcondition Unknown. The full caller/From replay validates it; the ordinary result is preserved separately.

Dependency diagnostics first exposed omitted control dependencies through the position pointer. Explicit indirect dependencies closed those gaps. Separating constant-position calls resolved the decoders' remaining input-region precision loss without removing any bounded position choice. Quantified four-byte initialization checks in the larger caller were replaced with equivalent individual-byte checks; this closed the remaining serializer frame assertions. One generated caller iteration had a repeated opening brace; native and Frama-C syntax checks rejected it, and its unchanged-input error artifacts are retained. The repaired contexts pass both native checking and the final proof replay. No Dead property is counted as positive evidence.

Native GCC/UBSan checks execute **661,165 ordinary calls**. They exercise every byte and short value at five positions, a separate position/capacity boundary matrix, NULL failures at the largest nonwrapping position, and the same-array byte-output case. An independent numeric oracle checks stored bytes, decoded values, position changes and every unaffected buffer byte. Four additional actual-body AddressSanitizer runs reproduce the excluded wrap failures. The native run has exactly the final production C/H hashes; subsequent changes were limited to caller assertions and registry metadata.

A possible implementation correction is to check `n > bufferLen || width > bufferLen - n` before accessing storage. It has not been applied or certified here. The contracts make the current implementation's limit visible to callers; surrounding packet routines remain separate proof tasks.

The x86_64 profile uses 64-bit `size_t` and enables the MQTT client body. These functions have no callees or feature-disabled stubs. Native preprocessing equivalence, unchanged-input checks, all independent goal-integrity checks, 29 policy tests and nine feature tests pass. Evidence is bound to the recorded sources and configuration.

Replay from the CycloneTCP root into fresh directories:

```sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/mqtt-scalars-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_mqtt_scalars_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_mqtt_scalars_dependencies.py --run FRESH --out FRESH_DEPENDENCIES
python3 proof/frama-c/codebase/verify_mqtt_scalars_native_context.py --run FRESH --out FRESH_NATIVE_CONTEXT
python3 proof/frama-c/codebase/verify_mqtt_scalars_native.py --run FRESH --out FRESH_NATIVE
```
