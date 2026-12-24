# ARP queued-buffer write frames

The subsequent [direct-comprehension rewrite](ARP_INLINE_FRAMES.md) removes the
translation limitation described below. This report preserves the earlier run.

The missing `assigns` clauses are now present in `arpEnable`, `arpFlushCache`,
`arpFlushQueuedPackets`, `netBufferFree`, `netBufferSetLength`, `memPoolFree`, and
`memPoolAlloc`. Each function frame has explicit `\from` dependencies. Executable
production C is unchanged.

## Effects and scope

The ARP frames describe the enable flag, cache state/timestamp/queue-size fields,
queued buffers' chunk counts and descriptors, and Frama-C's allocator ghost state
`__fc_heap_status`. The allocation path also permits `__fc_errno` to change;
the release-only path does not. Shared set-valued logic functions in
`ipv4/arp_cache.h` describe queued buffers and descriptors using their actual
queue/chunk counts. They include only incomplete ARP entries, whose queues the
implementation flushes. Loop frames retain the entry-time footprint even when
the implementation changes counts and states.

The frames are guarded for the selected no-RTOS, heap-backed implementation.
ARP clauses additionally require no state-change hook and the bare-metal clock
backend; core memory clauses require tracing below debug level. Other allocator,
RTOS, clock, and hook implementations need their own effects review. These guards
do not disable production features. The verified profile already selects these
implementations.

The buffer contracts also state valid descriptor capacity and initialized count
metadata. These are caller obligations. They do not establish heap ownership or
the `free()` requirement that a released pointer be freeable. No new allocation
or deallocation guarantees are claimed, and no new `allocates`/`frees` clauses
were added.

The proof runner exports the memory-function definition contracts to modular
callers and gives release helpers the existing `arpEnable` Eva harness. This
harness retains null input, enable/disable, all ARP states, allocation failures,
and optionally one queued heap buffer with zero or one 16-byte heap chunk.
Multiple pending packets, arbitrary multipart buffers and other alias/storage
arrangements remain outside that context. `netBufferSetLength` is reached only
with length zero. `memPoolAlloc` uses a separate generated entry context.

## Validation

The final seven-function run completed with frozen inputs and passed the native
token comparison and all three file-profile checks. The proof-runner regression
suite passed 28 tests and 12 subtests. The GUI command below passed `--print`
validation. Provers were Qed, Alt-Ergo, Z3 and CVC5, using Bytes and the existing
local string model without `non_escaping`.

| Function | Independent WP | Eva+WP in recorded context |
| --- | --- | --- |
| `arpEnable` | 29/33 goals | 20 Valid properties; 1 Unknown frame; 9/10 WP goals |
| `arpFlushCache` | 17/34 goals | 12 Valid, 4 Unknown properties; 9/19 WP goals |
| `arpFlushQueuedPackets` | Wall timeout | 18 Valid, 2 Unknown, 2 partially proven properties; 8/14 WP goals |
| `netBufferFree` | 10/10 modular goals, unreviewed/conditional | 7 Valid properties; 6/6 WP goals |
| `netBufferSetLength` | Wall timeout | Wall timeout |
| `memPoolFree` | 6/7 goals; `freeable` precondition remains | 6 Valid properties; 4/4 WP goals |
| `memPoolAlloc` | Wall timeout | 7 Valid properties; 8/8 WP goals |

Independent runs had a 25-second wall limit, combined WP a 35-second wall limit,
and each prover a 2-second limit. In `arpEnable`, all 20 previously checked
properties remain Valid; the added frame contributes the new Unknown property.
Missing-`assigns` warnings no longer block that attempt. The explicit `\from`
clauses have not been independently certified by a From analysis.

See [arp-assigns-results.json](arp-assigns-results.json) for source-bound results
and [arp-assigns.patch](arp-assigns.patch) for the incremental annotation and
runner patch. This follow-up does not update cumulative codebase proof totals.

The new ARP footprints expose a WP limitation: the log reports
`Concretization for comprehension sets not implemented yet`, followed by
`Undefined symbol 'L_arpQueuedBuffers'` when exporting the remaining frame goal
to the external provers. The goal remains unproved; the warning is not an
automatic analysis blocker. Removing the queued-buffer locations would omit
real writes and would not be a valid fix.

The helper proofs still need ownership/precondition propagation, preservation
invariants and termination/frame reasoning. Success of a caller using a callee
contract is conditional on that contract; context-only success does not prove
the contract for arbitrary allowed inputs.

`netBufferFree` contains only calls, so its independent run schedules callee
preconditions and frame obligations but no direct RTE guards. Its profile now
explicitly allows that legitimate zero-direct-RTE case. It remains unreviewed
for full-contract certification; this setting does not certify its callees.

## Replay

From the repository root:

```sh
export PATH="$PWD/../.proof-tools/bin:$HOME/.opam/default/bin:$PATH"
python3 proof/frama-c/codebase/verify_codebase.py \
  --all-codebase --individual \
  --selection-file proof/frama-c/codebase/arp-assigns-selection.json \
  --out proof/frama-c/codebase/out-arp-assigns-human \
  --jobs 1 --prover-jobs 1 --wall-timeout 25 --diagnostic-wall-timeout 25 \
  --timeout 2 --eva-timeout 40 --context-wp-timeout 35 \
  --contract-interfaces --context-after-proved
```

Open the saved Eva state and rerun WP for `arpEnable`:

```sh
python3 proof/frama-c/gui.py \
  proof/frama-c/codebase/out-arp-assigns-final/ipv4__arp.c/arpEnable/eva/arpEnable/combined/command.txt
```

Raw `out-*` directories remain ignored. After replaying elsewhere, use that
run's output directory in the GUI command.
