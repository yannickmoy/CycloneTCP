# IPv4 address formatting: separation follow-up

The production changes are annotations only. Since `ipAddr` is passed by value,
the relevant object is `&ipAddr`. Both declaration and definition now require:

```c
requires str == \null || \valid(str + (0 .. 15));
requires str == \null || \separated(&ipAddr, str + (0 .. 15));
```

The function-local static buffer is outside the scope of the source function
contract. Frama-C 33 rejects both `buffer` and its normalized name
`ipv4AddrToString_buffer` there as unbound logic variables. Instead, the body
contains the checked assertion:

```c
//@ assert \separated(&ipAddr, buffer + (0 .. 15));
```

This assertion is a proof obligation, not an assumption. No separation between
`str` and the internal buffer is imposed: reusing the pointer returned by an
earlier call remains allowed. The contract also states a non-null result and
separation of the returned pointer from the parameter object.

## Results

The normal runner used Bytes, Eva before WP, the local string model, and the
Alt-Ergo/Z3/CVC5 portfolio. Independent WP did not complete successfully. Eva
reported 21 target properties Valid; Eva+WP reported 23 Valid and closed its
three WP goals. The strict runner still classified the attempt as unresolved
because of the missing `assigns` specification and printed memory-model
hypothesis.

A separate diagnostic loaded the same Eva state with
`-wp-check-memory-model` **before** the `-then` boundary. It closed all five WP
goals (four by Qed, one by Alt-Ergo). The memory-model hypothesis remains printed
even with these goals checked: this diagnostic should not be mistaken for an
unproved property. The missing frame still needs attention. This is a generated
entry-context result, not an independent full-contract certificate, and no new
success has been added to the cumulative proof totals.

An [unapplied proposal](proposed-ipv4-address-static-buffer.patch) moves the static
declaration to file scope, enabling an actual separation precondition and two
bounded write behaviors. On a separate copy, native compilation and Eva succeed,
but WP rejects the `sprintf` model's infinite destination range when checking
the bounded frame (`Invalid infinite range str_0+(0..)`). Moving the declaration
alone therefore does not complete the proof. The proposal has not been applied
under the original annotation-only constraint.

## Replay

From the project root, run:

```sh
python3 proof/frama-c/codebase/verify_codebase.py \
  --individual \
  --selection-file proof/frama-c/codebase/ipv4-address-separation-selection.json \
  --out proof/frama-c/codebase/out-ipv4-address-separation-replay \
  --jobs 1 --wall-timeout 120 --timeout 3 --eva-timeout 30 \
  --context-wp-timeout 60 --contract-interfaces --context-after-proved
```

Open the saved normal Eva+WP attempt:

```sh
python3 proof/frama-c/gui.py \
  proof/frama-c/codebase/out-ipv4-address-separation/ipv4__ipv4.c/ipv4AddrToString/eva/ipv4AddrToString/combined/command.txt
```

Open the additional memory-model check:

```sh
python3 proof/frama-c/gui.py \
  proof/frama-c/codebase/out-ipv4-address-checked-model-before-wp/command.txt
```

Saved states refer to this run's source; regenerate Eva after source changes.
See the [source-bound result record](ipv4-address-separation-results.json) and
[incremental annotation/configuration patch](ipv4-address-separation.patch).
Ignored `out-*` directories contain local diagnostics and are not patch inputs.
