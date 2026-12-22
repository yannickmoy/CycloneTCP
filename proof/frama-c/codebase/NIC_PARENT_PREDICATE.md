# Recursive parent-chain contract

Historical result before the [structural/memory-safety split](NIC_PARENT_SPLIT.md).
The follow-up resolves the multicast parent-chain call check and reproves the
getter; use its replay commands for the current annotations.


`nicGetPhysicalInterface` now uses `nicParentChain`, defined in `core/net.h`
after the complete network types. Its recursively defined, inductive relation
`nicParentReachable(root, node)` contains the root itself and follows each
non-null parent of a readable reached interface. This describes arbitrarily
many finite parent steps and permits cycles; it does not assume an acyclic list.

For every reachable node, `nicParentChain(root, pool, count)` requires:

- membership in `pool[0 .. count-1]`;
- a null parent or `\object_pointer(node->parent)`;
- a null driver or `\object_pointer(node->nicDriver)`.

The accessor calls this predicate with the **original interface's** context
array and count. The array does not change while following parents. The existing
zero-count case is preserved: it needs no parent-chain condition because the
loop never reads a parent or driver. Whole-pool validity and initialization
remain separate requirements, supporting the initialized-return guarantee.
`ipv4DropMulticastAddr` propagates the same predicate at its call site.

The loop establishes reachability, then pool membership, then validity and
initialization. A checked assertion records reachability of the parent before
the assignment. A zero-count invariant preserves the original pointer; the
existing increasing counter and `numInterfaces - i` variant bound traversal
even for cyclic chains. No executable C was changed.

## Proof development

The first definition included initialization in the reachability step. WP then
omitted the predicate from obligations that did not track initialization. Keeping
initialization separate restored the reachability hypothesis in those goals.
An annotation-only diagnostic with simplified, reordered loop invariants closed
63/63 independent WP obligations (61 report entries plus two trivial
termination/unreachable obligations). The normal-run results below are the
certifying evidence for the final production annotations, not that copied-file
diagnostic.

The inductive reachability definition uses two positive Horn cases, with no
user axioms or admitted assertions. See the [ACSL reference, inductive predicates](https://www.frama-c.com/download/acsl.pdf)
for the least-fixed-point interpretation. Reading initialization separately also
avoids coupling the structural predicate to WP's initialization-memory tracking.

## Final results

The normal runner completed with source/input integrity and native executable
baseline checks passing, using Frama-C 33.0, x86_64, the feature-enabled profile,
`Bytes`, the local string model without `non_escaping`, and Alt-Ergo/Z3/CVC5:

| Analysis | Result |
|---|---|
| Independent WP | **63/63 obligations proved**: 61 scheduled/report entries plus two trivial obligations |
| Eva alone | 28 Valid and nine Unknown target properties |
| Eva followed by WP | **41/41 target properties Valid**; WP closes 29/29 obligations (27 report entries plus two trivial obligations) |

Both returned-object validity and initialization, array membership, the two
pointer-value checks, frames and termination are covered by the completed WP
proof. The function calls no C callees, so no unproved callee contract remains in
this proof. The independent proof assumes the stated preconditions; proving that
all production callers satisfy them remains separate work.

Eva still reports one Unknown wrapper-call requirement for the quantified chain
predicate. This is recorded as a caller obligation, not a defect in the function
proof. The combined result covers the existing constructed three-interface context,
including arbitrary in-pool/null parents and cycles; it is not substituted for the
independent proof. There are no Dead target properties in this final context.
WP's generic skipped-alignment warning and its `\aligned not yet implemented`
messages remain recorded; Eva validates the target alignment checks in this
context. No function-pointer call occurs in the accessor.

A [newer Bytes+raw retry](IPV4_DROP_BYTES_RAW_RETRY.md) records the current caller
result. The affected `ipv4DropMulticastAddr` attempt during this follow-up remains unresolved: its independent
run hit the wall limit; combined analysis has 25 Valid target properties and one
Unknown precondition of `nicGetPhysicalInterface`, with an effect-frame blocker.
That attempt used the same propagated contract before the final accessor-only
invariant ordering. It is not accepted as a caller proof.

The [source-bound record](nic-parent-predicate-results.json) preserves exact
statuses, preconditions, hashes and that caller attempt. The
[incremental patch](nic-parent-predicate.patch) applies over the preceding
NIC/multicast refinement. Production changes are ACSL only.
This adds one independent success: cumulative historical totals become 369
independent WP proofs, 201 additional context-only successes and 6,043 functions
without either accepted result. Those totals do not recertify untouched sources.

## Replay

From the CycloneTCP root, choose a fresh output directory:

```sh
python3 proof/frama-c/codebase/verify_codebase.py \
  --all-codebase --individual \
  --selection-file proof/frama-c/codebase/nic-parent-predicate-accessor-selection.json \
  --out proof/frama-c/codebase/out-nic-parent-predicate-replay \
  --jobs 1 --prover-jobs 3 --wall-timeout 120 --timeout 3 \
  --eva-timeout 60 --context-wp-timeout 90 \
  --contract-interfaces --context-after-proved
```

Open the final Eva+WP attempt:

```sh
python3 proof/frama-c/gui.py \
  proof/frama-c/codebase/out-nic-parent-predicate-final/core__nic.c/nicGetPhysicalInterface/eva/nicGetPhysicalInterface/combined/command.txt
```

For the independent WP proof:

```sh
python3 proof/frama-c/gui.py \
  proof/frama-c/codebase/out-nic-parent-predicate-final/core__nic.c/nicGetPhysicalInterface/command.txt
```

Use the replay directory in those paths after regeneration. Saved Eva states
must be regenerated after source changes. The two-function
`nic-parent-predicate-selection.json` also selects the affected IPv4 caller for
a fresh retry, without assuming that it is proved.
