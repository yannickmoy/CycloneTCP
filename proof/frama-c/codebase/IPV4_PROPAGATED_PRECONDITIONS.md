# Propagated preconditions: Auto-IP stop and IGMP predicate

Both functions now have independent WP proofs in the documented IPv4 profile:

| Function | Independent WP | Eva+WP target properties |
|---|---:|---:|
| `autoIpStop` | 22/22 | 20/20 Valid |
| `ipv4TrapIgmpPacket` | 24/24 | 11/11 Valid |

The final runner completed both attempts, checked unchanged inputs and verified
native preprocessing against the approved executable baseline. Changes to the
four production C/header files are annotations only. Cumulative totals become
**368 independent WP**, **201 additional context-only successes**, and **6,044
with neither**. IPv4 now has **57 independent**, **two context-only**, and **51
remaining** functions. New preconditions are still obligations on callers; this
follow-up does not prove every caller satisfies them.

## `autoIpStop`

The proposed conditional precondition is present in declaration and definition:

```c
requires context == \null || \valid(context->netContext);
```

By itself, it closed the previously unknown `netLock` precondition in the combined
run: all 14 target properties became Valid. The missing write-frame warning remained,
and independent WP timed out after reporting an unresolved initialization check.
That diagnostic attempt is retained in the result record.

The complete contract also requires, conditionally on non-null `context`, writable
context storage and initialization of the `netContext` pointer. It does not require
initialization of unrelated fields or structure padding. Separate null/non-null
behaviors state no writes on the null error path and writes only to `running` and
`state` on the active path.

The precise frame, termination and no-exit clauses are guarded by the selected
no-RTOS, trace-disabled configuration. The proof includes and inlines the actual
`netLock`, `netUnlock`, `osAcquireMutex`, and `osReleaseMutex` implementations.
This discharges those dependencies instead of assuming stronger lock contracts.
No claim is made for RTOS locking or enabled trace output under this write frame.

## `ipv4TrapIgmpPacket`

The original unknown property was a generated memory-read obligation for
`header->fragmentOffset`. It is evaluated before any branch, so its requirement
belongs unconditionally in the function contract. This is a header-read obligation;
`swapInt16` itself receives a scalar value.

The final contract states readable, initialized storage for the three fields read:
`fragmentOffset`, `destAddr`, and `protocol`. Its return dependency clause lists
those fields and the header pointer; it has no memory write effects.

An initial `\valid_read(header)` version proved in Eva+WP but left two independent
field-read validity goals unresolved. Replacing it with explicit `\valid_read`
requirements for the fields closed those goals. The header type has a flexible
array member, and WP reported an undefined array size in that attempt; the
field-specific contract avoids relying on the unsuccessful whole-object inference.

The real `swapInt16` body from the pinned Common dependency is included and inlined
in both analyses. The missing endian-helper specification therefore no longer
blocks this target, and no generated endian contract is assumed.

## Replay and evidence

- [Result record](ipv4-propagated-preconditions-results.json), including the final
  proof, input hashes, both earlier diagnostics, scope and dependency treatment.
- [Incremental annotation patch](ipv4-propagated-preconditions.patch).
- [Exact selection](ipv4-propagated-preconditions-selection.json).

From the project root, use a fresh output directory:

```sh
python3 proof/frama-c/codebase/verify_codebase.py \
  --individual \
  --selection-file proof/frama-c/codebase/ipv4-propagated-preconditions-selection.json \
  --out proof/frama-c/codebase/out-ipv4-propagated-preconditions-replay \
  --jobs 2 --wall-timeout 90 --timeout 3 --eva-timeout 30 \
  --context-wp-timeout 45 --contract-interfaces --context-after-proved
```

The saved final Eva+WP attempts can be opened individually:

```sh
python3 proof/frama-c/gui.py \
  proof/frama-c/codebase/out-ipv4-propagated-preconditions-fields/ipv4__auto_ip.c/autoIpStop/eva/autoIpStop/combined/command.txt

python3 proof/frama-c/gui.py \
  proof/frama-c/codebase/out-ipv4-propagated-preconditions-fields/ipv4__ipv4_misc.c/ipv4TrapIgmpPacket/eva/ipv4TrapIgmpPacket/combined/command.txt
```

For independent WP, use each function's outer `command.txt`. Loaded Eva states do
not incorporate later edits; regenerate Eva before validating another change.
