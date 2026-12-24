# arpEnable: concrete storage, real callees and preservation checks

This is the earlier investigation. The [write-frame follow-up](ARP_ASSIGNS.md)
adds the missing contracts and records the remaining frame-proof obligations.

The new Eva context resolves the target's previously unknown safety properties.
This is a body-level RTE result in the documented context, not a complete
full-contract proof: `arpEnable` and `arpFlushCache` still have no precise write
frames, and independent WP remains incomplete.

## Results

| Attempt | Raw Eva target properties | Combined target properties | WP goals | Remaining acceptance blockers |
| --- | --- | --- | --- | --- |
| Concrete storage, empty queues | 16 Valid | 18 Valid | 2/2 Valid | Missing frames and model separation hypothesis |
| Preservation assertions and explicit global modeling | 18 Valid | 20 Valid | 2/2 Valid | Missing frames |
| Retained context with an owned queued buffer/chunk | 18 Valid | 20 Valid | 2/2 Valid | Missing frames |

Every row has zero Unknown or Dead **target** properties. All ten harness-call
preconditions are Valid in the retained run. The two remaining WP goals close
with Qed after loading Eva; this is not an independent two-goal proof of the
whole function. Independent WP reaches the 30-second wall limit in each run.
The runner correctly retains `unproved` for the combined attempt because of
missing `assigns` specifications for `arpEnable` and `arpFlushCache`. No new full
function success is added to cumulative totals.

The [source-bound record](arp-enable-results.json) preserves tool/input/source
hashes, the three runs, raw reachability and diagnostic results. The
[incremental patch](arp-enable.patch) applies after the previous ARP dependency
refinement. Native token/profile and final input/evidence checks pass. The proof
policy/process regression suite passes 23 tests and 12 subtests.

## What changed

- Propagated the `arpFlushCache` initialization and clock-separation requirements
  to `arpEnable`, guarded by a non-null interface and `!enable`. Null input and
  the enabling-only path retain their original domain.
- Added checked assertions before the final unlock: the context pointer remains
  initialized and equal to its entry value.
- Replaced automatic pointer synthesis with a real, separate `NetInterface` and
  `NetContext`. The harness retains null/non-null arguments, both enable values,
  and every ARP state in each cache slot.
- Imported the actual ARP cache/state-change and buffer-release implementations
  for Eva, together with the existing no-RTOS clock/mutex/free implementation.
  The release functions are not replaced with stubs or assumed summaries.
- Added `-wp-alias-vars systemTicks` to this target's Bytes profile. This models
  the global in the pointer memory model and removes the implicit separation
  hypothesis previously emitted for the entire interface allocation. It does
  not suppress warnings or add an assumption.

The initial context had empty queues. The retained context also allows slot zero,
when incomplete, to own one queued heap-allocated `NetBuffer`, with zero or one
16-byte heap-allocated chunk. Allocation failure paths remain. Other queues are
empty. Eva reaches the actual `netBufferFree`, `netBufferSetLength`, `memPoolFree`,
`osFreeMem` and libc `free` path. Both preservation assertions remain Valid.

This scope does not cover multiple pending packets, arbitrary queue ownership,
larger/multipart buffers, other aliasing/storage arrangements, hardware or RTOS
configurations. Enabling/null-input paths may retain allocations in the harness;
this experiment establishes no leak-freedom property.

Executable production C is unchanged. The previously added `arpChangeState`
dependency clauses are retained unchanged by this task.

## Why independent WP still needs work

A diagnostic prints the `net_context_preserved` assertion independently of Eva.
On the disabling path the goal compares the old context pointer with a read from
a fresh, unconstrained memory state after `arpFlushCache`. Its contract provides
no frame relating that state to the pre-call memory, so a preservation assertion
alone cannot establish the missing effect guarantee. The enabling path has only
a write to a distinct interface field; its byte-model obligation is also not
closed by Qed alone. That diagnostic does not establish that SMT cannot prove
this latter case.

WP's write-effect checking must account for writes to queued buffers' chunk
descriptors before deallocation, in addition to the ARP cache fields. The next modular-proof step is to specify
buffer ownership, validity, write and deallocation effects through
`arpFlushQueuedPackets` and `netBufferFree`, then propagate a justified frame to
`arpFlushCache` and `arpEnable`. The successful concrete execution analysis is not
a certificate for unrestricted versions of these callee contracts.

## Replay

From the repository root:

```sh
export PATH="$PWD/../.proof-tools/bin:$HOME/.opam/default/bin:$PATH"
python3 proof/frama-c/codebase/verify_codebase.py \
  --all-codebase --individual \
  --selection-file proof/frama-c/codebase/arp-enable-selection.json \
  --out proof/frama-c/codebase/out-arp-enable-human \
  --jobs 1 --prover-jobs 1 --wall-timeout 30 --diagnostic-wall-timeout 30 \
  --timeout 3 --eva-timeout 45 --context-wp-timeout 45 \
  --contract-interfaces --context-after-proved
```

Open the final saved Eva state and rerun WP:

```sh
python3 proof/frama-c/gui.py \
  proof/frama-c/codebase/out-arp-enable-packet-final/ipv4__arp.c/arpEnable/eva/arpEnable/combined/command.txt
```
