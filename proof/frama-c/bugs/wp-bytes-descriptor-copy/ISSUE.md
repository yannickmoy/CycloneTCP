Title: WP/Bytes memcpy frame proof becomes expensive when a descriptor address appears in dependencies

The attached standalone `repro.c` reduces a `modbusServerParseRoleOid` assertion.
It uses the standard Frama-C libc contracts and the Bytes model. Its direct
descriptor frame is `assigns *tag`; there is no conditional aggregate range.

Adding `indirect:tag` to the parser's `\from` clause changes the local tag from
logical structure fields to byte-memory reads in the emitted goal. At a
five-second budget, the assertion comparing copied destination and source in
the post-state then times out with Alt-Ergo 2.4.3, Z3 4.13.3 and CVC5 1.2.1.
Removing that dependency proves it with Alt-Ergo in about 1.4 seconds. Native C
is identical in the two cases. Both Frama-C 33.0 and 34.0 exhibit the split.

Two diagnostic assertions retain the dependency:

- The exact memcpy postcondition, comparing destination after the call to source
  before it, is proved by Qed.
- Source bytes compared to those same bytes before the call time out.

Thus receiving memcpy's postcondition works; the additional source-preservation
step is expensive. In the larger source-derived context, descriptor field
preservation proves separately, and even a pointwise source-frame assertion
times out. An inlined helper reading the descriptor through a pointer also
causes the byte-memory representation and timeout.

This report concerns proof performance, not a soundness claim or a known false
assertion. Longer runs on the precursor and larger standalone baseline prove
the copy assertion with CVC5 in approximately 16–17 seconds; the final packaged
reproducer proves in 19.2 seconds with a 30-second budget. The five-second
threshold is environment-sensitive. The full audit has additional unproved
obligations; the focused result must not be read as a full program certificate.

Run `python3 reproduce.py --out /tmp/descriptor-copy-results`, adding
`--why3-config /path/to/why3.conf` if necessary. README.md describes all controls,
the full audit, native checks and the source reduction. Exact commands, logs,
versions and input hashes accompany the results. No Why3 translation error
occurred in these runs.
