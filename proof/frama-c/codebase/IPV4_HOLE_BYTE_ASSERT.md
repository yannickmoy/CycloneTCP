# Checking the returned byte range in ipv4FindHole

The requested intermediate assertion **proves directly with Qed**:

```c
/*@ assert result_bytes_valid:
   tmp == \null || \valid((uint8_t *)tmp + (0 .. sizeof(Ipv4HoleDesc)-1));
*/
```

The call result is stored in a local `Ipv4HoleDesc *tmp`, the assertion checks
that actual result, and the function then returns `tmp`. The call occurs once,
with the same arguments and the same return conversion as before. Both source
contracts of `netBufferAt` already contain no `\old`; entry-state references
shown by the GUI are Frama-C's normalized presentation.

## Results

The independent Bytes-model run closes **18/20 selected obligations**.

| Property | Result |
|---|---|
| `writable_chunks_at_call` | Proved |
| `initialized_chunks_at_call` | Proved |
| `result_bytes_valid` | Proved by Qed |
| `result_valid` | Proved |
| `result_initialized` | Unproved |
| RTE initialization of the local pointer `tmp` at `return tmp` | Unproved |

The two outstanding goals are:

- `bytes_ipv4FindHole_ensures_result_initialized`: initialization of the pointed-to
  `Ipv4HoleDesc`, i.e. `\initialized(\result)` when the result is nonnull.
- `bytes_ipv4FindHole_assert_rte_initialization_2`: initialization of the pointer
  variable itself, `\initialized(&tmp)`. This new guard is distinct from the
  contents of the returned memory. It matches the modular return-initialization
  obstacle illustrated by [return_initialization_probe.c](return_initialization_probe.c).

Neither outstanding goal is waived. The saved-Eva context attempt does not
establish a combined proof. The new assertion confirms byte-range writability;
it does not assert or establish byte-range initialization. No new function is
added to the cumulative proof totals.

## Refactoring and validation

This step includes a small C source refactoring to make the actual call result
available to an assertion. It is not described as an annotation-only change.
The [return-temporary patch](ipv4-hole-return-temporary.patch) contains just that
refactoring against the pinned upstream. Its SHA-256 is checked by
[`approved_baseline.py`](../approved_baseline.py); the existing source-token and
native preprocessing checks still enforce the complete expected implementation.
No code-integrity check was disabled or made to ignore arbitrary changes.

A native comparison with the pre-refactoring snapshot produces **identical
`ipv4FindHole` assembly at GCC `-O2`** in the recorded feature configuration.
Native compilation, Frama-C parsing and the approved executable-baseline/frozen
input checks pass. The [full incremental patch](ipv4-hole-byte-assert.patch)
includes the new assertion and temporary, and is already applied in the checkout.
The [machine-readable record](ipv4-hole-byte-assert-results.json) preserves the
proof, source and patch hashes, focused goal results and assembly comparison.

## Replay and GUI

From the CycloneTCP root:

```sh
python3 proof/frama-c/codebase/verify_codebase.py \
  --all-codebase --individual \
  --selection-file proof/frama-c/codebase/ipv4-hole-assertions-selection.json \
  --out proof/frama-c/codebase/out-ipv4-hole-byte-assert \
  --jobs 1 --wall-timeout 120 --diagnostic-wall-timeout 120 --timeout 5 \
  --eva-timeout 10 --context-wp-timeout 30
```

The configuration retains the Bytes model, local string model without
`non_escaping`, Eva before independent WP, and Qed/Alt-Ergo/Z3/CVC5. The nonzero
runner exit records the two unproved goals. Use a new output directory to
preserve earlier runs.

```sh
python3 proof/frama-c/gui.py \
  proof/frama-c/codebase/out-ipv4-hole-byte-assert/ipv4__ipv4_frag.c/ipv4FindHole/command.txt
```

Select `result_bytes_valid` to inspect the new Qed proof. The two unresolved
initialization properties are separate entries in WP View.
