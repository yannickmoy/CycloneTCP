# LLDP timer and Modbus request buffer

Follow-up to [SNMP_SLOT_SELECTORS.md](SNMP_SLOT_SELECTORS.md). [Evidence index](small-helpers-results.json), [annotation and registry patch](small-helpers-annotations.patch).

Both actual helper bodies are registered as `proved` under the recorded feature-enabled x86_64 configurations.

| Function | Independent goals | Context properties | Caller requirements | From clauses |
| --- | ---: | ---: | ---: | ---: |
| `lldpDecrementTimer` | 8/8 | 10 Valid | 8 Valid | 1 Valid |
| `modbusClientGetRequestPdu` | 4/4 | 6 Valid | 1 Valid | 1 Valid |

The timer contract requires one valid initialized unsigned integer. It proves saturation at zero and exact decrement for every positive value, including UINT_MAX. The context retains the full unsigned range and checks zero, one and UINT_MAX explicitly.

The accessor requires valid context storage without requiring any context field initialized. It returns the request buffer at the seven-byte Modbus header offset, with all 253 payload bytes valid for writing, and changes no storage. Its context confirms the offset and that payload and length remain unwritten. The initial Typed model lost pointer equalities across uint8/void-pointer casts; the printed goals record the incompatible-pointer warnings. Bytes closes the unchanged four-goal contract, including the scheduled pointer-value check. This was a model limitation, not an established C defect.

There are no callees, assumed external effects or new axioms. From checks validate both dependencies; six context assertions are Valid. Context results supplement the independent proofs and do not enumerate all permitted heaps. Native preprocessing matches the saved pre-annotation sources byte for byte, frozen inputs are unchanged, and all 29 proof-policy tests pass. No executable C changed. Other configurations and generic unsupported WP alignment/function-pointer guard classes remain outside this checkpoint.

Replay from the CycloneTCP root into a fresh output directory:

```sh
python3 proof/frama-c/codebase/verify_codebase.py \
  --all-codebase --individual \
  --selection-file proof/frama-c/codebase/small-helpers-selection.json \
  --out proof/frama-c/codebase/out-small-helpers-replay \
  --jobs 2 --prover-jobs 2 --timeout 3 --wall-timeout 120 \
  --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces \
  --context-after-proved --continue-on-model-warnings \
  --string-model local-no-non-escaping --eva-before-wp
```

The earlier diagnostic results remain preserved. The registered run is the accepted checkpoint; historical results retain their original provenance.
