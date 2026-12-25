# Modbus exception translation

[Evidence index](modbus-exception-results.json), [annotation patch](modbus-exception-annotations.patch), [caller replay](verify_modbus_exception_context.py), [dependency replay](verify_modbus_exception_dependencies.py).

`modbusServerTranslateExceptionCode` passes **20/20 independent WP goals**, including return-variable initialization on every switch branch, and is registered as proved. The ordinary combined run has **six Valid body properties**. The function has no preconditions or callees. Its From clause validates, and complete same-process caller replay passes **8/8 supplemental goals** and all **19 selected properties**.

The exact mapping is INVALID_FUNCTION_CODE to exception 1, INVALID_ADDRESS to 2, INVALID_VALUE to 3, DEVICE_BUSY to 6, and every other status to 4. The proof covers the complete unsigned 32-bit error_t representation in this profile, including unnamed values. NO_ERROR also takes the default branch and maps to device failure; this describes the existing mapper and does not claim that its callers should invoke it on success. No memory is modified, and the result belongs to {1,2,3,4,6}.

All **nine caller controls** validate. Eva proves eight directly; WP closes the arbitrary-input mapping assertion. Controls cover every distinguished branch, NO_ERROR, another named status and UINT32_MAX. Native context checks confirm the enum representations and call types.

Definition and declaration contracts match. Native preprocessing matches the saved baseline, accepted input hashes remain unchanged, and the 29 policy tests plus nine feature tests pass. No executable C changed. This checkpoint enables the Modbus server and uses Typed on the recorded x86_64 profile. Disabling server support removes this body; no disabled fallback is counted. No additional machine/feature profile is certified. The separate Bytes-model limitations remain open.

Replay from the CycloneTCP root:

```sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/modbus-exception-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_modbus_exception_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_modbus_exception_dependencies.py --run FRESH --out FRESH_DEPENDENCIES
python3 proof/frama-c/codebase/verify_modbus_exception_native_context.py --run FRESH --out FRESH_NATIVE
```
