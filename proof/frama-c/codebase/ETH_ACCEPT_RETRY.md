# Ethernet filter insertion: preservation hint and Eva coverage

This report records the pre-model retry. The subsequent
[abstract NIC register model](NIC_REGISTER_MODEL.md) addresses the driver-frame
specification and records the newer proof attempt.

`ethAcceptMacAddr` now proves **57/58 WP goals** in its no-driver Eva context,
up from 54/58. The latest property report has **47 Valid, one Unknown and no
Dead target properties**. All 18 precondition checks at the three harness call
sites are Valid. The remaining Unknown property is the normal-return write frame
at the call to `nicUpdateMacAddrFilter`; this is not yet a complete function proof.

Executable production C is unchanged. The [patch](eth-accept.patch) adds a loop
invariant and a checked assertion preserving `interface->nicDriver` at its entry
value, and refines the proof-only harness. The preservation facts discharge the
previous termination, program-exit and exit-path frame goals. The new assertion
before the NIC call is Valid in the final combined report.

## Free slots were allowed, but Eva lost their paths

The original harness initializes three interfaces, permits matching/nonmatching
filter addresses, and gives each of the 12 reference counts a value in 0–3.
It chooses one of the three interfaces and passes a pointer with three possible
offsets into the same backing array to the target.

Staged `Frama_C_show_each_*` calls confirm:

- Immediately before the call, **every reference count includes 0**.
- Eva enters the free-slot branch and assigns a non-null `firstFreeEntry`.
- In later iterations, that pointer's value becomes bottom (`⊥`) on these paths.
  The insertion branch is subsequently Dead, while the null-pointer paths remain.

Removing the membership invariant, or all user loop annotations, does not restore
insertion. Using one definite interface does. A controlled domain comparison,
with domain options set in the Eva stage, further isolates the behavior:

| Domains with the original merged interface pointer | Insertion |
| --- | --- |
| `cvalue` | Reached |
| `cvalue,equality` | Lost |
| `cvalue,gauges` | Reached |
| `cvalue,symbolic-locations` | Reached |

This associates the problem with the equality domain in the tested Frama-C 33
configuration. The exact internal cause has not been established. It corrects
the earlier suspicion that the existential loop invariant alone was responsible.
The earlier ghost-index experiment therefore did not address the observed cause.

The retained fix keeps the normal domain configuration and all original root
choices: the harness branches on the selected interface and uses three explicit
call sites with `&proofInterfaces[0]`, `[1]` or `[2]`. It still calls the function
exactly once per execution. Counts, parent links (including cycles), filter keys,
no-driver assumption and storage sizes are unchanged. Tracing confirms insertion
is reached for each interface, with all 12 slots represented as possible first
free entries. No diagnostic print calls were added to production C or the final
harness.

## Driver effects remain a separate specification question

The remaining goal is
`bytes_ethAcceptMacAddr_no_driver_assigns_normal_part20`. The no-driver behavior
of `nicUpdateMacAddrFilter` has a precise frame, but its driver behavior has no
bounded effects specification. WP does not obtain a usable normal-return frame
for this modular call and generates a `Prove: false` frame obligation on that path.

A frame restricted to `*interface` would be unjustified for arbitrary NIC
callbacks. For example, `stm32f4xxEthUpdateMacAddrFilter` writes `ETH->MACFFR` and
other MAC registers, while its IRQ callbacks invoke NVIC operations and further
PHY/switch callbacks. The callback type itself places no bound on writes to other
globals or reachable objects. A concrete driver, or an explicitly agreed external
model with identified permitted state, is needed for a bounded driver contract.
At that stage the scope clarification was pending; no invented driver frame was
installed in these historical runs. The subsequent ghost-register model is
documented separately.

A parser probe also confirms that `assigns \everything` is not accepted by this
Frama-C installation, so it is not an explicit-syntax replacement for the existing
unrestricted effects. A diagnostic inlining the helper exposed unknown callback
targets/missing `calls` specifications; it was not adopted as the proof profile.

## Evidence and replay

The [source-bound record](eth-accept-results.json) contains both completed formal
runs, tool/input hashes, target properties and nine diagnostic comparisons. Failed
or ineffective diagnostics are identified separately. Raw directories are ignored
by Git. The `out-eth-accept-hint` run used the original harness and a 120-second
independent wall limit; `out-eth-accept-split` uses the revised harness and a
25-second screening limit. Both use a 3-second prover limit, 45 seconds for Eva
and 90 seconds for combined WP, with one function worker and one prover worker.
Independent WP hit its wall limit in both runs. Native token-baseline and final
input/evidence checks passed; the runner exits nonzero for the unresolved proof.

From the repository root, replay into a new output directory:

```sh
export PATH="$PWD/../.proof-tools/bin:$HOME/.opam/default/bin:$PATH"
python3 proof/frama-c/codebase/verify_codebase.py \
  --all-codebase --individual \
  --selection-file proof/frama-c/codebase/eth-accept-hint-selection.json \
  --out proof/frama-c/codebase/out-eth-accept-human \
  --jobs 1 --prover-jobs 1 --wall-timeout 25 --timeout 3 \
  --eva-timeout 45 --context-wp-timeout 90 \
  --contract-interfaces --context-after-proved
```

Open the final saved Eva state with the same WP settings:

```sh
python3 proof/frama-c/gui.py \
  proof/frama-c/codebase/out-eth-accept-split/core__ethernet.c/ethAcceptMacAddr/eva/ethAcceptMacAddr/combined/command.txt
```

The local string-model adaptation and Alt-Ergo/Z3/CVC5 portfolio are retained.
Policy/process regression checks passed: 23 tests and 12 subtests. This report
adds no completed function to cumulative proof totals.
