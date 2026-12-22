# ipv4DropMulticastAddr: Bytes+raw after the parent-chain proof

Historical result before the [structural/memory-safety split](NIC_PARENT_SPLIT.md).
The follow-up resolves the multicast parent-chain call check and reproves the
getter; use its replay commands for the current annotations.


The target was already configured for `Bytes+raw`. A fresh run with the current
recursive parent-chain contract completes with **17/26 independent WP goals
proved**, nine prover timeouts, and a missing effect-frame warning. No source or
contract changes were made for this retry.

Eva has 23 Valid and one Unknown target properties. The combined Eva+WP report
has **25 Valid and one Unknown** target properties; WP closes three of four goals.
The remaining target property is the precondition at the call to
`nicGetPhysicalInterface`:

```c
interface->netContext->numInterfaces == 0 ||
   nicParentChain(interface, interface->netContext->interfaces,
      interface->netContext->numInterfaces)
```

This is an obligation inside the target, distinct from any generated wrapper
precondition. `nicGetPhysicalInterface` itself has the completed independent
[parent-chain proof](NIC_PARENT_PREDICATE.md). A proved callee still requires
its caller to establish the callee's preconditions in the selected memory model.

The independent printed goal shows the chain predicate assumed in the entry
allocation map and required after extending that map for local variables and
parameter storage. Its reachability and pointer-validity components depend on
allocation state. This identifies a model/inductive framing obligation; the
prover timeout does not establish a C defect. Other independent timeouts concern
initialization and Ethernet-call requirements.

The hardware callback effects in the Ethernet path and the enclosing function's
effect frame also remain open. The combined attempt uses three initialized
interfaces with null NIC drivers, one fixed multicast address and bounded filter
reference counts, with the real NIC and Ethernet bodies. It does not cover
arbitrary hardware callbacks. No new complete proof is counted.

The run used Frama-C 33.0, x86_64, Eva before WP, the local string model without
`non_escaping`, and Alt-Ergo/Z3/CVC5. Native executable-baseline and input-integrity
checks passed. The [source-bound record](ipv4-drop-bytes-raw-parent-results.json)
contains exact statuses, hashes and failed goal names. This record predates the
subsequent unrelated Auto-IP contract edits; the target's source is unchanged.

## Replay

From the CycloneTCP root, choose a fresh directory:

```sh
python3 proof/frama-c/codebase/verify_codebase.py \
  --all-codebase --individual \
  --selection-file proof/frama-c/codebase/ipv4-drop-bytes-raw-selection.json \
  --out proof/frama-c/codebase/out-ipv4-drop-bytes-raw-replay \
  --jobs 1 --prover-jobs 3 --wall-timeout 240 --timeout 3 \
  --eva-timeout 60 --context-wp-timeout 90 \
  --contract-interfaces --context-after-proved
```

Open the completed Eva+WP attempt:

```sh
python3 proof/frama-c/gui.py \
  proof/frama-c/codebase/out-ipv4-drop-bytes-raw-parent-contract/ipv4__ipv4_multicast.c/ipv4DropMulticastAddr/eva/ipv4DropMulticastAddr/combined/command.txt
```

For independent WP, select the outer `ipv4DropMulticastAddr/command.txt`.
The Qed-only `-wp-print` diagnostic is retained under the ignored
`out-ipv4-drop-bytes-raw-parent-contract-qed` directory. Regenerate Eva after
changing sources instead of treating an old saved state as a fresh analysis.
