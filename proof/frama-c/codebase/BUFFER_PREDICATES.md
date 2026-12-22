# Shared predicates for buffer contracts

The later [assertion diagnostic](IPV4_HOLE_ASSERTIONS.md) isolates the remaining
`ipv4FindHole` obligation: both chunk predicates and returned-pointer validity
prove, while typed initialization remains unproved (17/18). The results below
are the preceding predicate-refactoring snapshot.

The chunk properties in `core/net_mem.h` are now named ACSL predicates:

| Predicate | Property |
|---|---|
| `netBufferChunkMetadataReadable` | Nonnegative descriptor count and readable descriptor array |
| `netBufferChunkMetadataInitialized` | Initialized descriptor array |
| `netBufferChunksReadable` | Readable payload ranges in all active chunks |
| `netBufferChunksWritable` | Writable payload ranges in all active chunks |
| `netBufferChunksInitialized` | Initialized payload ranges in all active chunks |

They take a `ChunkDesc *` and an integer count, so both `NetBuffer` and
`Ipv4ReassemblyBuffer` can use them. Calls explicitly pass `&chunk[0]`:
ACSL does not implicitly convert an array to a pointer in a predicate argument.
These are definitions, not axioms or automatically assumed type invariants.

`netBufferAt` uses the descriptor/readability predicates as preconditions and
retains separate conditional writability and initialization postconditions.
Both its header declaration and definition carry the same contract.
`ipv4FindHole` uses the writable and initialized payload predicates in its
preconditions. Its other entry requirements, separation condition and returned
hole guarantee are retained. The change preserves the former requirements;
no writable or initialized payload requirement was imposed on every `NetBuffer`.

Only annotations in three production files changed. The incremental
[patch](buffer-predicate.patch) is against the working-tree state immediately
before this refactoring; it is already applied in this checkout.

## Proof results

Using the existing Bytes model, local string model without `non_escaping`,
Eva before WP, and Qed/Alt-Ergo/Z3/CVC5:

| Function | Independent WP | Remaining obligation |
|---|---:|---|
| `netBufferAt` | **43/43** | None |
| `ipv4FindHole` | **14/15** | `bytes_ipv4FindHole_ensures` |

The latter still needs the nonnull returned pointer to be writable and its
`Ipv4HoleDesc` contents initialized. Factoring the chunk properties does not
by itself close that typed postcondition. The generated Eva context for this
function does not establish a combined proof either. No new function is added
to the cumulative proof totals by this retry.

A first predicate combined descriptor validity and initialization. In the WP
output, that predicate was available for initialization goals but absent from
validity-only goals; `netBufferAt` then had one unproved access check. A redundant
array-validity assertion only moved the unresolved obligation to the assertion.
Splitting descriptor readability and initialization into independent predicates
restored the complete proof. The final source contains neither that temporary
assertion nor the diagnostic unfolding strategy.

The raw WP log also contains two `void object` warnings for `netBufferAt`;
these are retained in the evidence. All 43 selected obligations pass the existing
report checks, and no warning policy or proof gate was changed for this task.
Native compilation, Frama-C parsing, approved executable-baseline checks and
frozen-input checks are part of the recorded run. A separate comparison with the
pre-refactoring snapshot confirms unchanged noncomment C tokens in all three
modified production files.

The [machine-readable record](buffer-predicate-results.json) preserves the full
run, tool/configuration/source hashes and the incremental patch provenance.
Earlier reports remain historical snapshots.

## Replay

From the CycloneTCP root:

```sh
python3 proof/frama-c/codebase/verify_codebase.py \
  --all-codebase --individual \
  --selection-file proof/frama-c/codebase/buffer-predicate-selection.json \
  --out proof/frama-c/codebase/out-buffer-predicates-separated \
  --jobs 2 --wall-timeout 90 --diagnostic-wall-timeout 90 --timeout 3 \
  --eva-timeout 10 --context-wp-timeout 30
```

The runner exits nonzero while `ipv4FindHole` remains unproved. Use a new output
directory when preserving an earlier attempt. Temporary outputs are ignored by
Git; the predicates, selection, report, curated JSON and patch are versionable.

Open the independent proofs with their recorded settings:

```sh
python3 proof/frama-c/gui.py \
  proof/frama-c/codebase/out-buffer-predicates-separated/core__net_mem.c/netBufferAt/command.txt

python3 proof/frama-c/gui.py \
  proof/frama-c/codebase/out-buffer-predicates-separated/ipv4__ipv4_frag.c/ipv4FindHole/command.txt
```

For the separate saved-Eva context attempt:

```sh
python3 proof/frama-c/gui.py \
  proof/frama-c/codebase/out-buffer-predicates-separated/ipv4__ipv4_frag.c/ipv4FindHole/eva/ipv4FindHole/combined/command.txt
```
