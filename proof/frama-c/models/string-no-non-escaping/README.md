# Local string library model

`string.h` is copied from the installed Frama-C 33.0 (Arsenic) library model.
Its original copyright and LGPL-2.1 identifier are retained. Its changes
are the removals shown in [changes.diff](changes.diff):

- The definition of `non_escaping`.
- The two `memcmp` preconditions that use it.
- The corresponding `memchr` and `memrchr` preconditions.

Validity, separation and assigns clauses are unchanged. The additional
`memset` initialization postcondition is described below. No installed Frama-C file is edited. This is an explicitly selected
alternative specification; a proof using it is conditional on this library model
and does not establish the removed requirements or prove equivalence to the
standard Frama-C model.

Original `string.h` SHA-256:
`172a0edb54fac8b88599ca0966c97dba88f88a5822841923f1c8bd9140efa0d0`.
Modified `string.h` SHA-256:
`23500e06da05287728ba5ccd116186fa8c7004a3b8e016108ebaa84791df2706`.

Select it with `verify_codebase.py --string-model local-no-non-escaping`.
The runner checks the installed model's hash and verifies that the local copy
contains exactly the documented removals and initialization postcondition,
both before and after the proof run.
It force-includes this file for Frama-C; the normal `__FC_STRING_H` include guard
prevents loading the installed `string.h` afterward. Native C checks retain
the original build headers.

The local companion [__fc_string_axiomatic.h](__fc_string_axiomatic.h) now makes
the length cases of `strncmp_zero` explicit, as requested:

```acsl
strncmp(s1,s2,n) == 0 <==>
  (strlen(s1) < n && strcmp(s1,s2) == 0
   || (strlen(s1) >= n
       && \forall integer i; 0 <= i < n ==> s1[i] == s2[i]));
```

[strncmp-zero.diff](strncmp-zero.diff) is the complete companion-header change;
the analogous wide-character axiom is unchanged. For valid NUL-terminated
strings the added guard gives a logically equivalent case split and can improve
automation. It is not evidence that the original model proves an incorrect C
result. See the [standalone comparison and issue draft](../../bugs/strncmp-zero-length/README.md).
Review of the global axiom beyond the reproducer's valid-string domain remains
an upstream question; these experiments are not a general libc-model validation.

Original companion SHA-256:
`a6fb0dc9236f583fa6eaed1515ea1ab18cea95980432c9a10628a89938d4ae36`.
Modified companion SHA-256:
`2e19c2adb2ed7658c455706f2494ba64a6f1f5634775d31a178bb12e249e37c7`.

The runner pins both headers, checks the exact permitted transformation of each,
and records both hashes. Quoted inclusion from the force-included local `string.h`
selects this companion first; its normal include guard prevents a second version
from being loaded. Other companion headers come from the installed distribution.
Old saved Eva projects retain their old parsed axioms: rerun Eva from source to
use the new model; merely reloading a previous `.sav` does not update it.

The current proof-runner default is `--string-model local-no-non-escaping`;
`--string-model standard` retains the historical model. Results, profiles and the run summary
record the explicit model selection and its hashes. See the
[ipv6CompPrefix replay](../../codebase/LOCAL_STRING_PREFIX.md) for proof results
and CLI/GUI commands.

## Written-byte initialization for memset

[memset-initialization.diff](memset-initialization.diff) adds the postcondition
`\initialized((char *)s + (0..n-1))`. The C library call writes that byte range;
value equality alone did not constrain WP's separate initialization memory in the
33/34 controls. See the [POSIX specification](https://www.man7.org/linux/man-pages/man3/memset.3p.html).
This remains an explicitly assumed library contract, not verification of the
installed libc implementation. No validity requirement or write range is weakened.

The runner now validates this exact addition as well as the earlier edits. Existing
results retain their old model hashes. Rerun Eva and WP from source to use the new
postcondition. A reduced comparison includes a C loop with the same initialization
guarantee and a partial-write negative control; see the
[reproducer and filing draft](../../bugs/memset-initialization/README.md).
