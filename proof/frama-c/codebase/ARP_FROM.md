# ARP state-change dependencies

`arpChangeState` now declares separate output dependencies for the no-RTOS,
no-hook configuration:

```c
assigns entry->timestamp \from systemTicks, indirect:entry;
assigns entry->state \from newState, indirect:entry;
```

The first clause applies to the bare-metal clock backend used by the proof
profile. Linux, FreeBSD and Windows backends retain unspecified timestamp
dependencies because they obtain time from external clock services. The existing
hook/OS guard and preconditions remain. No executable C was changed.

The contract-interface generator exports these clauses to modular callers.
Previously Eva aborted on `arpAddStaticEntry` because the imported
`arpChangeState` contract had no `\from` part. The new caller run completes Eva
and saves its state. This removes that specific error; it does not complete the
caller proof or discharge the remaining callee contracts.

## Dependency validation

A separate run of Eva followed by `-from-verify-assigns` analyzes the actual
`arpChangeState` and `osGetSystemTime` bodies. It uses a local `ArpCacheEntry`, an
arbitrary `newState` input and the volatile `systemTicks` clock. Both dependency
clauses and both call preconditions are Valid, with zero Eva alarms. This check
covers the constructed storage context; it is not asserted to cover every heap
layout allowed by the contract. WP's write-frame proof alone does not validate
`\from` dependencies.

The [result record](arp-from-results.json) preserves commands, the small entry
source, property statuses and source/evidence hashes.

## Results

- `arpChangeState`: **6/6 independent WP goals**, all six combined target
  properties Valid. Both `\from` clauses also validate in the separate dependency
  check described above.
- `arpAddStaticEntry`: Eva completes (exit 0), with **22 Valid, 21 Unknown and
  seven Dead target properties**. It saves `eva.sav`; the previous missing-`\from`
  error is gone. Both independent WP and combined WP reach their 60-second wall
  limits, so the caller remains unproved. Its other callee specifications and
  generated entry context still require work.
- Native token/profile checks and final input/evidence checks pass. The runner's
  exit status 1 reflects the incomplete caller proof. The helper's existing proof
  is retained; no new caller success is counted.

The [patch](arp-from.patch) contains only this annotation refinement.

## Replay

From the repository root:

```sh
export PATH="$PWD/../.proof-tools/bin:$HOME/.opam/default/bin:$PATH"
python3 proof/frama-c/codebase/verify_codebase.py \
  --all-codebase --individual \
  --selection-file proof/frama-c/codebase/arp-from-selection.json \
  --out proof/frama-c/codebase/out-arp-from-human \
  --jobs 1 --prover-jobs 1 --wall-timeout 60 --diagnostic-wall-timeout 60 \
  --timeout 3 --eva-timeout 45 --context-wp-timeout 60 \
  --contract-interfaces --context-after-proved
```

To investigate the caller using its new saved Eva state and the same WP settings:

```sh
python3 proof/frama-c/gui.py \
  proof/frama-c/codebase/out-arp-from/ipv4__arp.c/arpAddStaticEntry/eva/arpAddStaticEntry/combined/command.txt
```
