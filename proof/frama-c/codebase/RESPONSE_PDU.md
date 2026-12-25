# Modbus response-PDU accessor: model investigation

[Evidence](response-pdu-results.json), [annotation patch](response-pdu-annotations.patch), [caller replay](verify_response_pdu_context.py).

`modbusServerGetResponsePdu` remains **unproved**. The independent Typed run closes **2/6 goals**; all four postconditions remain open: exact pointer, non-NULL result, readable payload and conditional writable payload. The log reports incompatible `uint8_t *` / `void *` signed-byte representations at return and specification casts. No executable defect is established by these model failures.

The caller reports **6/6 supplemental goals and all 31 selected properties Valid**, but that result is **not accepted** because its incompatible-cast warnings remain. Its From clause validates, and Eva proves 11 of 15 caller assertions directly. The caller checks initially unwritten connection storage, exact seven-byte header offset, the 253-byte payload extent, first/last byte writes, repeated pointer identity and preservation of other unwritten metadata and surrounding sentinels. These bounded green properties do not resolve the memory-model issue.

A Region probe aborts while translating a byte load in the shared string model (`Attempt to load int without region`) before producing a completed proof report. That is a translation failure, not a disproved C property. The previous sweep's Bytes+raw green status had been awaiting review. It is not retained as accepted evidence in view of the separately documented Bytes-model issues; this investigation leaves the registry unreviewed and records the model limitation explicitly.

The candidate contract requires only readable response-array storage, with no initialized packet bytes or unrelated connection fields. It describes exact pointer formation, non-NULL result, readable payload and writable payload when the input response array is writable. It writes no memory and terminates. There is one primary contract and one new matching header copy, each with one requirement, four postconditions, one From statement, termination and no exit. There are no body hints, helper assumptions or source-code changes.

Native preprocessing equivalence, strict native caller type checks, stable input hashes, 30 policy tests and eleven feature tests pass. No separate native execution test or universal payload-caller certificate is claimed. The exact open goal identifiers and model diagnostics are retained in the evidence.

Replay from the CycloneTCP root into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/response-pdu-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_response_pdu_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_response_pdu_dependencies.py --run FRESH --out FRESH_DEPENDENCIES
python3 proof/frama-c/codebase/verify_response_pdu_native_contexts.py --run FRESH --out FRESH_NATIVE_CONTEXT
~~~
