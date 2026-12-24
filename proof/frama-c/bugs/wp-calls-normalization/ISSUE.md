# WP misses `calls` on an indirect call normalized inside a sequence block

## Description

With Frama-C 33.0 (Arsenic) and 34.0 (Selenium), a statement `calls exchange` annotation works for an
indirect call assigned to a matching return type. If the callback result appears
inside a shift or compound assignment, normalization introduces a temporary and
places the annotation on the surrounding sequence block. WP reports the inner
call as unknown despite the original annotation and the caller precondition
`callback == exchange`.

This may be a limitation of how WP handles statement contracts on normalized
blocks. The attached controls distinguish that case from an unresolved target
identity. No soundness failure is claimed.

## Steps to reproduce

Attach `repro.c`, `reproduce.py` and the `evidence` directory. Run:

```sh
python3 reproduce.py --out out-reproduction
```

For one failing case:

```sh
frama-c repro.c -machdep x86_64 -wp -wp-fct shifted -wp-prover qed \
  -wp-report-json shifted.json -print -ocode shifted-normalized.c
```

No external prover, Eva, SDK or local libc model is required. RTE generation is
not requested because the issue concerns dispatch specifications and frames.

## Expected behavior

The `calls exchange` annotation on the source statement should identify the
indirect call introduced in its normalized sequence, or the tool should clearly
diagnose that this annotation placement is unsupported. In particular, WP should
not silently lose the specified callee while preserving the annotation in printed C.

## Observed behavior

`shifted` and `compound` each have one of four contract goals Valid. WP emits
`Missing 'calls' for default behavior` and `Unknown callee, considering
non-terminating call`. The direct matching-type assignment has six of six goals
Valid. A matching-type temporary followed by the shift has seven of seven Valid.

The failing normalized form is:

```c
/*@ calls exchange; */
{ /* sequence */
  tmp = (*callback)((uint8_t)255);
  out = (uint16_t)((int)tmp << 8);
}
```

## Environment and workaround

Frama-C 33.0 (Arsenic) and 34.0 (Selenium), Linux x86_64, `-machdep x86_64`, Qed only. Exact installed
version and commands are in the evidence. The issue occurs independently of
Eva and the production driver environment.

Writing a `uint8_t` temporary explicitly, annotating its direct assignment, then
performing the arithmetic works in the attached control. This is a source change;
we have retained the production functions as unresolved pending a suitable
annotation-preserving solution or a separately accepted source workaround.

Retested unchanged on 2026-12-24 with the official 34.0 Selenium Linux release.
All four outcomes are identical; additional evidence is in `evidence-selenium`.
No matching public tracker report was found in the duplicate search performed
on that date. No upstream submission has been made from this project.
