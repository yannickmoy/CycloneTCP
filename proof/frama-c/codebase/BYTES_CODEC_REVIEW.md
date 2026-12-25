# Installed Bytes unsigned 128-bit codec discrepancy

[Evidence index](bytes-codec-results.json), [replay script](verify_bytes_codec_model.py).

The installed little-endian `membytes_le.mlw` repeats the lower eight byte divisors and weights in the upper eight positions of `encode_uint128` and `decode_uint128`. Literal evaluation of these definitions disagrees with native unsigned 128-bit storage. Encoding 1 puts a one in both bytes 0 and 8; decoding that sequence gives 2. Encoding 2^64 produces sixteen zero bytes, and decoding its native representation gives 1. Both inputs satisfy the installed `is_uint128` range predicate. The advertised round-trip lemma is therefore incompatible with these literal definitions.

The diagnostic extracts and validates the exact expression forms, then compares them with native C little-endian storage under GCC and UBSan. It checks zero, every individual bit, and width-boundary maxima. Lower-width 8/16/32/64 controls have no mismatches in this finite sample. No lemma was imported into a solver to exploit the discrepancy. Finite controls are not a proof of model consistency, and big-endian and signed codecs are not certified here.

This finding is separate from the [aggregate-copy discrepancy](COPY_MODEL_REVIEW.md). A copy-only change would leave this codec problem unresolved. No installed model was edited, no new axiom was added, and no positive production proof is accepted from this diagnostic. Historical Bytes outcomes remain conditional on their proof model and are not recertified. Typed pointer/scalar proofs use a separate memory model.

Replay from the CycloneTCP root, choosing a fresh output directory:

```sh
python3 proof/frama-c/codebase/verify_bytes_codec_model.py --out FRESH_CODEC_CONTROL
```

A [local combined candidate](BYTES_MODEL_CANDIDATE.md) now passes finite native controls, but its logical dependency review remains incomplete. It is not adopted by any production proof.
