# SNMP integer encoders and formatter dependencies

Follow-up to [SNMP_HELPERS.md](SNMP_HELPERS.md). [Evidence index](snmp-encoders-results.json), [encoder annotation patch](snmp-encoders-annotations.patch), [ASN.1 loop patch](asn1-loop-annotations.patch).

The final frozen encoder replay leaves **`snmpEncodeUnsignedInt32` at 99/100 scheduled independent WP goals** and **`snmpEncodeUnsignedInt64` at 84/86**. Both have bounded loops, proved termination obligations, explicit output requirements and frames, and preserved null-argument errors. The 32-bit result still has an unresolved output-initialization postcondition after the length store. The 64-bit result additionally has an unresolved word-to-byte initialization invariant establishment. Goals depending on that unproved invariant are not a complete runtime-safety proof. WP also reports unsupported alignment/function-pointer guard classes; no certificate is claimed for them.

The non-null cases require writable worst-case capacities of five and nine bytes respectively, plus a writable length object. Initially uninitialized outputs are permitted. These are sufficient-capacity contracts, not minimal-capacity theorems for every value. No separation requirement was added between the two outputs: exact and partial aliasing remain permitted. The contract guarantees the return status, length range and initialized encoded prefix, but makes no byte-value serialization guarantee when the outputs overlap.

The 32-bit encoder uses an empty ghost bridge with four logical byte assertions. Its **six independent obligations all pass** in a separately recorded Bytes-model run. It has no executable loads, so its integrity check explicitly allows no RTE schedule. A negative caller initializes only one of four bytes: Eva rejects the bridge's word-initialization precondition. Subsequent unreachable helper properties are not counted. The attempted 64-bit bridge, its two-word decomposition and a focused 20-second retry remain unproved and are **not used** by production annotations or accepted proofs. Direct in-function byte hints made the full schedules time out and were removed; both failed runs are preserved.

The final contexts retain all uint32/uint64 input values, use unwritten output storage, and exercise seven calls each: ordinary output, each null combination, one-past companions on early-error paths, and an overlapping union layout with destination offsets 0..sizeof(size_t). All seven caller preconditions are Valid. The combined target checks still contain an output-initialization Unknown; this overlap context is not advertised as fully proved. Earlier separate-output contexts and small word-store controls remain diagnostic evidence. The new dependency frames are not independently validated by a From analysis in this checkpoint.

Four loop annotations were also added to `CycloneCRYPTO/encoding/asn1.c`, in `asn1WriteTag` and `asn1WriteInt32`. Only the serialization loops changed; native syntax and byte-identical preprocessing against the saved original pass. The final formatter replay uses the actual annotated ASN.1 file and actual SNMP helper bodies. Its combined schedule is **107/108**: reached formatter properties are Valid, as are reached ASN.1 runtime and termination properties. Dead paths are excluded. The remaining obligation is the unsigned encoder's assigns clause at an endian conversion with no callee frame contract. This bounded context retains the storage limits and disabled USM MIB counters documented in the previous checkpoint; it is not an independent universal formatter or ASN.1 proof.

Native C checks, 29 policy tests, and exact schedule-integrity checks were run. The latter report the unresolved encoder goals rather than accepting a certificate. No executable C, library axiom, or allocation/lifetime guarantee was added. The patches apply separately: the encoder patch is rooted at CycloneTCP, the ASN.1 loop patch at CycloneCRYPTO. Exact commands, versions, input hashes, negative controls and frozen manifests are in the evidence index.

Replay the encoder batch from the CycloneTCP root into a fresh output directory:

```sh
python3 proof/frama-c/codebase/verify_codebase.py \
  --all-codebase --individual \
  --selection-file proof/frama-c/codebase/snmp-encoders-selection.json \
  --target-overrides proof/frama-c/codebase/snmp-encoders-targets.json \
  --out proof/frama-c/codebase/out-snmp-encoders-replay \
  --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 \
  --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces \
  --context-after-proved --continue-on-model-warnings \
  --string-model local-no-non-escaping --eva-before-wp
```

Keep the 32-bit ghost bridge's independent proof with any caller result. Work continues on the endian-conversion dependency and the unresolved queue.
