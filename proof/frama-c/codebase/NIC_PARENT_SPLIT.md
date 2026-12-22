# Parent-chain structure separated from memory safety

The previously unproved call precondition in `ipv4DropMulticastAddr` now passes.
The structural requirement is proved by Qed; the separate pointer-safety
requirement is proved by Alt-Ergo. `nicGetPhysicalInterface` remains independently
proved. No executable C, feature configuration, harness, or memory model changed.

## Contract change

In `core/net.h`, `nicParentReachable` now follows parent links without a
`\valid_read` guard. `nicParentChain` only states that every reachable node belongs
to the interface pool. Both depend on pointer values, not the allocation map.

The new `nicParentPointersSafe` predicate retains the two null-or-object-pointer
requirements for each reachable node's `parent` and `nicDriver`. Both the getter
and multicast caller require this predicate separately, under the same nonzero
interface-count guard. Pool validity and initialization, and the initial
interface/network-context requirements, remain explicit preconditions.

This keeps pointer-safety requirements limited to reachable nodes; it does not
require anything extra of unreachable entries. The old validity guard on the
recursive step was redundant under the combined requirements: every reachable
node belongs to the valid pool. Its removal from the structural definition does
not authorize C accesses without validity. The getter's validity and initialization
invariants and returned-object guarantees have been reproved. Cycles remain allowed;
the actual traversal is bounded by the interface count.

The printed Bytes+raw obligation now uses:

```text
P_nicParentChain(memory, root, pool, count)
```

without an allocation-state argument. The separate pointer-safety predicate still
has that argument, but its preservation across local allocation is now proved.
No axiom, admitted assertion, heap-only requirement or new separation assumption
was introduced. Full getter contracts are imported using `--contract-interfaces`,
as in the preceding attempts.

## Results

| Function | Independent WP | Eva+WP target properties |
|---|---:|---:|
| `nicGetPhysicalInterface` (`Bytes`) | 63/63 | 41/41 Valid |
| `ipv4DropMulticastAddr` (`Bytes+raw`) | 19/27 | 27/27 Valid |

The getter's 63 console obligations comprise 61 scheduled JSON entries plus two
trivial termination/unreachability obligations. Its combined run closes 29/29
console obligations (27 scheduled entries plus two trivial obligations).

The multicast combined run closes **4/4 WP goals**, with no Unknown or Dead target
property. Its two quantified wrapper preconditions remain Unknown (nine others
are Valid); these are reported separately from the callee checks inside the target.
The constructed context has three initialized interfaces, arbitrary null/in-pool
parent links including cycles, null NIC drivers, fixed multicast address
224.1.2.3 and bounded filter reference counts. Real NIC and Ethernet bodies are
included. Unknown getter invariants/postconditions in that Eva report have a
separate completed independent getter proof.

A complete general multicast proof is still open. The raw combined runner status
is `unproved` because of missing effect frames for `ipv4DropMulticastAddr` and
`ethDropMacAddr`'s driver behavior. Arbitrary hardware callbacks are outside the
constructed context. Independent WP retains eight timeouts: initialization at the
interface comparison after the first Ethernet call, two preconditions of the first
Ethernet call, and five preconditions of the second. The prior parent-chain failure
is gone. No new complete function certificate or cumulative proof count is added.

[Source-bound results](nic-parent-split-results.json) retain exact failed goals,
raw statuses, input/output hashes, tools and context coverage.
The [incremental annotation patch](nic-parent-split.patch) changes only three files.
Native preprocessing/token-baseline and final input-integrity checks passed;
reverse patch checking, `git diff --check`, and GUI launch preparation passed.

## Replay and GUI

From the CycloneTCP root, rerun both functions into a fresh output directory:

```sh
python3 proof/frama-c/codebase/verify_codebase.py \
  --all-codebase --individual \
  --selection-file proof/frama-c/codebase/nic-parent-predicate-selection.json \
  --out proof/frama-c/codebase/out-nic-parent-split-replay \
  --jobs 2 --prover-jobs 3 --wall-timeout 240 --timeout 3 \
  --eva-timeout 60 --context-wp-timeout 90 \
  --contract-interfaces --context-after-proved
```

The runner exits nonzero for the remaining multicast limitations. The local string
model and Eva-first setting are enabled by default; Alt-Ergo, Z3 and CVC5 remain
configured. Open the fresh multicast Eva+WP result:

```sh
python3 proof/frama-c/gui.py \
  proof/frama-c/codebase/out-nic-parent-split-1/ipv4__ipv4_multicast.c/ipv4DropMulticastAddr/eva/ipv4DropMulticastAddr/combined/command.txt
```

For WP alone:

```sh
python3 proof/frama-c/gui.py \
  proof/frama-c/codebase/out-nic-parent-split-1/ipv4__ipv4_multicast.c/ipv4DropMulticastAddr/command.txt
```

For the getter's independent proof:

```sh
python3 proof/frama-c/gui.py \
  proof/frama-c/codebase/out-nic-parent-split-1/core__nic.c/nicGetPhysicalInterface/command.txt
```

The Qed-only printed diagnostic is in `out-nic-parent-split-qed`. Earlier saved
Eva projects contain the old predicate definition; use these new commands to
inspect the split contracts.
