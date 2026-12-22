# Initialized Eva context for ipv6FindHole

The [calling context](contexts/ipv6_find_hole.c) applies the
[IPv4 approach](IPV4_HOLE_EVA_CONTEXT.md) to `Ipv6FragDesc` and its
`unfragPartLen` field. The runner selects it automatically for `ipv6FindHole`.
No production C or contracts were changed.

Eva reaches the function and proves its postcondition:

```c
\result == \null || (\valid(\result) && \initialized(\result))
```

All eight target call preconditions and both pre-call initialization assertions
also prove. The real `core/net_mem.c` is linked into Eva's project so it can
analyze `netBufferAt`.

| Attempt | Result |
|---|---|
| Eva on the constructed context | All 11 reported target properties valid |
| WP loading that Eva state | 5/5 remaining goals proved; all 14 target properties valid in the combined report |
| Independent WP for `ipv6FindHole` | 14/15; the returned-hole postcondition remains unknown |
| Independent WP for `netBufferAt` | 43/43 selected goals proved |

The target return is reachable; no target property is counted as proved merely
because its statement is unreachable. Eva leaves the `netBufferAt` loop
invariant `offset <= \at(offset,Pre)` unknown; its independent WP replay proves
all selected obligations, including the loop invariants.

The [result record](ipv6-hole-eva-context-results.json) preserves source hashes
and separate Eva, combined and independent results. This adds one context-only
success: cumulative counts are 363 independent WP proofs and five additional
Eva+WP context successes.

## Coverage and validation

The context initializes the fragment and every descriptor, constructs a payload
array, and uses `Frama_C_make_unknown` to supply arbitrary initialized bytes.
Each chunk points to its own array row. In this configuration the chunk count
ranges from 0 to 7, and each length independently ranges from 0 to 1536 bytes.
Every `uint16_t` offset and every unfragmentable-part length satisfying the
target's overflow precondition is covered. An early return excludes lengths
outside that precondition.

Metadata and payload initialization are checked before the call; no target
postcondition is admitted as an assumption. Coverage is restricted to this
storage layout, disjoint rows within one payload allocation, and bounded chunk
sizes. Other provenance/aliasing arrangements allowed by the contract remain
outside this result. Independent WP does not import the Eva state or acquire
the additional callee body.

The 12 proof-policy tests, native compilation, Frama-C parsing and frozen-input/
executable-baseline checks pass. Production annotation counts are unchanged.

## Replay and GUI

From the CycloneTCP root:

```sh
python3 proof/frama-c/codebase/verify_codebase.py \
  --all-codebase --individual \
  --selection-file proof/frama-c/codebase/ipv6-hole-eva-context-selection.json \
  --out proof/frama-c/codebase/out-ipv6-hole-eva-context \
  --jobs 2 --wall-timeout 120 --diagnostic-wall-timeout 120 --timeout 5 \
  --eva-timeout 30 --context-wp-timeout 30
```

The runner exits nonzero because the independent `ipv6FindHole` proof remains
incomplete. Use a new output directory to preserve previous runs.

Open the **combined Eva+WP** attempt:

```sh
python3 proof/frama-c/gui.py \
  proof/frama-c/codebase/out-ipv6-hole-eva-context/ipv6__ipv6_frag.c/ipv6FindHole/eva/ipv6FindHole/combined/command.txt
```

To inspect **Eva alone**, including the calling context:

```sh
python3 proof/frama-c/gui.py \
  proof/frama-c/codebase/out-ipv6-hole-eva-context/ipv6__ipv6_frag.c/ipv6FindHole/eva/ipv6FindHole/command.txt
```

These commands preserve the recorded configuration and local string model;
the combined attempt uses Qed/Alt-Ergo/Z3/CVC5 and the Bytes memory model.
