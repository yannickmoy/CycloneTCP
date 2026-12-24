# WP leaves initialization of a scalar call result unconstrained

## Summary

With Frama-C 33.0 (Arsenic), WP does not prove that a local unsigned integer is
initialized after assigning it the result of a defined function that returns `7`.
The callee has a complete small contract, including `ensures \result == 7`.
All other reported obligations close with Qed. The same initialization goal
closes when the actual callee body is inlined or when Eva runs before WP.

This may be an initialization-model or specification-expressiveness limitation.
I have not observed an incorrect Valid result. Please clarify whether this is
expected or already tracked, and whether a modular annotation is available to
state initialized scalar return values.

## Environment

- Frama-C 33.0 (Arsenic), Linux, explicit `-machdep x86_64`.
- WP Typed and Bytes both reproduce; only Qed is used.
- No includes, custom libc models, third-party code or initial saved project.
- Source/script hashes, commands and complete logs accompany the report.
- Not tested on newer releases.

## Reproducer

```c
/*@ terminates \true; exits \false;
    assigns \nothing; ensures \result == 7; */
unsigned draw(void) { return 7; }

/*@ terminates \true; exits \false;
    assigns \nothing; ensures \result == 7; */
unsigned caller(void)
{
    unsigned value = draw();
    return value;
}
```

```sh
frama-c repro.c -machdep x86_64 -then \
  -wp -wp-fct caller,draw -wp-rte -rte-initialized caller,draw \
  -wp-model Typed -wp-prover qed -wp-cache none -wp-print
```

## Actual and expected results

The command exits successfully but reports
`typed_caller_assert_rte_initialization` as Unknown. The initialization portion
of its printed obligation is:

```text
Assume {
  (* Return Effects *)
  Have: ((Init_value_1=true) -> (Init_value_0=true)).
}
Prove: (Init_value_0=true).
```

The result-initialization flag is not established by the value postcondition.
The JSON report has 9 goals, of which 8 pass; there are no other failed goals.
I expected this ordinary assignment of a defined scalar return value to
establish initialization, or a supported contract clause to express it.

## Comparisons and workaround

| Attempt | JSON goals | Unproved |
| --- | ---: | --- |
| Typed, modular calls | 9 | Caller initialization |
| Bytes, modular calls | 9 | Caller initialization |
| Typed, `-inline-calls draw -inline-stmt-contracts` | 6 | None |
| Eva with entry `caller`, followed by WP | 6 | None |

The accompanying script reruns and checks all four cases. Console totals also
include goals discharged by other emitters; the table uses the JSON WP report.
Inlining changes the modular proof boundary and is an analysis transformation,
not an executable-source modification. The inline log mentions unsupported
statement specifications, but the actual constant-return body is available.

Additional diagnostic trials did not resolve the modular goal: omitting the
return-value postcondition, or using `assigns \result \from \nothing` instead
of `assigns \nothing`. Attempting `ensures \initialized(&\result)` is rejected
with `not an addressable left value: \result`.

## Attachments

- `repro.c`: standalone source.
- `reproduce.py`: modular Typed/Bytes and inlining/Eva controls.
- `evidence/`: command lines, logs, JSON reports, version and source/script hashes.

This draft is local; it has not been submitted to the Frama-C issue tracker.
