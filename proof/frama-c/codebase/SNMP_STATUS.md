# SNMP status translation

Follow-up to [SNMP_RESPONSE.md](SNMP_RESPONSE.md). [Evidence index](snmp-status-results.json), [annotation/profile patch](snmp-status-annotations.patch).

`snmpTranslateStatusCode` passes **635/635 independent scheduled WP goals** with MIB-II SNMP counters enabled, and **478/478** with counters disabled. The enabled actual-body context has **73 Valid target properties** and **147 Valid preconditions across 21 reachable calls**. The seven preconditions on the impossible negative-enum branch are Dead and excluded. All **seven dependency clauses validate with From** in the partitioned context. The combined WP schedule is 469/469. The raw runner conservatively labels the result unproved because WP prints memory-model hypotheses; the final contract explicitly states its entire displayed allocation-separation requirement, and the constructed caller checks it.

The contract requires a writable message and initialization of only `version`. All int32 version values, all 32-bit status representations and all uint_t indices remain in scope. Four bytes and an unsigned representation for `error_t` were confirmed with the native compiler; signed nondeterministic inputs convert onto all 32-bit patterns. Unknown status values return unchanged without writing anything. Recognized values set exactly the status and index fields, with the version-specific mapping and the implementation's int32 index conversion. Unrelated message fields, including initially unwritten payload and `bufferLen`, remain untouched; both preservation assertions are Valid.

With counters enabled, the message allocation must be disjoint from the global MIB allocation. Only the counter actually incremented needs initialized input. Exact modulo-uint32 increments and unchanged initialized counters are specified. The full uint32 range, including wrap, is retained. The model's allocation-wide separation is an explicit requirement, stronger than the initial candidate's object-span separation; it is checked for the local-message context, not asserted for every application caller. Concurrency is outside this proof. The public declaration points to the definition contract, which is parsed after the MIB types and globals are available; modular callers must include that source unit to obtain its detailed specification.

The previous campaign lacked a valid initialized message entry contract. The first refined candidate proved all WP goals, but From found missing indirect pointer dependencies and context joins across translated/discarded returns. The final context separates recognized constants and intervening unknown-status intervals without dropping a representable status. Explicit indirect tags resolve the validator's data/control distinction. Earlier Unknown results and a separate Bytes-model experiment are retained. The accepted Typed model and both feature profiles retain RTE/initialization checks; generic unsupported alignment/function-pointer guard classes remain outside the claim. There are no callees, assumed hardware effects, or ghost lemmas in this target.

The feature selector now enables SNMPv3 and MIB-II SNMP counters in this translation unit. Native syntax checks and byte-identical preprocessing against the saved pre-annotation source pass with counters both enabled and disabled. All 29 proof-policy tests and nine feature tests pass. No executable C changed. Annotation counts, exact commands, input hashes, statuses and tool versions are indexed above.

Replay the enabled profile from the CycloneTCP root into a fresh directory:

```sh
python3 proof/frama-c/codebase/verify_codebase.py \
  --all-codebase --individual \
  --selection-file proof/frama-c/codebase/snmp-status-selection.json \
  --target-overrides proof/frama-c/codebase/snmp-status-targets.json \
  --out proof/frama-c/codebase/out-snmp-status-replay \
  --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 \
  --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces \
  --context-after-proved --continue-on-model-warnings \
  --string-model local-no-non-escaping --eva-before-wp
```

The counter-disabled proof uses the same profile with only `MIB2_SUPPORT` changed to `DISABLED`; its complete generated configuration, WP/Eva/native argv, source freeze and report are indexed separately. From uses the actual context with `-deps -show-indirect-deps -from-verify-assigns`. Historical artifacts remain bound to their recorded snapshots.
