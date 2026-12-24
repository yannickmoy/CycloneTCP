# WP Region aborts on an unused standard string.h include

## Summary

With Frama-C 33.0 (Arsenic), adding the standard, unmodified `<string.h>` header
to a trivial identity function makes WP's Region memory model abort before goal
generation. The function has no pointer accesses and calls no library functions.
The same function proves without the header, or with the header using Bytes+raw.

This is a standard-library/model compatibility failure. I have not observed an
unsound proof result or identified the internal cause. It may be a manifestation
of Region's documented limitation for accesses occurring only in ACSL.

## Environment

- Frama-C 33.0 (Arsenic), installed WP and libc models.
- Linux x86_64; `-machdep x86_64` explicitly selected.
- Only Qed is used; no Why3/SMT prover is required.
- No Eva run, saved project, third-party headers or custom library model.
- This report has not been tested on newer releases.
- Exact argv, return codes, version, timestamps and hashes are included in
  `evidence/environment.json`.

## Reproducer and command

The attached `repro.c` is self-contained:

```c
#ifdef INCLUDE_STRING_MODEL
#include <string.h>
#endif

/*@ assigns \nothing; ensures \result == value; */
int regionProbe(int value)
{
   return value;
}
```

Run from the directory containing it:

```sh
frama-c repro.c -machdep x86_64 \
  -cpp-extra-args=-DINCLUDE_STRING_MODEL \
  -wp -wp-model Region -wp-fct regionProbe -wp-prover qed
```

## Actual result

Exit status 1, with no scheduled goals:

```text
[wp] FRAMAC_SHARE/libc/__fc_string_axiomatic.h:35: User Error:
  Attempt to load int without region (l:((shift_sint8 s_0 k_0)))
[kernel] Plug-in wp aborted: invalid user input.
```

In the installed header, the reported location is the bounded `reads s[0..n - 1]`
clause in the logical `memchr` declaration. The reproducer does not use `memchr`.
The full diagnostic is retained in `evidence/region-with-header.log`.

## Expected result

Including an otherwise unused standard header should not prevent WP from
checking this simple contract. Ideally it should generate and prove the same
goals as the no-header control. If unsupported library logic must be rejected,
a diagnostic identifying that model limitation would also help; the current
message categorizes the problem as invalid user input inside the bundled libc.

## Controls and attempted workaround

The accompanying `reproduce.py` runs and checks four cases:

| Case | Outcome on this installation |
| --- | --- |
| Region, no `-DINCLUDE_STRING_MODEL` | Exit 0; two scheduled goals proved by Qed |
| Region, with `-DINCLUDE_STRING_MODEL` | Exit 1; error above |
| Same failing command plus `-region-logic` | Exit 1; same error |
| Same header, replacing Region with `Bytes+raw` | Exit 0; two scheduled goals proved by Qed |

The successful console summary says 4/4 because it additionally counts one
terminating and one unreachable goal. The common warning about missing RTE
guards is expected here: this reduced example checks a functional contract and
is not presented as a complete runtime-safety proof.

Selecting Bytes+raw works around this particular failure. No libc annotation
was removed, and no library axiom was introduced or altered in these tests.

## Context and scope

The [WP manual, Region limitations](https://www.frama-c.com/download/frama-c-wp-manual.pdf#page=61)
states that accesses appearing only inside ACSL are outside the region analysis
and discusses adding C/ghost field accesses. That may explain this result, but
it is unclear how clients should handle the pointer parameters of bundled logic
declarations merely imported by a standard header. The example is provided to
clarify whether this header compatibility problem is expected, already tracked,
or can be avoided by analyzing only relevant logic declarations.

The original encounter was in networking code, but this reproducer depends on
none of that project's sources, contracts or configuration. An unbounded range
is not required: the reduced failure points to the bounded `memchr` reads clause.

## Attachments

- `repro.c`: standalone source, with the include controlled by one macro.
- `reproduce.py`: runs the failing case and all three controls.
- `evidence/`: full output for each case and command/version/hash metadata.
- `README.md`: local replay and filing instructions.
