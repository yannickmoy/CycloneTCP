# Abstract NIC register effects

The opt-in [model header](../models/nic_registers.h) declares a ghost effects
token, `proofNicDeviceState`. Under `FRAMAC_NIC_REGISTER_MODEL`, the driver
behavior of `nicUpdateMacAddrFilter` has:

```c
assigns proofNicDeviceState, \result;
allocates \nothing;
frees \nothing;
```

The existing no-driver behavior still assigns only its return value. A default
frame makes the conditional device effect explicit for WP:

```c
assigns (&proofNicDeviceState)[0 .. (interface->nicDriver == \null ? -1 : 0)],
   \result;
```

The range is empty for a null driver and contains the one ghost byte otherwise.
Merely adding a driver behavior frame did not discharge the caller's final frame
obligation: WP combined the behavior frames into an unconditional write set.
The conditional default expresses the same intended effect bound without that
loss of precision. The model-enabled driver behavior of `ethAcceptMacAddr` also
lists its filter-entry writes plus the ghost token. Its no-driver frame remains
unchanged.

The token's value is deliberately uninterpreted: it identifies an abstract device footprint,
not an encoding of a register bank. This use of a ghost C object in specifications
is described in the [ACSL manual, Ghost statements and ghost code](https://www.frama-c.com/download/frama-c-acsl-implementation.pdf).

This is an **assumed hardware abstraction**, not proof that arbitrary drivers
satisfy this contract. The callbacks, including nested IRQ/PHY/switch callbacks,
are assumed to preserve ordinary C memory and not allocate or free it. Drivers
that change software fields, global state, or memory through DMA require those
locations in an extended frame. Refinement of concrete MMIO accesses into the
ghost footprint is not established by declaring the ghost object. No assertions
about register values, device behavior, termination or successful return were
introduced. The existing driver `exits \true` and conditional termination clause
remain in force.

The header is enabled only for the `ethAcceptMacAddr` proof profile. Other proof
profiles retain the unrestricted driver behavior. The profile explicitly lists
the external assumption so the runner cannot classify a positive result as an
unconditional proof. Production executable C is unchanged.

## Results

The final Eva+WP run has **82/82 Valid WP goals**, **49 Valid target properties**,
no Unknown or Dead target properties, and **18 Valid harness call-preconditions**.
The preservation invariant/assertion and free-slot insertion paths remain covered.
The runner classifies this as `external_model_context_conditional`, not an
independent full-contract proof. The separate independent WP attempt reaches its
60-second wall limit. The earlier behavior-only frame attempt remained at 57/58.
Adding the model-enabled caller frame adds obligations, hence the higher final
goal count.

The [machine-readable record](nic-registers-results.json) binds both runs to
source/tool/input/report hashes. The [incremental patch](nic-registers.patch)
applies after the preceding preservation-hint/harness changes. Native C token
checks and final input/evidence consistency checks passed. The runner exits 1
because independent WP remains unresolved; its combined result is nevertheless
complete within the recorded context and assumptions. No unrelated functions
have been recertified.

A diagnostic WP attempt of the helper's `no_driver` behavior validates all seven
scheduled goals with Qed (plus one unreachable goal). It still emits indirect-call
and unsupported `\valid_function` warnings from syntactically present driver
code; this is not evidence that the hardware driver implementation is proved.

## Replay

From the repository root:

```sh
export PATH="$PWD/../.proof-tools/bin:$HOME/.opam/default/bin:$PATH"
python3 proof/frama-c/codebase/verify_codebase.py \
  --all-codebase --individual \
  --selection-file proof/frama-c/codebase/eth-accept-hint-selection.json \
  --out proof/frama-c/codebase/out-eth-accept-register-human \
  --jobs 1 --prover-jobs 1 --wall-timeout 60 --timeout 3 \
  --eva-timeout 45 --context-wp-timeout 90 \
  --contract-interfaces --context-after-proved
```

The constructed Eva context retains all three definite interface call sites,
matching/nonmatching addresses, all 12 slots with reference counts in 0–3, and
null NIC drivers. Hardware callback execution, other input layouts and other
addresses are outside that context.

Open the saved Eva state and rerun WP in the GUI:

```sh
python3 proof/frama-c/gui.py \
  proof/frama-c/codebase/out-eth-accept-register-final/core__ethernet.c/ethAcceptMacAddr/eva/ethAcceptMacAddr/combined/command.txt
```

The prior Eva path-loss issue now has a standalone
[reproducer and issue draft](../bugs/eva-filter-path-loss/README.md).
