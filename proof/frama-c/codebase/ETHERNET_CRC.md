# Ethernet CRC safety and termination

[Evidence](ethernet-crc-results.json), [annotation patch](ethernet-crc-annotations.patch).

**ethCalcCrc remains open: 31/34 independent goals for the bitwise implementation and 20/24 for the optional table implementation.** The remaining goals concern input-byte initialization, access validity and pointer validity; the table branch also leaves its index bound open. Typed reports incompatible signed/unsigned byte-pointer views through the void input parameter. Region aborts in unrelated string axioms before producing a report. No alternate memory model is adopted.

The contract retains the full 64-bit size_t domain. The 32-bit loop counter addresses at most UINT_MAX+1 input bytes; only that prefix must be readable and initialized. Termination is guaranteed when length <= UINT_MAX. Larger lengths can wrap the counter indefinitely. No huge allocation or nonterminating native call is executed. NULL and one-past pointers remain allowed for zero length.

Both implementations now prove the empty-input result and all conditional-termination goals. The empty-input loop invariant preserves the initial accumulator only when length is zero, so it does not falsely constrain an oversized loop after counter wrap. The existing per-target -wp-variant-with-terminates option supplies the termination hypothesis to loop variants. A matched negative control rejects unconditional termination at the outer variant while the genuine conditional control passes all four selected goals. The earlier unguarded comparison is retained as a failed diagnostic, not counted as a successful control.

The original callers pass 14/14 and 9/9 supplemental WP goals, with 52 and 46 Valid selected properties respectively; each retains one Unknown From clause. All eight caller assertions pass in both profiles. Explicit indirect input-byte/table terms help the installed From validator but repeat locations already permitted as direct dependencies; this is a validator workaround rather than a different dependency theorem. Separate constant-length call sites for all lengths 0..4 validate From in both profiles. Those bounded dependency controls retain one Eva-only input-frame assertion Unknown and are not claimed as complete caller certificates. Variable-length controls remain Unknown.

ASan/UBSan pass 151,048 calls, 75,524 per implementation. The matrix covers every two-byte input, all 256 byte-pattern seeds, three offsets, thirteen lengths through 255, read-only data, NULL/one-past zero lengths and full input frames. The table companion extracts the exact production function/table text and enables the real feature branch. A uint64 division/parity implementation supplies a separate finite-test oracle; this is not a universal algorithm-equivalence proof.

Strict native caller builds, token/preprocessing equality for both profiles, stable hashes, 31 policy tests and 14 feature tests pass. No executable statements, installed models or shared feature selectors changed. The target remains unreviewed.

Replay from CycloneTCP into a fresh output directory:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/ethernet-crc-selection.json --out FRESH --jobs 2 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
~~~

Companion drivers: verify_ethernet_crc_{context,dependencies,fast,native,native_contexts}.py with --run FRESH --out FRESH_MODE. Exact candidate, Region, fixed-length and termination-control commands remain under out-ethernet-crc-next. Historical source/profile hashes delimit every result.
