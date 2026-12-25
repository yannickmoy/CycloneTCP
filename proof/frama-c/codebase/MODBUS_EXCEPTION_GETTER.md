# Modbus exception-code getter

[Evidence](modbus-exception-getter-results.json), [annotation patch](modbus-exception-getter-annotations.patch).

modbusClientGetExceptionCode passes **15/15 independent goals** and is registered. Caller replays close **8/8** supplemental goals and **55/55** selected properties, with no Dead properties. All three From locations validate. Eva proves nine of twelve caller assertions directly; WP closes the remaining three.

If either pointer is NULL, the function returns ERROR_INVALID_PARAMETER without accessing the other object. The unused companion may be one-past, and source/output storage may remain uninitialized. Otherwise it returns NO_ERROR, copies the exact entry exceptionCode value, and initializes the output. All uint32 enum representations, including unnamed values, are retained. The source must be readable and initialized on success, and the output writable. No blanket context/output separation is imposed; output may be the source field itself.

The caller covers both NULL arguments, each NULL separately, both one-past companion cases, an initially unwritten output, the full uint32 source domain and self-alias output. Unrelated context storage remains unwritten. The function calls no helper. Definition and declaration contracts match; no body hints or new models are used.

Native ASan/UBSan checks execute **786435 actual calls** across three uint32 value partitions and 256 object-byte patterns. Separate and self-alias copies, NULL errors and one-past unused companions pass exact-value and complete context/guarded-output frame checks. One strict native caller check, token/native-preprocessing equality, stable input hashes, 31 policy tests and twelve feature tests pass. Production C and installed models are unchanged. No selected incompatible-cast, union or implicit memory-model hypothesis warning appears.

Replay from CycloneTCP into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/modbus-exception-getter-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_modbus_exception_getter_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_modbus_exception_getter_dependencies.py --run FRESH --out FRESH_FROM
python3 proof/frama-c/codebase/verify_modbus_exception_getter_native.py --run FRESH --out FRESH_NATIVE
python3 proof/frama-c/codebase/verify_modbus_exception_getter_native_contexts.py --run FRESH --out FRESH_TYPES
~~~
