# Local string library model

`string.h` is copied from the installed Frama-C 33.0 (Arsenic) library model.
Its original copyright and LGPL-2.1 identifier are retained. The only changes
are the removals shown in [changes.diff](changes.diff):

- The definition of `non_escaping`.
- The two `memcmp` preconditions that use it.
- The corresponding `memchr` and `memrchr` preconditions.

Validity, initialization, separation, assigns clauses and postconditions are
unchanged. No installed Frama-C file is edited. This is an explicitly selected
alternative specification; a proof using it is conditional on this library model
and does not establish the removed requirements or prove equivalence to the
standard Frama-C model.

Original `string.h` SHA-256:
`172a0edb54fac8b88599ca0966c97dba88f88a5822841923f1c8bd9140efa0d0`.
Modified `string.h` SHA-256:
`68cfa1326875345a5c3b594607839cb717ecc967ce33b6a41f6dc995381a6ee5`.

Select it with `verify_codebase.py --string-model local-no-non-escaping`.
The runner checks the installed model's hash and verifies that the local copy
contains exactly the requested removals, both before and after the proof run.
It force-includes this file for Frama-C; the normal `__FC_STRING_H` include guard
prevents loading the installed `string.h` afterward. All companion library
headers still come from the installed Frama-C distribution. Native C checks
retain the original build headers.

The current proof-runner default is `--string-model local-no-non-escaping`;
`--string-model standard` retains the historical model. Results, profiles and the run summary
record the explicit model selection and its hashes. See the
[ipv6CompPrefix replay](../../codebase/LOCAL_STRING_PREFIX.md) for proof results
and CLI/GUI commands.
