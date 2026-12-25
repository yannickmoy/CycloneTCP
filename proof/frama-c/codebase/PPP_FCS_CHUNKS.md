# Chunked PPP checksum: unresolved memory-model boundary

[Evidence](ppp-fcs-chunks-results.json), [candidate annotation patch](ppp-fcs-chunks-annotations.patch), [caller replay](verify_ppp_fcs_chunks_context.py), [native comparison](verify_ppp_fcs_chunks_native.py).

`pppCalcFcsEx` remains **unproved and unregistered**. Independent Typed WP schedules 65 goals but reaches the 120-second wall limit without a completed proof report. Its log contains incompatible signed/unsigned byte-pointer casts around the generic payload pointers, void-object and undefined flexible-array-size warnings, and Why3 `unbound variable in of_term` translation failures. These are not accepted model assumptions. A fresh Qed-only diagnostic produces a complete **35/65** schedule; the 30 open identifiers are retained in the evidence.

The caller replay closes **13/24 supplemental goals**, with 99 Valid, 11 Unknown and three Partially proven selected properties. All selected paths remain reachable; no Dead result is counted as positive evidence. Region aborts during library-logic translation with `Attempt to load int without region`. The separately documented Bytes-model defects remain unresolved, so no Bytes result is substituted for a proof.

The candidate contract covers safety, termination, no memory writes and a zero checksum for zero requested length or zero chunk count. It does not claim a universal exact nonempty checksum value. The buffer header and chunk count must be readable and initialized. Nonempty requests require readable descriptor storage, initialized addresses and lengths, readable payload storage, and initialization only of the requested slices. Descriptor `size` and buffer `maxChunkCount` remain unrestricted and may be unwritten. Zero length permits unwritten descriptor metadata even with the maximum chunk count. Requests may skip chunks or extend past the available data; no arbitrary offset/length cap is added. The declaration and definition match.

Candidate loop annotations track the remaining chunks and bytes, the requested initialized slice, and the inner remaining readable/initialized span. Six body assertions expose slice, mask and XOR facts. Their statuses remain in the failed schedules; none is accepted as a helper theorem for other functions. The new strategy only composes existing checked range-unfolding and mask tactics. No executable C or installed memory model changed.

The caller uses a genuine allocated flexible-array object under the standard malloc/free model, avoiding descriptor-layout casts. It exercises maximum-count empty length with unwritten metadata, zero-count maximum offset/length, an empty NULL chunk, initialized subranges surrounded by unwritten prefix bytes, and beyond-end requests. Native caller types pass.

Native GCC/UBSan tests execute **3,211,267 actual calls**. They compare against a flattened, independently computed bitwise checksum over 256 byte patterns, all 64 three-chunk length layouts with lengths zero through three, and 14 offset choices by 14 requested lengths including SIZE_MAX. Extra controls cover maximum count with zero length, zero count with maximum offset/length, and the standard nine-byte check vector. Complete metadata and payload frames remain unchanged. These finite results do not resolve the formal memory-model blockers.

Native preprocessing matches the saved baseline. Input hashes remain unchanged during every completed replay. The 29 policy tests and nine feature tests pass. The independent wall-timeout record, complete Qed diagnostic, partial caller result and Region error are retained separately. This investigation adds no accepted function proof; the earlier [contiguous PPP checksum](PPP_FCS.md) remains a source-bound historical proof.

Replay from the CycloneTCP root into fresh directories:

```sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/ppp-fcs-chunks-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_ppp_fcs_chunks_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_ppp_fcs_chunks_native_contexts.py --run FRESH --out FRESH_NATIVE_CONTEXT
python3 proof/frama-c/codebase/verify_ppp_fcs_chunks_native.py --run FRESH --out FRESH_NATIVE
```
