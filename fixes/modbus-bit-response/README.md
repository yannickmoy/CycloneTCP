# Modbus bit-response expected-count wrap — applied

Only the expected-count calculations in `modbusClientParseReadCoilsResp` and `modbusClientParseReadDiscreteInputsResp` change: `(quantity + 7) / 8` becomes `quantity / 8 + (quantity % 8 != 0)`. This computes ceil(quantity/8) without uint_t addition overflow. The quotient plus at most one cannot overflow uint_t. The seven largest unsigned quantities can no longer match a zero-byte response. Quantity zero still accepts a valid zero-byte response and executes the original zero-length memcpy behavior.

This is **defensive low-level hardening**, not a new public-network vulnerability claim. The public `modbusClientReadCoils` and `modbusClientReadDiscreteInputs` APIs check 1..2000 before reaching their transaction loop. Exact source/hash and guard snippets are retained in the parse evidence. Request formatter calculations and all other functions are untouched.

`original/` preserves current C/H bytes, including non-UTF-8 comments. The main files had matching generic candidate contracts, not the detailed wrapped candidates from historical `MODBUS_BIT_RESPONSE.md`/`verify_modbus_bit_response.py`. This repair preserves those historical artifacts and adds matching current C/H postconditions relating successful response byte count to the new quotient/remainder calculation. The postcondition uses the pre-call count, retaining metadata-destination alias cases. General source/destination/memcpy proof obligations are not claimed discharged by adding this clause. Header/definition text equality and zero-goal Frama parse pass; there is no new WP certificate.

## Validation

```sh
python3 /home/moy/framac_by_llm_project/CycloneTCP/fixes/modbus-bit-response/run_regression.py --out /absolute/fresh/output
```

The strict ASan/UBSan builds execute both complete actual parser definitions and the actual `modbusClientGetResponsePdu` helper with real libc memcpy. No network operation or successful provider replacement is used. Compiler-reported source/header/config dependency hashes match before and after each variant.

- Both original/fixed ordinary modes pass 259,610 calls: quantities 0..65535, every copy size 1..251 with 256 byte patterns, canaries, short responses, opcode/count errors, and output aliases to opcode/count metadata.
- Both original/fixed zero modes pass two calls, using a valid one-past destination for zero-byte copies.
- Fixed top-seven mode passes all 14 cases across both parsers, returning `ERROR_INVALID_LENGTH` without writes.
- Original top-seven mode fails its first expected-rejection assertion because the old function accepts zero bytes. That mode stops at the first assertion; this new run does not claim fourteen observed original failures. The historical investigation separately demonstrated both original parsers' wrapped behavior.

Thus the fixed suite performs 259,626 passing actual parser calls. Full repaired `modbus_client_pdu.c` strict native syntax and zero-goal Frama parse also pass under a local enabled-client, trace-disabled test profile. The parse record captures its limited C/H/generated-config scope, not a full SDK/model freeze. Both public API guards are statically checked; no full API/transaction execution proof is inferred.

No central baseline, historical proof runner, registry or installed model changes. No commit. Source hashes, exact patch, argv, logs, generated extraction, dependency captures and remaining scope are registered in this directory.
