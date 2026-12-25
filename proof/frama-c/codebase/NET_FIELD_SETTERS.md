# Core interface ID and driver-pointer setters

[Evidence index](net-field-setters-results.json), [annotation patch](net-field-setters-annotations.patch), [context replay](verify_net_field_setters_context.py), [actual lock replay](verify_net_field_setters_helpers.py).

`netSetInterfaceId`, `netSetDriver`, `netSetSpiDriver`, `netSetUartDriver` and `netSetExtIntDriver` each pass **29/29 independent WP goals**, totaling **145/145**. All five are registered as proved. The ordinary combined runs contain **105 Valid body properties** and **72 Valid caller requirements**. All **15 From clauses** validate. The actual `netLock`, `netUnlock`, `osAcquireMutex` and `osReleaseMutex` bodies pass **12/12 closure goals**; the two empty no-RTOS mutex bodies are not counted as new meaningful function successes.

A NULL interface returns ERROR_INVALID_PARAMETER. Driver setters also reject a NULL driver before reading the interface, including a non-NULL unreadable/one-past interface. On success, interface storage and its initialized network-context pointer must be valid; only the selected ID/driver field is changed and initialized. The full uint32 ID range is supported. Driver pointers are stored without reading their pointees, so the former driver-readability requirement is removed. No pointee initialization or separation requirement is introduced. Caller controls include live unwritten driver objects and one-past pointers. The old destination field and mutex may be unwritten.

All **57 caller controls** are validated. Eva proves 51 directly; same-process Typed WP closes six arbitrary-value/preservation equalities, passing **57/57 supplemental goals** and all **360 selected properties**. These include the actual helper bodies, every caller requirement and From clause. Arbitrary link-speed metadata, the network-context pointer, an unwritten interface-name byte and unwritten mutex storage are preserved.

Declaration and definition contracts match under the existing no-RTOS guard. This checkpoint uses the actual pinned no-RTOS backend and x86_64 feature profile; it does not certify arbitrary RTOS implementations. The selected setter bodies contain no feature-disabled fallback branches. Native preprocessing matches the saved pre-annotation core source, accepted input hashes remain unchanged, and the 29 policy tests plus nine feature tests pass. No executable C changed. An unrelated `netStart` callback-type conversion warning and merged duplicate endian declarations remain outside the selected call chain; generic unsupported WP guards remain outside this checkpoint. The separate [Bytes aggregate-copy limitation](COPY_MODEL_REVIEW.md) remains open. These proofs use Typed scalar and pointer stores.

Replay from the CycloneTCP root:

```sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/net-field-setters-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_net_field_setters_helpers.py --run FRESH --out FRESH_LOCKS
python3 proof/frama-c/codebase/verify_net_field_setters_context.py --run FRESH --out FRESH_CONTEXT
```

Exact dependency and native commands, schedules, hashes and diagnostics are indexed above.
