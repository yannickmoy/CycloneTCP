# SNMP table-slot selectors

Follow-up to [SNMP_BOOT_SETTER.md](SNMP_BOOT_SETTER.md). [Evidence index](snmp-slots-results.json), [annotation/profile/registry patch](snmp-slots-annotations.patch).

All five selectors now have complete independent WP schedules and registered `proved` results. They return a candidate row; they do not allocate storage or initialize the row.

| Function | Independent goals | Combined target properties | Caller requirements |
| --- | ---: | ---: | ---: |
| `snmpCreateCommunityEntry` | 59/59 | 37 Valid | 12 Valid |
| `snmpCreateUserEntry` | 59/59 | 37 Valid | 12 Valid |
| `snmpCreateGroupEntry` | 49/49 | 34 Valid | 10 Valid |
| `snmpCreateAccessEntry` | 49/49 | 34 Valid | 10 Valid |
| `snmpCreateViewEntry` | 49/49 | 34 Valid | 10 Valid |

Totals: **265/265 independent goals**, **176 Valid context properties**, **54 Valid caller requirements**, and all **five From clauses Valid**. The contexts also validate 25 control/preservation assertions. Every target includes its two real loops and scheduled RTE/initialization checks; no feature-disabled stub is counted.

The contracts prove exact selection order: choose the first `UNUSED` row; if none exists, choose the first `NOT_READY` row; otherwise return null. Every non-null result points to a valid row whose status is initialized. All storage remains unchanged. Only the table's occupancy fields must be initialized; names, other metadata and payload may remain unwritten. Every status bit pattern in the selected ABI is retained, including values outside the named enum constants.

The community and user implementations check for a null context and return null. The three VACM implementations dereference the context directly, so their contracts require valid context storage. Their harnesses reflect that difference. Two bounded scans per function have explicit frames, variants and prefix invariants, plus a proved assertion carrying first-pass exhaustion into the second pass. These are proof hints, not assumed facts.

The contexts use the actual three-slot community table and eight-slot user/group/access/view tables. They include arbitrary occupancy, a full table, a reusable final row, an unused final row taking priority over earlier not-ready rows, and first-unused selection. Unwritten response payload stays uninitialized. This bounded context supplements the independent contracts; it does not enumerate every heap. Application callers outside these contexts still need to establish the new field-initialization requirements.

SNMPv1/v2c are explicitly enabled for the community selector, SNMPv3 for the user selector, and VACM with SNMPv3 for the three VACM selectors. No cryptographic operation is called or analyzed by these metadata functions. Disabled configurations, other table capacities, concurrency and generic unsupported WP alignment/function-pointer guard classes are outside this checkpoint. There are no callees, assumed device effects, ghost helper dependencies or new library axioms.

The detailed contracts are on definitions after context types are complete; the public declarations point there instead of retaining conflicting weak contracts. Modular callers need those definition units parsed. Native syntax and byte-identical preprocessing against the saved pre-annotation sources pass. All 29 proof-policy tests and nine feature tests pass. No executable C changed. Annotation counts, exact commands, source/configuration hashes and tool versions are indexed.

Replay the registered profiles from the CycloneTCP root into a fresh output directory:

```sh
python3 proof/frama-c/codebase/verify_codebase.py \
  --all-codebase --individual \
  --selection-file proof/frama-c/codebase/snmp-slots-selection.json \
  --out proof/frama-c/codebase/out-snmp-slots-replay \
  --jobs 2 --prover-jobs 2 --timeout 3 --wall-timeout 120 \
  --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces \
  --context-after-proved --continue-on-model-warnings \
  --string-model local-no-non-escaping --eva-before-wp
```

Earlier diagnostic overrides remain preserved; the registered run is the accepted checkpoint. Historical results retain their original source/configuration provenance.
