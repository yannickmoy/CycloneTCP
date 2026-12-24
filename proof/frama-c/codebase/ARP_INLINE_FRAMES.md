# Direct comprehensions for ARP write frames

Replacing the set-valued logic functions with comprehensions directly in the
`assigns` clauses removes both `Concretization for comprehension sets not
implemented yet` and `Undefined symbol 'L_arpQueuedBuffers'` from the affected
proofs. The remaining obligations reach the provers. None of the three functions
has a complete proof yet.

## Changes

`arpEnable`, `arpFlushCache` and `arpFlushQueuedPackets` now describe queued
buffers' chunk counts and chunk descriptors directly in their function frames,
dependencies and loop frames. The unused logic functions were removed from
`arp_cache.h`.

The rewrite retains the previous write locations and dependencies, null/enable
guards, feature conditions, and actual queue/chunk counts. Loop frames explicitly
retain the function-entry pointer values, states and counts, so the footprint
does not shrink when packets are released. No preconditions were added, no
callee guarantees strengthened, and no executable C changed.

## Results

The first run uses the same limits as the preceding experiment: independent WP
25 seconds, Eva 40 seconds, combined WP 35 seconds, and 2 seconds per prover.
The portfolio is Qed, Alt-Ergo, Z3 and CVC5, with Bytes and the existing local
string model without `non_escaping`.

| Function | Previous combined WP | Direct-comprehension combined WP | Target properties after the rewrite |
| --- | --- | --- | --- |
| `arpEnable` | 9/10; goal export failed | 9/10; remaining goal times out | 20 Valid, 1 Unknown frame |
| `arpFlushCache` | 9/19 | Wall timeout after scheduling 19 goals | No completed combined property report |
| `arpFlushQueuedPackets` | 8/14 | 11/14 | 18 Valid, 2 Unknown, 2 partially proven |

Independent WP reaches the 25-second wall limit for all three functions. Raw Eva
completes with all its target properties Valid: 18 for `arpEnable`, 12 for
`arpFlushCache`, and 18 for `arpFlushQueuedPackets`. The constructed entry context
is unchanged: it includes an optional queued heap buffer with zero or one heap
chunk, not arbitrary packet queues and memory layouts. These results do not
establish unrestricted callee contracts or independently certify `\from` clauses.

The `arpFlushQueuedPackets` obligations still open are loop frame part 3, exit
frame part 3, and loop-variant decrease. For `arpEnable`, the remaining goal is
`bytes_arpEnable_assigns_normal_part4`, checking the call effect of
`arpFlushCache` against the caller's entry-state frame. Its printed formula
contains quantified inclusion and preservation conditions for the queued-buffer
locations; the former undefined-symbol error is absent.

Two additional attempts selected only `arpEnable`'s frame goals from the saved
Eva state: a 10-second prover limit, and that same limit with
`-wp-unfold-assigns 1`. Both completed at 7/8 selected goals, with the same call
frame unresolved. These diagnostics are not separate complete-function proofs.

The final native-token checks and both file-profile comparisons pass. Run inputs
were frozen and checked before/after. The incremental patch passes reverse-apply
checking, `git diff --check` passes, and both GUI commands below pass `--print`
validation. No cumulative proof counts are updated.

See [arp-inline-results.json](arp-inline-results.json) for the source-bound run
and diagnostic records, and [arp-inline.patch](arp-inline.patch) for the patch
relative to the preceding write-frame task. Raw `out-*` outputs remain ignored.

## Replay

From the repository root:

```sh
export PATH="$PWD/../.proof-tools/bin:$HOME/.opam/default/bin:$PATH"
python3 proof/frama-c/codebase/verify_codebase.py \
  --all-codebase --individual \
  --selection-file proof/frama-c/codebase/arp-inline-selection.json \
  --out proof/frama-c/codebase/out-arp-inline-human \
  --jobs 1 --prover-jobs 1 --wall-timeout 25 --diagnostic-wall-timeout 25 \
  --timeout 2 --eva-timeout 40 --context-wp-timeout 35 \
  --contract-interfaces --context-after-proved
```

Open the retained Eva state and rerun WP for `arpEnable`:

```sh
python3 proof/frama-c/gui.py \
  proof/frama-c/codebase/out-arp-inline/ipv4__arp.c/arpEnable/eva/arpEnable/combined/command.txt
```

For `arpFlushQueuedPackets`, use:

```sh
python3 proof/frama-c/gui.py \
  proof/frama-c/codebase/out-arp-inline/ipv4__arp_cache.c/arpFlushQueuedPackets/eva/arpFlushQueuedPackets/combined/command.txt
```

After replaying elsewhere, substitute that run's output directory.
