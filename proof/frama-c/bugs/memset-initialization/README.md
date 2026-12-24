# memset initialization postcondition

With Frama-C 33.0 and 34.0, WP's Bytes model does not prove that the bytes written
by the standard `memset` specification are initialized. The value postcondition
does not constrain the separate initialization memory. Adding the corresponding
initialization postcondition closes the reduced goal. This is a specification
completeness report, not evidence of an unsound proof or an incorrect C library.

| Control, identical on both releases | `library_clear` | `loop_clear` |
| --- | --- | --- |
| Stock header | 5/6 | 15/15 |
| Explicit initialized-byte postcondition | 6/6 | 15/15 |
| C loop writes only half the range | 5/6 | 14/15 |

These are ordinary scheduled goals, excluding smoke/summary-only goals. The
negative control leaves its initialization postcondition unproved, as expected.
The caller repeats `valid_or_empty(p,n)` to isolate initialization from an
unrelated validity-predicate proof difficulty. No project header is required.

```sh
python3 reproduce.py --out out-reproduction
python3 reproduce.py --frama-c /path/to/frama-c-34 --out out-34-reproduction
```

Use `--why3-config /path/to/why3.conf` if the installation needs an explicit
prover configuration, or `--provers alt-ergo` for a single installed solver.
The script saves exact commands, logs, goal reports, versions and source hashes.
Recorded results and logs are in `evidence/`. See the [filing draft](ISSUE.md).
No issue has been submitted.
