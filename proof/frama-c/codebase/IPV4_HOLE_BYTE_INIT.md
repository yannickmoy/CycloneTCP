# Checking byte-range initialization in ipv4FindHole

The intermediate assertion now states initialization of the pointed-to bytes:

```c
/*@ assert result_bytes_initialized:
   tmp == \null || \initialized((uint8_t *)tmp + (0 .. sizeof(Ipv4HoleDesc)-1));
*/
```

This replaces the previous validity assertion and **proves with Alt-Ergo**.
The correction changes annotations only; the existing local temporary remains.

Independent WP proves **18/20 goals**. Both chunk-property assertions and the
returned-pointer validity postcondition also prove. Two goals remain unknown:

- `bytes_ipv4FindHole_ensures_result_initialized`: initialization of the typed
  pointed-to `Ipv4HoleDesc`, `\result == \null || \initialized(\result)`.
- `bytes_ipv4FindHole_assert_rte_initialization_2`: initialization of the local
  pointer variable itself, `\initialized(&tmp)`, at `return tmp`.

Thus the byte-range fact is established, but the current proof does not finish
the typed initialization postcondition. The separate pointer-variable guard
also remains open. Neither is waived. The saved-Eva context attempt contains
dead properties and an unknown postcondition; it is not counted as a combined
success. Cumulative proved-function counts are unchanged.

Native compilation, Frama-C parsing and the executable-baseline/frozen-input
checks pass. The [incremental patch](ipv4-hole-byte-init.patch) and
[source-bound result record](ipv4-hole-byte-init-results.json) retain the exact
correction, hashes and focused goal results. The preceding
[validity experiment](IPV4_HOLE_BYTE_ASSERT.md) remains historical evidence.

## Replay and GUI

From the CycloneTCP root:

```sh
python3 proof/frama-c/codebase/verify_codebase.py \
  --all-codebase --individual \
  --selection-file proof/frama-c/codebase/ipv4-hole-assertions-selection.json \
  --out proof/frama-c/codebase/out-ipv4-hole-byte-init \
  --jobs 1 --wall-timeout 120 --diagnostic-wall-timeout 120 --timeout 5 \
  --eva-timeout 10 --context-wp-timeout 30
```

This retains Eva before independent WP, the Bytes model, the local string model
without `non_escaping`, and Qed/Alt-Ergo/Z3/CVC5. The runner exits nonzero because
two goals remain unproved. Use a new output directory to preserve previous runs.

Open the independent WP attempt with its recorded configuration:

```sh
python3 proof/frama-c/gui.py \
  proof/frama-c/codebase/out-ipv4-hole-byte-init/ipv4__ipv4_frag.c/ipv4FindHole/command.txt
```

Select `result_bytes_initialized` in WP View to inspect the proved assertion.
