# Register-filter contracts and conditional proofs

Eleven SDK-backed MAC filter functions now pass **151/151 independent WP report
goals each**, and **37/37 combined WP goals with all 98 target-body properties
Valid** in their constructed Eva contexts. All nine wrapper call preconditions
are Valid. These results are **conditional on explicitly mapped peripheral
registers**, and are kept separate from ordinary proof totals.

| Function prefix (followed by `UpdateMacAddrFilter`) | Register base |
|---|---|
| `mimxrt1020Eth`, `mimxrt1040Eth`, `mimxrt1050Eth`, `mimxrt1060Eth1` | `0x402D8000` |
| `mimxrt1060Eth2` | `0x402D4000` |
| `mimxrt1160Eth1`, `mimxrt1170Eth1` | `0x40424000` |
| `mimxrt1160Eth2`, `mimxrt1170Eth2` | `0x40420000` |
| `mk6xEth`, `mkv5xEth` | `0x400C0000` |

Each target allows its base through base + `0x127` as ordinary volatile memory.
Compile-time checks against each pinned SDK validate the base, six register
offsets/widths, and base alignment. This does not establish physical device
side effects, asynchronous updates, concurrency safety, the embedded ABI, or
functional correctness of the filter. Independent WP uses the stated contracts
without Eva; combined proof additionally has the narrower single-interface entry
context. Neither is an unconditional hardware certificate.

## Changes and investigation

Contracts require readable interface storage and initialized fields actually read,
including addresses only for occupied filter slots. They separate the interface
from the peripheral and specify six register writes, dependencies, normal return
and termination. Loop invariants preserve bounds, field/array initialization and
a decreasing variant. Three local assertions expose CRC input bytes and hash-index
bounds. Executable C is unchanged by this batch; the earlier
[MAC-byte repair](MAC_BYTE_SHIFT_REPAIR.md) is a separate change.

A strategy-free modular WP diagnostic completed 108/116 goals. Added loop facts
and assertions improved the diagnostic to 119/126. Inlining the actual CRC body
removed the scalar-return initialization obstruction and left 149/151 goals with
the existing shift strategy. The two remaining goals contained the masked hash
index and an unsigned conversion. The built-in `Wp.modmask` tactic, followed by
the existing shift/SMT strategy, discharged them. The accepted batch reran **all**
obligations separately for every function; partial totals were not combined into
a certificate.

From separately checks each real body in its context: the write frame and all
seven dependency clauses are Valid. Four hash-register dependencies initially
remained Unknown until address/filter fields were explicitly listed as indirect
as well as direct dependencies. This is context validation of the dependency
contracts, not a universal From proof over arbitrary storage.

Contexts allow arbitrary initialized MAC/filter bytes, including free and occupied
entries and unicast and multicast addresses. Other interface fields start at zero.
The actual CRC body is included/inlined; no opaque target-body callee is accepted.
Other storage shapes, aliases and concurrency are outside these contexts.

Both debug settings compile and parse for all eleven units, and their compiled
contracts were checked: enabled tracing does not receive the register-only frame.
Header include order initially made a debug constant undefined; the final guard
checks that the constant is available and leaves the definition to supply
guarantees after including `debug.h`.

SDK asm/builtin warnings concern unreached routines. Inlining reports unsupported
statement specifications, while actual CRC instructions and runtime checks remain
in scope. Global alignment/function-pointer skip warnings are retained and reviewed;
there are no indirect target-body calls. Register-layout checks do not remove the
stated platform/model limitations.

## Evidence and annotations

The [reviewed results](driver-filter-family-results.json),
[incremental annotation/tooling patch](driver-filter-family.patch),
[selection](driver-filter-family-selection.json), and
[SDK profiles](sdk-driver-filter-family-profiles.json) are versioned. Raw attempts
are ignored under `out-driver-filter-family`; earlier diagnostics remain in
`out-driver-filter-contract`. Input, SDK, configuration and checkpoint evidence
hashes passed final checks. Baseline tests (13) and proof-policy tests (21) passed.

The patch adds 198 `requires`, 22 `ensures`, 22 function frames, 22 `\from`,
55 loop invariants, 11 loop frames, 11 variants and 33 assertions. Net clause
counts also increase by 11 each for `terminates` and `exits`, because trace guards
retain weak fallback clauses. Counts include duplicated C/header specifications
and both preprocessing branches; harnesses and proof strategies are excluded.

This phase records 87 ordinary reviewed independent/context successes and 11
reviewed conditional independent/context successes. The queue retains 5,985
investigations and 530 scope/callee reviews. These source-bound records overlap
historical results and are not added to earlier cumulative totals.

## Replay

From the project root, choose the driver and function and open the saved combined
attempt. The helper redirects GUI outputs to preserve proof evidence:

```sh
driver=mimxrt1020_eth_driver
function=mimxrt1020EthUpdateMacAddrFilter
case_dir="proof/frama-c/codebase/out-driver-filter-family/final/drivers__mac__${driver}.c/${function}"
python3 proof/frama-c/gui.py "$case_dir/eva/$function/combined/command.txt"
```

For independent WP, open `"$case_dir/command.txt"` instead. Both launch forms
were checked with `--print`. The combined command loads the saved Eva state and
preserves the machine model, Bytes memory model, inlining, tactic, three external
provers, local string model and explicit register-range assumption.

For a fresh batch with the recorded profiles and existing SDK cache:

```sh
python3 proof/frama-c/codebase/verify_codebase.py \
  --all-codebase --individual \
  --selection-file proof/frama-c/codebase/driver-filter-family-selection.json \
  --sdk-root proof/frama-c/codebase/out-eva-first-sdk-cache \
  --sdk-manifest proof/frama-c/codebase/sdk-driver-filter-family-profiles.json \
  --jobs 2 --prover-jobs 2 --timeout 5 --wall-timeout 180 \
  --diagnostic-wall-timeout 20 --eva-timeout 45 --context-wp-timeout 90 \
  --eva-before-wp --eva-gate-wp --contract-interfaces --context-after-proved \
  --string-model local-no-non-escaping \
  --out proof/frama-c/codebase/out-user-driver-filters
```

The runner returns exit status 1 even when these eleven conditional attempts
succeed: its complete-selected criterion requires unconditional `proved` results.
Inspect the `external_model_conditional` and `external_model_context_conditional`
statuses rather than interpreting that exit status as eleven failed proofs.
Changed source/profile hashes require fresh review and build observations, not
an edited historical certificate.
