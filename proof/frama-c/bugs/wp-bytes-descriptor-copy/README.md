# WP/Bytes: descriptor dependencies make a memcpy frame proof expensive

This reduction comes from the current `modbusServerParseRoleOid` copy assertion.
It reproduces a **prover timeout**, not the earlier conditional-aggregate-frame
Why3 translation error. The descriptor frame here is always the direct `*tag`.
No translation error occurred in the accepted runs.

The comparison changes only `indirect:tag` in the parser's `assigns ... \from`
clause. With it, WP models the local descriptor in byte memory. Without it, the
printed goal uses logical structure fields. The same-state copy assertion is
unchanged. Native preprocessing produces identical C for all five variants.

## Reproduce

Requires Frama-C with WP/Bytes and configured Alt-Ergo, Z3 and CVC5. From this
directory, use a fresh output directory:

```sh
python3 reproduce.py --out /tmp/descriptor-copy-results
```

Use `--why3-config /path/to/why3.conf` if the provers are not in the default
configuration. The runner records exact commands, tool version, input hashes,
printed goals and JSON verdicts, and rejects execution errors, translation
errors and missing goals. Each run has an isolated WP session. It does not
interpret a zero process exit status as proof success.

The default experiment selects only the `copied` assertion. To audit the parser
contract, caller assertions and runtime obligations as well:

```sh
python3 reproduce.py --out /tmp/descriptor-copy-all --all-goals --variants indirect control
```

To inspect the timeout threshold separately:

```sh
python3 reproduce.py --out /tmp/descriptor-copy-long --timeout 30 --variants indirect
```

## Five-second comparison

Recorded with Frama-C 33.0 (Arsenic), Bytes, x86_64, Alt-Ergo 2.4.3,
Z3 4.13.3 and CVC5 1.2.1. See `evidence-33/summary.json` and individual logs.

| Variant | Only selected copy assertion |
| --- | --- |
| `indirect`: includes `indirect:tag` | Timeout |
| `control`: omits `indirect:tag` | Valid, Alt-Ergo about 1.4 s |
| `exact-post`: comparison with source at `BeforeCopy` | Valid, Qed |
| `source-frame`: source compared with itself before the copy | Timeout |
| `negative`: control with the deliberately false `memcmp != 0` | Unproved, timeout |

The exact-post and source-frame variants retain the pointer dependency. Their
arguments explicitly use the descriptor values captured at `BeforeCopy`, so
they separate the copy relation from rereading descriptor fields.

Frama-C 34.0 (Selenium) gives the same four results for `indirect`, `control`,
`exact-post` and `source-frame`; see `evidence-34/summary.json`. The deliberately
false negative control was tested on 33.0 only.

The label difference is semantically correct: the source should be unchanged
because `memcpy` requires separation. The expensive remaining step is showing
that frame property in the byte memory model. In the larger standalone baseline,
a separate assertion that descriptor pointer and length are preserved also
proved, while the source-frame assertion timed out, including its equivalent
pointwise quantified form.

The target goal already contains the copy separation hypothesis. The separate
proof of that call precondition remains open in the full audit; source framing
is difficult even with that hypothesis available in the assertion goal.

The full five-second audit gives **60/70** with the dependency and **62/70**
without it. The copy assertion is one of the two improvements. See `AUDIT.md`
for the exact remaining goals, including parser postconditions and some runtime
and memcpy precondition obligations.

## Interpretation and limits

This is a performance reproducer, not evidence that the assertion is false or
that WP is unsound. With a 30-second budget, the final packaged reproducer proves
with CVC5 in **19.2 s** (`long-33/summary.json`). A diagnostic run on the 44-line precursor proved
the assertion with CVC5 in 15.6 s. The larger standalone baseline also proved
with CVC5 in 16.9 s. These results are recorded in `REDUCTION.md` and the reduction
evidence. The smallest 30-line variants were close to the five-second threshold
and varied between proof and timeout, so this package retains more of the
original parser context. Timings and timeout outcomes can depend on the machine,
load, tool versions, names and generated goal ordering.

The default focused result is **not a certificate for every parser or caller
obligation**. The all-goal audit reports remaining obligations separately.
This reduction intentionally supports only the short header form used by the
original caller's current precondition. It uses a smaller connection structure
and an integer error type. It is not a replacement implementation of ASN.1.

`native.c` checks 4,158,464 combinations of header, supplied length and payload
length, plus a null/zero case, including copy contents, terminator and error
paths. It passed with AddressSanitizer and UndefinedBehaviorSanitizer; details
and identical preprocessed-C hashes are in `native-audit/audit.json`.

No production Modbus code or shared proof contract was changed. No upstream
issue has been submitted.
