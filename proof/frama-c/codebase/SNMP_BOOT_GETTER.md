# SNMP engine-boot getter

Follow-up to [SNMP_SIGNED_ENCODER.md](SNMP_SIGNED_ENCODER.md). [Evidence index](snmp-boots-results.json), [annotation/profile/registry patch](snmp-boots-annotations.patch).

`snmpAgentGetEngineBoots` now has **25/25 independent WP goals**, including five scheduled RTE/initialization goals. Its actual-body context has **15 Valid target properties**, all **eight caller preconditions Valid**, and both **From dependency clauses Valid**. The reviewed entry is registered in `targets.json`; the final runner reports `proved`. Earlier runs used diagnostic overrides, which deliberately force the runner's unreviewed classification even when all goals pass.

SNMPv3 is explicitly enabled, so this checks the real getter. The no-RTOS contract requires writable context/output storage and initialization of only the source `engineBoots` field, and only when both arguments are non-null. It proves exact output value, initialization, bounded effects and termination. Null/error cases allow one-past companion pointers that are never dereferenced. No output-separation requirement was introduced: the context includes separate output, exact aliasing with the source field, and output into another context field. All int32 source values remain in scope. Initially unwritten response payload and mutex storage remain untouched; both preservation assertions are Valid.

The actual pinned `Common/os_port_none.c` mutex functions are empty. Their two frame obligations pass independently, and From validates both assigns clauses. Their integrity check explicitly permits no RTE goals because those bodies contain no executable operation requiring one. This establishes only the selected no-RTOS behavior, not mutual exclusion or an arbitrary RTOS implementation. There is no physical hardware or concurrency claim. The contract is duplicated consistently at declaration and definition, guarded inside ACSL comments. The first attempt's external annotation guards were rejected by the source-token prerequisite; keeping the guards inside the comments preserves every executable token without changing the verifier.

A separate SNMPv3-disabled control passes **2/2** goals for the constant `ERROR_NOT_IMPLEMENTED` branch. Its lack of RTE goals is explicit, and this empty branch is not counted as the substantive getter proof. Native syntax and byte-identical preprocessing against the saved source pass. The enabled profile's merged endian declarations are compatible and unused by this getter. Generic unsupported WP alignment/function-pointer guard classes remain outside the claim. All 29 proof-policy tests and nine feature tests pass.

Replay the registered, enabled profile from the CycloneTCP root into a fresh output directory:

```sh
python3 proof/frama-c/codebase/verify_codebase.py \
  --all-codebase --individual \
  --selection-file proof/frama-c/codebase/snmp-boots-selection.json \
  --out proof/frama-c/codebase/out-snmp-boots-replay \
  --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 \
  --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces \
  --context-after-proved --continue-on-model-warnings \
  --string-model local-no-non-escaping --eva-before-wp
```

Exact CLI/native/From commands, source/configuration hashes, tool versions, parsed bodies and the disabled-profile control are indexed. Other heaps beyond the declared independent contract are not inferred from the bounded context, and unrelated functions are not recertified by this checkpoint.
