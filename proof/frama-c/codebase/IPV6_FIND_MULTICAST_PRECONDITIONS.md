# ipv6FindMulticastFilterEntry: parameter validity and termination

The function now passes **30 of 30 independent WP obligations**, including
**eight RTE subgoals**, all four `memcmp` preconditions, and function termination
and loop-variant goals. Qed proves 22 goals and Alt-Ergo proves eight. Eva runs
first and reports all 12 target properties and all four generated-wrapper
call-precondition checks Valid. Independent WP does not load Eva's state.

The new contract requires readable `interface` and `multicastAddr` objects,
initialized bytes in the search address and every multicast-filter address,
`assigns \nothing`, and `terminates \true`. It does not require the two parameters
to be separated: both are only read. `ipv6CompAddr` expands to `memcmp`, whose
readability and initialization requirements are discharged using this contract.

The loop annotations are:

```c
/*@
   loop invariant 0 <= i <= IPV6_MULTICAST_FILTER_SIZE;
   loop assigns i, entry;
   loop variant IPV6_MULTICAST_FILTER_SIZE - i;
*/
```

The invariant bounds the index and keeps the variant nonnegative. Every iteration
that continues increments `i`, decreasing the variant by one; a match exits via
`break`. WP proves invariant establishment and preservation, variant positivity
and decrease, and the function's termination clause.

The proof uses the Bytes memory model and the previously selected local string
model without `non_escaping`. It assumes the modeled standard-library behavior,
including Frama-C's generated termination/exit clauses for `memcmp`; it does not
verify a concrete `memcmp` implementation. WP also notes that the pointer result
has no explicit `\from` dependencies, which can make downstream caller analysis
imprecise. Neither diagnostic leaves a target obligation unproved.

Executable C is unchanged, and native preprocessing matches the approved baseline.
All 28 codebase runner tests pass. Production callers must establish the new entry
requirements. The [result record](ipv6-find-multicast-preconditions-results.json)
preserves input hashes, profile, tool versions, proof results and evidence hashes.
Raw outputs are ignored under `out-ipv6-find-multicast-preconditions/`.

## Replay

From the CycloneTCP root:

```sh
python3 proof/frama-c/codebase/verify_codebase.py --dirs ipv6 \
  --functions ipv6FindMulticastFilterEntry --individual \
  --string-model local-no-non-escaping --eva-before-wp \
  --jobs 1 --prover-jobs 1 --timeout 5 --wall-timeout 90 \
  --eva-timeout 60 --context-wp-timeout 120 \
  --out proof/frama-c/codebase/out-ipv6-find-multicast-preconditions-replay
```

The recorded run exits 0. Open the completed local independent WP proof with:

```sh
python3 proof/frama-c/gui.py \
  proof/frama-c/codebase/out-ipv6-find-multicast-preconditions/ipv6__ipv6_multicast.c/ipv6FindMulticastFilterEntry/command.txt
```

Use the `-replay` directory after a fresh replay. The local GUI command was checked
with `gui.py --print`.
