# Modbus client field stores

[Evidence index](modbus-fields-results.json), [annotation patch](modbus-fields-annotations.patch), [context replay](verify_modbus_fields_context.py).

`modbusClientSetTimeout`, `modbusClientSetUnitId` and `modbusClientBindToInterface` each pass **13/13 independent WP goals**, for **39/39 total**. All three are registered as proved. The ordinary combined runs have **33 Valid body properties** and **12 Valid caller requirements**. From validates all **nine dependency clauses**. There are no callees.

A NULL context returns ERROR_INVALID_PARAMETER without writing storage. A non-NULL context requires valid storage, stores the supplied value, initializes the selected field and returns NO_ERROR. The old field and unrelated storage may be unwritten. Timeout values cover the entire 32-bit type, including zero and UINT32_MAX; unit IDs cover all 0..255. Interface pointers are stored without reading their pointees, and NULL/live/one-past cases are validated. No pointee initialization or separation requirement is introduced.

The frame permits only the selected field to change. Caller controls preserve an arbitrary transaction ID and an unwritten payload byte; the interface context also preserves an unwritten pointee field. All **22 controls** are validated. Eva proves 17 directly and leaves five arbitrary-value/preservation equalities Unknown. The same-process Typed replay closes them, passing **19/19 supplemental goals** and all **90 selected properties**, including every caller requirement and From clause.

Declaration and definition contracts match. Native preprocessing is identical to the saved pre-annotation source, and accepted runs retain unchanged input hashes. The 29 policy tests and nine feature tests pass. No executable C changed. These functions use Typed scalar and pointer stores. The separately recorded [Bytes aggregate-copy limitation](COPY_MODEL_REVIEW.md) remains open. Generic unsupported WP guards and untested machine/feature profiles remain outside this checkpoint.

Replay from the CycloneTCP root:

```sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/modbus-fields-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_modbus_fields_context.py --run FRESH --out FRESH_CONTEXT
```

Exact dependency and native commands are indexed above.
