# Installed Bytes aggregate-copy model: unresolved discrepancy

During [IPv6 filter deletion](IPV6_FILTER_DELETE.md), inspection of the generated obligations led to the installed little-endian Bytes theory at `/opt/frama-c/share/frama-c/share/wp/why3/frama_c_wp/membytes_le.mlw`. The installed `membytes_le.driver` imports this module. The exact files, hashes, extracted definition, native commands and results are indexed in [the evidence record](ipv6-delete-results.json).

Its `memcpy` definition constructs the new destination block using the old **source** block. A direct finite-map evaluation therefore changes bytes outside the copied interval. With source bytes `[7,8,9]`, destination bytes `[1,2,3]`, zero offsets and length one, the displayed definition yields `[7,8,9]`, whereas the native C aggregate-copy control yields `[7,2,3]`.

The definition also passes `size` as the exclusive end to `to_seq`, whose arguments are start and end. With source offset one and length one, the displayed definition copies an empty sequence; the corresponding native C control produces `[8,2,3]`. The native controls pass their assertions and UBSan. This is a literal definition/native comparison, not a proof obtained by exploiting conflicting library facts.

The theory was not changed, no axiom was added, and no upstream message was sent. No positive aggregate-copy proof relying on this definition is accepted in this investigation. Earlier Bytes results remain source-bound historical tool outcomes, conditional on their proof model; this finding adds a model-soundness limitation and does not recertify them. It is not evidence of a defect in the IPv6 C implementation.

The byte-copy proof obligations remain unresolved, and the alternative Region attempt aborts while translating an existing libc logic term. Repair or replacement of the installed theory needs its own review and positive/negative controls before affected proofs can be accepted.

Reproduce the definition/native comparison:

```sh
python3 proof/frama-c/codebase/verify_bytes_copy_model.py --out FRESH_MODEL_CONTROL
```

The script supports `--theory` for the installed file location and stops if the examined definition has changed. It leaves the installed toolchain untouched.

A subsequent [unsigned 128-bit codec diagnostic](BYTES_CODEC_REVIEW.md) found an additional discrepancy in the same installed theory. Correcting only `memcpy` is insufficient to treat that theory as repaired.

A [local combined candidate](BYTES_MODEL_CANDIDATE.md) now passes finite native controls, but its logical dependency review remains incomplete. It is not adopted by any production proof.
