# Initialized Eva context for ipv4FindHole

The [calling context](contexts/ipv4_find_hole.c) constructs a local fragment and
backing storage for its chunks. Eva now reaches `ipv4FindHole` and proves both
`tmp_initialized` (`\initialized(&tmp)`) and `result_typed_initialized`
(`tmp == \null || \initialized(tmp)`). The existing byte-range assertion also
proves. All eight call preconditions are valid.

| Attempt | Result |
|---|---|
| Eva on the constructed context | All 20 reported target properties valid |
| WP loading that Eva state | 5/5 remaining goals proved; all 23 target properties valid in the combined report |
| Independent WP for `ipv4FindHole` | 21/23; both new initialization assertions still unknown |
| Independent WP for `netBufferAt` | 43/43 selected goals proved |

The target return is reachable with both null and non-null results possible.
No target property is accepted merely because its statement is unreachable.
Eva leaves one loop invariant in `netBufferAt` unknown; the independent WP
replay of that function proves its obligations, including the loop invariants.
The [machine-readable record](ipv4-hole-eva-context-results.json) preserves the
source/configuration hashes and the separate Eva, combined and independent
results. The cumulative totals become 363 independent WP proofs and four
additional context-only Eva+WP successes.

## Construction and coverage

The old wrapper asked Eva to synthesize a fragment containing pointers to
unspecified storage. Its initial state did not satisfy buffer initialization,
so the target was unreachable. The new context instead:

- Zero-initializes the fragment, including every chunk descriptor.
- Allocates a payload array with one row per descriptor: seven rows of 1536
  bytes in the selected feature configuration.
- Uses Frama-C's `Frama_C_make_unknown` specification to give the payload
  arbitrary **initialized** byte values.
- Points each descriptor at its row, chooses a chunk count from 0 to 7, and
  independently chooses each length from 0 to 1536.
- Accepts every `uint16_t` offset and every header length satisfying the
  target's overflow precondition; an early return excludes other header lengths.
- Checks metadata and payload initialization immediately before the call.

These pre-call checks are assertions, not admitted assumptions. The context
does not assume either assertion inside `ipv4FindHole` or its postcondition.
The real `core/net_mem.c` is linked into Eva's project so it can analyze
`netBufferAt`, rather than rely only on its pointer-return specification.

Coverage is limited to this constructed memory layout: disjoint rows within
one payload allocation, with bounded chunk sizes and initialized bytes.
Other allocation/provenance/aliasing arrangements allowed by the contract are
not covered. This is a context-specific result, not a full-contract WP proof.

The runner selects this context automatically for `ipv4FindHole`. It records
the context path, hash, extra unit and coverage limits. The independent WP
command is unchanged and does not load Eva's state or acquire the extra body.
Production C and contracts are unchanged by this step. The 12 proof-policy
tests pass, including the check that Eva-only extra units do not enter the
independent WP command. Native compilation, parsing and frozen-input/executable
baseline checks also pass.

## Replay and GUI

From the CycloneTCP root, rerun both functions:

```sh
python3 proof/frama-c/codebase/verify_codebase.py \
  --all-codebase --individual \
  --selection-file proof/frama-c/codebase/buffer-predicate-selection.json \
  --out proof/frama-c/codebase/out-ipv4-hole-eva-context \
  --jobs 1 --wall-timeout 120 --diagnostic-wall-timeout 120 --timeout 5 \
  --eva-timeout 30 --context-wp-timeout 30
```

The runner still exits nonzero because the independent `ipv4FindHole` attempt
remains unproved. Use a new output directory to preserve previous runs.

Open the **combined Eva+WP** attempt, loading the saved Eva state:

```sh
python3 proof/frama-c/gui.py \
  proof/frama-c/codebase/out-ipv4-hole-eva-context/ipv4__ipv4_frag.c/ipv4FindHole/eva/ipv4FindHole/combined/command.txt
```

To rerun and inspect **Eva alone**, including the context setup:

```sh
python3 proof/frama-c/gui.py \
  proof/frama-c/codebase/out-ipv4-hole-eva-context/ipv4__ipv4_frag.c/ipv4FindHole/eva/ipv4FindHole/command.txt
```

Both commands preserve the recorded feature configuration and local string
model. The combined attempt uses Qed/Alt-Ergo/Z3/CVC5 and the Bytes memory model.
