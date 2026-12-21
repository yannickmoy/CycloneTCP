# ipv6FindSrcAddr: parameter validity and termination

The function now passes **33 of 33 independent WP obligations**, including
**ten RTE subgoals**, all four `memcmp` preconditions, function termination and
loop-variant goals. Qed proves 25 goals, Alt-Ergo seven and CVC5 one. Eva runs
first and reports all 15 target properties and all six generated-wrapper
call-precondition checks Valid. Independent WP does not load Eva's state.

The contract requires readable `list` and `srcAddr` objects, an initialized
`numSources` bounded by `IPV6_MAX_MULTICAST_SOURCES`, and initialized address bytes
in `srcAddr` and every occupied list slot. It specifies `assigns \nothing` and
`terminates \true`. The parameters may alias because the function only reads them.

The loop annotations are:

```c
/*@
   loop invariant 0 <= i <= list->numSources;
   loop assigns i, index;
   loop variant list->numSources - i;
*/
```

The invariant makes the mathematical-integer variant nonnegative. Every iteration
that continues increments `i`, decreasing the variant by one; a match exits via
`break`. The count bound also discharges array bounds and the signed increment
overflow check in the recorded profile.

The first attempt proved 31 of 32 independent WP goals; only initialization of
the first `memcmp` argument remained Unknown, although combined Eva/WP succeeded.
Adding this intermediate assertion inside the loop enabled independent WP to
prove both the assertion and that remaining callee precondition:

```c
/*@ assert \initialized(list->sources[i].b + (0 .. 15)); */
```

This assertion follows from the quantified entry precondition and the loop bounds;
it is a proved obligation, not an extra assumption.

The proof uses the feature-enabled profile with `IPV6_MAX_MULTICAST_SOURCES=4`,
the Bytes memory model and the previously selected local string model without
`non_escaping`. The annotations referring to `sources` target the enabled layout;
the zero-capacity layout has no such member and is outside this proof configuration.
Termination relies on the modeled standard library, including Frama-C's generated
termination/exit clauses for `memcmp`, rather than a concrete libc implementation.

Executable C is unchanged, and native preprocessing matches the approved baseline.
All 28 codebase runner tests pass. Production callers must establish the entry
requirements. The [result record](ipv6-find-src-preconditions-results.json)
preserves input hashes, profile, tool versions, proof results and evidence hashes.
Raw final outputs are ignored under `out-ipv6-find-src-preconditions-assert/`.

## Replay

From the CycloneTCP root:

```sh
python3 proof/frama-c/codebase/verify_codebase.py --dirs ipv6 \
  --functions ipv6FindSrcAddr --individual \
  --string-model local-no-non-escaping --eva-before-wp \
  --jobs 1 --prover-jobs 1 --timeout 5 --wall-timeout 90 \
  --eva-timeout 60 --context-wp-timeout 120 \
  --out proof/frama-c/codebase/out-ipv6-find-src-preconditions-replay
```

The recorded run exits 0. Open the completed local independent WP proof with:

```sh
python3 proof/frama-c/gui.py \
  proof/frama-c/codebase/out-ipv6-find-src-preconditions-assert/ipv6__ipv6_multicast.c/ipv6FindSrcAddr/command.txt
```

Use the `-replay` directory after a fresh replay. The local GUI command was checked
with `gui.py --print`.
