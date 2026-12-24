# Standard memset specification lacks a written-byte initialization guarantee

## Environment and reproduction

Reproduced with Frama-C 33.0 (Arsenic) and 34.0 (Selenium), Linux x86_64,
the bundled unmodified string.h, WP's Bytes memory model, and the
Alt-Ergo/Z3/CVC5 Why3 portfolio. See `evidence/` for exact goal results and logs.
The source is standalone and uses no project model or implementation.

Run `python3 reproduce.py --out out-new`. This runs three comparisons; use
`--frama-c` and `--why3-config` to select the local installation.
The essential stock command is:

```sh
frama-c repro.c -machdep x86_64 -wp -wp-model Bytes -wp-rte \
  -rte-initialized library_clear,loop_clear \
  -wp-fct library_clear,loop_clear -wp-prover alt-ergo -wp-timeout 5
```

## Observed and expected behavior

`library_clear` requires exactly the callee's writable-range condition, calls
`memset(p,0,n)`, and promises initialization of those bytes. Five of its six
scheduled goals are Valid; its initialization postcondition times out. The
equivalent C loop proves all 15 goals. Adding
`ensures initialized_bytes: \initialized((char *)s + (0 .. n-1));` to the
`memset` declaration makes all six library-wrapper goals Valid.

The standard contract's value postcondition constrains the contents but leaves
the Bytes initialization map unconstrained in the printed obligation. Since
`memset` writes each byte in the requested range, an explicit initialization
guarantee appears appropriate. See the [POSIX specification](https://www.man7.org/linux/man-pages/man3/memset.3p.html).
This report asks whether that guarantee belongs in the model or whether WP
should derive it through a different supported mechanism.

The negative C-loop control writes only `n/2` bytes: its initialization
postcondition remains unproved (14/15). It helps distinguish the intended
guarantee from vacuous success. These checks do not prove global model consistency.

## Proposed local workaround and scope

Add only the initialized-byte postcondition to a local copy of string.h; retain
validity, assigns, values and other preconditions. Such runs explicitly trust the
strengthened library contract; they do not prove the installed libc implementation.
Rerun Eva from source before loading its result into WP after changing a model.

## Filing

This is a local draft. Following the [Frama-C guidelines](https://www.frama-c.com/html/bug_reporting_guidelines.html),
choose the `bug_report` template on the GitLab new-issue page, copy the English
description into the current fields, and attach `repro.c`, `reproduce.py` and the
evidence. Check for an existing report before submitting. Nothing has been sent.
