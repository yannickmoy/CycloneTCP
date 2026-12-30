# Connection to the current proof

The starting point is the isolated current-code variant at
`/home/moy/framac_modbus_role_direct_frame_20261229/whole-global/`, whose global
descriptor frame is `assigns *tag` and whose behavior-specific frames are direct
fields. Its combined Eva/WP result is 6/8 at five seconds: the copy assertion and
the caller's copied-content postcondition time out. No conditional aggregate
range is used in this reduction. The original shared contract was not edited.

Experiments are retained under
`/home/moy/framac_memcpy_reduction_restart_20261229/`.
Each accepted experiment has a source hash, exact command, complete report and
printed goal. `reduction-evidence.json` collects selected recorded results.

1. `full-fixed.c` replaced project includes with standard headers, preserved the
   tag's 40-byte layout and the connection's role offset/overall size, and kept
   the original parser bodies and caller. The assertion still timed out.
2. `decl.c` removed only the ASN.1 parser body, retaining its contract, the tag
   checker and original caller. The assertion still timed out. These focused
   runs used WP directly; they are not new combined Eva/WP certificates.
3. `exact-post.c` captured the pointer and length before memcpy and asserted its
   actual two-state postcondition: Qed proved it. `source-frame.c` instead asked
   whether the source was unchanged: timeout. The pointwise version also timed
   out. `metadata.c` proved descriptor pointer/length preservation.
4. Simplifying just the caller preconditions, removing connection padding,
   capturing copy arguments, or replacing just the tag checker did not solve
   the original standalone goal. This rules out attributing the whole result
   to any of those individual changes.
5. `simple-direct-check.c` combined a shorter parser contract with direct field
   checks: it proved. Restoring the pointer-based inlined check brought back
   byte-memory descriptor modeling and the timeout (`reduced-inline.c`).
6. With direct field checks, `reduced-from-noptr.c` proved, whereas
   `reduced-indirect.c` timed out. Adding only `indirect:tag` to the dependency
   clause was sufficient to change the descriptor representation in the printed
   goal. These are the precursor pair for `repro.c`.
7. In the larger baseline, replacing the inlined check AND removing
   `indirect:tag` from parser dependency clauses proved the same assertion
   (`original-no-pointer-input.c`). Thus the original contains two independent
   reasons for the local descriptor to remain in byte memory.
8. A 30-second diagnostic budget proved `reduced-indirect.c` (CVC5 15.6 s) and
   `decl.c` (CVC5 16.9 s). The final package retains five seconds for its main
   comparison. These times concern focused standalone assertions, not the
   original combined proof or its final postcondition.

The observed transformation is schematically:

```
logical descriptor:  n = tag.length; src = tag.value
byte descriptor:     m1 = havoc_descriptor(m0, &tag, 40)
                     n = read_length(m1, &tag)
                     src = read_pointer(m1, &tag)
copy frame:          m2 = havoc_destination(m1, dst, n)
```

The copy contract relates destination bytes in `m2` to source bytes in `m1`.
The same-state assertion additionally needs source preservation in `m2` and
preservation of descriptor fields read again after the call. The diagnostics
isolate source preservation as an expensive proof step. They do not identify a
specific erroneous axiom or establish a Frama-C soundness bug.

The earlier `wp-memcpy-conditional-frame` package concerns a separate translation
failure. Its workaround alone did not close this original assertion; the two
reports should not be conflated.
