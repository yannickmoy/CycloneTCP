# Initialization assertions around the return in ipv4FindHole

Two assertions were added, without changing executable C:

```c
tmp = netBufferAt((NetBuffer *) &frag->buffer, frag->headerLen + offset,
   sizeof(Ipv4HoleDesc));
/*@ assert tmp_initialized: \initialized(&tmp); */

/*@ assert result_bytes_initialized:
   tmp == \null || \initialized((uint8_t *)tmp + (0 .. sizeof(Ipv4HoleDesc)-1));
*/

/*@ assert result_typed_initialized:
   tmp == \null || \initialized(tmp);
*/
return tmp;
```

Independent WP proves **21/23 goals**. Both new assertions remain unknown:
`bytes_ipv4FindHole_assert_tmp_initialized` and
`bytes_ipv4FindHole_assert_result_typed_initialized`.
The existing byte-range assertion still proves with Alt-Ergo. The later RTE
initialization guard at the return and the typed initialization postcondition
now prove with Qed using the intermediate assertions. This moves the remaining
proof obligations to the assertions; it does not establish a full proof.

The saved-Eva context attempt also remains unproved. Native compilation,
Frama-C parsing and the approved executable-baseline/frozen-input checks pass.
Cumulative proved-function counts are unchanged. The
[result record](ipv4-hole-init-cuts-results.json) contains source hashes and
focused goal results; the [incremental patch](ipv4-hole-init-cuts.patch) contains
only the two new assertions. The [previous run](IPV4_HOLE_BYTE_INIT.md) is
retained as historical evidence.

## Replay and GUI

From the CycloneTCP root:

```sh
python3 proof/frama-c/codebase/verify_codebase.py \
  --all-codebase --individual \
  --selection-file proof/frama-c/codebase/ipv4-hole-assertions-selection.json \
  --out proof/frama-c/codebase/out-ipv4-hole-init-cuts \
  --jobs 1 --wall-timeout 120 --diagnostic-wall-timeout 120 --timeout 5 \
  --eva-timeout 10 --context-wp-timeout 30
```

The run uses Eva before independent WP, the Bytes model, the local string model
without `non_escaping`, and Qed/Alt-Ergo/Z3/CVC5. Its nonzero exit reports the
unresolved assertions. Use a new output directory to preserve previous runs.

Open the independent WP attempt with the saved configuration:

```sh
python3 proof/frama-c/gui.py \
  proof/frama-c/codebase/out-ipv4-hole-init-cuts/ipv4__ipv4_frag.c/ipv4FindHole/command.txt
```
