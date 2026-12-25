# Bytes model candidate: native controls pass, logical review remains open

[Evidence index](bytes-model-candidate-results.json), [unaccepted patch](bytes-model-candidate.patch), [reproducible candidate builder](prepare_bytes_candidate.py), [theory review driver](verify_bytes_candidate_theory.py).

A local copy corrects the two previously recorded discrepancies: upper-half unsigned 128-bit codec weights/divisors, and the copy function's starting destination block and source-slice endpoint. Fifteen copy-separation proof hints use the corrected endpoint too. No lemma declaration was removed and no axiom was added. Installed files are unchanged. The published builder reproduces the candidate and every copied library file byte for byte.

The candidate passes Why3 type checking. Strict literal-definition/native comparisons find zero codec mismatches, including zero, every individual 128-bit bit, and width-boundary maxima. The installed model retains 132 encoding, 65 decoding and 133 round-trip mismatches among its 134 unsigned 128-bit controls. Lower-width controls remain unchanged.

For copying, the installed definition matches 62 and mismatches 120 of 182 controls. The candidate matches all 182, including zero length, nonzero offsets, separate blocks, and same-block snapshot copies. The native oracle uses memmove; its overlapping cases check the mathematical copy operation and do not authorize overlapping C structure assignments or memcpy calls. Earlier native aggregate-assignment controls remain recorded in the original copy investigation.

The full seven-module Why3 attempt reports **237 Valid obligations and 176 timeouts**. Offset has no obligations. These Valid results use imported facts, including dependencies whose proofs remain open; they are not a completed model certificate. Targeted Z3 codec retries report four memory-limit failures and one timeout. A ten-second CVC5 retry of the 128-bit codec round trip also times out. In a separate arithmetic-only diagnostic, the unsigned 32-bit decomposition proves, while 64/128-bit versions time out; this does not discharge the model's corresponding obligations.

The candidate is **not accepted or selected for any production proof**. In particular, IPv6 filter deletion remains open. Finite controls and type checking do not establish consistency, and no existing Bytes result is recertified. Big-endian models are not repaired or certified by this little-endian candidate.

Replay from the CycloneTCP root with fresh directories:

```sh
python3 proof/frama-c/codebase/prepare_bytes_candidate.py --out FRESH_CANDIDATE
python3 proof/frama-c/codebase/verify_bytes_codec_model.py --theory FRESH_CANDIDATE/wp/why3/frama_c_wp/membytes_le.mlw --expect match --out FRESH_CODEC
python3 proof/frama-c/codebase/verify_bytes_copy_candidate.py --theory FRESH_CANDIDATE/wp/why3/frama_c_wp/membytes_le.mlw --expect match --out FRESH_COPY
python3 proof/frama-c/codebase/verify_bytes_candidate_theory.py --candidate FRESH_CANDIDATE --config PROOF_RUN/why3.conf --out FRESH_THEORY --jobs 2 --timeout 2
```

The original-model controls, exact prover commands, hashes, logs, unresolved goals and scoped arithmetic probes are indexed above. The review driver records failures and does not promote the candidate.
