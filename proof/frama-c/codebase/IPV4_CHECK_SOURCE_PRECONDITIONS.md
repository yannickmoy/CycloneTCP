# ipv4CheckSourceAddr: propagate the callee contract

`ipv4CheckSourceAddr` now has an accepted independent WP proof: **12 of 12
obligations pass, all by Qed**, including all four `ipv4IsBroadcastAddr`
preconditions. Eva runs first and proves all four target call-precondition checks
and all four generated-wrapper call-precondition checks. The independent WP
process does not load Eva's state.

The caller passes `interface` unchanged to `ipv4IsBroadcastAddr`. Its new entry
contract therefore propagates all four callee requirements: `\valid_read(interface)`
and initialization of every address-list entry's `state`, `addr` and `subnetMask`.
Read validity alone does not establish initialization. The contract also records
`assigns \nothing` for the trace-disabled proof configuration.

The target manifest now includes this function as reviewed. It explicitly allows
zero direct RTE subgoals: the selected body only calls the contracted predicate,
performs the multicast scalar bit-mask comparison, and returns error constants.
It has no dereferences, loops or arithmetic requiring RTE guards. The report still
must contain and discharge its callee preconditions and frame obligations.

This is a modular proof under the propagated entry contract, the existing callee
contract and the recorded profile. It does not prove that every production caller
establishes the new entry requirements, or cover enabled tracing. Executable C is
unchanged; native preprocessing matches the approved baseline. All 28 codebase
runner tests pass.

The [result record](ipv4-check-source-preconditions-results.json) preserves input
hashes, profile, tool versions, proof results and evidence hashes. Raw outputs
are ignored under `out-ipv4-check-source-preconditions/`.

## Replay

From the CycloneTCP root:

```sh
python3 proof/frama-c/codebase/verify_codebase.py --dirs ipv4 \
  --functions ipv4CheckSourceAddr --individual \
  --string-model local-no-non-escaping --eva-before-wp \
  --jobs 1 --prover-jobs 1 --timeout 5 --wall-timeout 90 \
  --eva-timeout 60 --context-wp-timeout 120 \
  --out proof/frama-c/codebase/out-ipv4-check-source-preconditions-replay
```

The recorded run exits 0. Open the completed local independent WP proof with:

```sh
python3 proof/frama-c/gui.py \
  proof/frama-c/codebase/out-ipv4-check-source-preconditions/ipv4__ipv4_misc.c/ipv4CheckSourceAddr/command.txt
```

Use the `-replay` directory after a fresh replay. The local GUI command was checked
with `gui.py --print`.
