# ipv4CheckDestAddr: preconditions and termination

`ipv4CheckDestAddr` now passes **40 of 40 independent WP obligations**, including
**14 RTE subgoals**, all four `ipv4IsBroadcastAddr` preconditions, and the function
termination and loop-variant goals. Qed proves 35 goals and Alt-Ergo proves five.
Eva runs first and reports all 16 target properties and all four generated-wrapper
call-precondition checks Valid. Independent WP does not load Eva's state.

The entry contract propagates the callee's `\valid_read(interface)` requirement
and initialization requirements for every address-list entry's `state`, `addr`
and `subnetMask`. It specifies `assigns \nothing` and `terminates \true`.

The loop annotations are:

```c
/*@
   loop invariant 0 <= i <= IPV4_ADDR_LIST_SIZE;
   loop assigns i, error;
   loop variant IPV4_ADDR_LIST_SIZE - i;
*/
```

The bound on `i` makes the mathematical-integer variant nonnegative. Every
iteration that continues executes `i++`, decreasing the variant by one; `break`
exits the loop immediately. WP discharges both positivity and decrease obligations
along with invariant establishment and preservation.

This is a modular proof under the entry and callee contracts in the recorded
feature configuration. Production callers must establish the entry requirements.
Executable C is unchanged; native preprocessing matches the approved baseline.
All 28 codebase runner tests pass.

The [result record](ipv4-check-dest-preconditions-results.json) preserves input
hashes, profile, tool versions, proof results and evidence hashes. Raw outputs
are ignored under `out-ipv4-check-dest-preconditions/`.

## Replay

From the CycloneTCP root:

```sh
python3 proof/frama-c/codebase/verify_codebase.py --dirs ipv4 \
  --functions ipv4CheckDestAddr --individual \
  --string-model local-no-non-escaping --eva-before-wp \
  --jobs 1 --prover-jobs 1 --timeout 5 --wall-timeout 90 \
  --eva-timeout 60 --context-wp-timeout 120 \
  --out proof/frama-c/codebase/out-ipv4-check-dest-preconditions-replay
```

The recorded run exits 0. Open the completed local independent WP proof with:

```sh
python3 proof/frama-c/gui.py \
  proof/frama-c/codebase/out-ipv4-check-dest-preconditions/ipv4__ipv4_misc.c/ipv4CheckDestAddr/command.txt
```

Use the `-replay` directory after a fresh replay. The local GUI command was checked
with `gui.py --print`.
