# Separating validity and initialization in ipv4FindHole

The subsequent [byte-range assertion](IPV4_HOLE_BYTE_ASSERT.md) proves with Qed.
It introduces a local return temporary and reaches 18/20 goals, with separate
pointee- and pointer-variable-initialization obligations still open. The results
below describe the preceding annotation-only diagnostic.

The new diagnostic annotations isolate **initialization of the returned
`Ipv4HoleDesc`** as the remaining unproved property. Writability is proved.

| Property | Independent WP result |
|---|---|
| `writable_chunks_at_call` | Proved by Alt-Ergo |
| `initialized_chunks_at_call` | Proved by Alt-Ergo |
| `result_valid` | Proved by Alt-Ergo |
| `result_initialized` | Unproved |

The full function attempt closes **17/18** obligations. Its remaining goal is
`bytes_ipv4FindHole_ensures_result_initialized`:

```c
ensures result_initialized:
  \result == \null || \initialized(\result);
```

The two assertions immediately before the return check the writable and
initialized chunk predicates on the actual `(NetBuffer *)&frag->buffer` view
passed to `netBufferAt`. They therefore test the antecedents of that callee's
conditional output guarantees, rather than only repeating facts about the
`Ipv4ReassemblyBuffer` view.

The function returns the call directly. To keep executable C unchanged, no
local return temporary or extra call was introduced. Instead, the original
combined postcondition was split into the equivalent named `result_valid` and
`result_initialized` clauses. These check the actual returned pointer separately.
The checked assertions are proof obligations, not assumptions waived by the
runner. Both are proved, so they do not leave a hidden assertion dependency in
the validity result.

This diagnoses the unresolved typed initialization goal; it does not establish
an actual uninitialized read or a tool bug. All other selected obligations,
including the call preconditions, are proved. The separate generated Eva/WP
attempt is not an independent full-contract certificate.

The run uses Bytes, the local string model without `non_escaping`, Eva before
WP, and Qed/Alt-Ergo/Z3/CVC5. The independent WP budget is 120 seconds per
function and five seconds per prover goal; the additional saved-Eva WP budget
is 30 seconds. The record retains the exact commands and configuration.

See the [result record](ipv4-hole-assertions-results.json) and the
[incremental annotation patch](ipv4-hole-assertions.patch). The patch is against
the state after the [buffer-predicate refactoring](BUFFER_PREDICATES.md), and is
already applied in this checkout. Noncomment C tokens are unchanged; native
compilation, Frama-C parsing and the approved executable-baseline checks pass.

From the CycloneTCP root, replay with:

```sh
python3 proof/frama-c/codebase/verify_codebase.py \
  --all-codebase --individual \
  --selection-file proof/frama-c/codebase/ipv4-hole-assertions-selection.json \
  --out proof/frama-c/codebase/out-ipv4-hole-assertions \
  --jobs 1 --wall-timeout 120 --diagnostic-wall-timeout 120 --timeout 5 \
  --eva-timeout 10 --context-wp-timeout 30
```

Open the independent proof in the GUI:

```sh
python3 proof/frama-c/gui.py \
  proof/frama-c/codebase/out-ipv4-hole-assertions/ipv4__ipv4_frag.c/ipv4FindHole/command.txt
```

In WP View, look for the four named properties from the table. The GUI command
preserves the recorded proof settings and writes its outputs to a separate
ignored directory. The runner's nonzero exit is expected while one obligation
remains unproved.
