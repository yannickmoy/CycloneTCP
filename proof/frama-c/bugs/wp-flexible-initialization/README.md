# WP crash on initialization of a struct with a flexible array

Reduced from `nbnsProcessMessage`: `UdpHeader` has four fixed fields and a flexible
payload member. A whole-header initialization precondition triggered a duplicate
definition of WP's generated initialization predicate.

[repro.c](repro.c) needs no project headers, library model, Eva context or external
prover. On Frama-C **33.0 and 34.0**, the whole-object variant exits 4 with
`Duplicate definition (Definitions.Symbol:IsInit_S1_Packet)`. The fixed-field
variant exits 0 with **3/3 scheduled goals Valid** by Qed. The console additionally
counts terminating/unreachable statuses; those are not extra JSON goals.

Run from this directory:

```sh
python3 reproduce.py --out out-reproduction
```

An alternate executable can be selected with `--frama-c /path/to/frama-c`.
Inspect the failing case with:

```sh
frama-c-gui repro.c -machdep x86_64 -then -wp -wp-model Typed \
  -wp-rte -rte-initialized port -wp-fct port -wp-prover qed
```

For the control, insert `-cpp-extra-args=-DFIELD_INIT` before `-then`.
The validity precondition concerns the fixed field actually read.
The flexible payload is not accessed or represented as a fixed array.

[ISSUE.md](ISSUE.md) is a local filing draft. Recorded comparisons are in
[evidence-arsenic](evidence-arsenic/results.json) and
[evidence-selenium](evidence-selenium/results.json). Follow the
[Frama-C bug-reporting guidelines](https://www.frama-c.com/html/bug_reporting_guidelines.html)
and attach the source, script and evidence. No external issue has been submitted.

The project workaround names the initialized fixed UDP fields and keeps payload
requirements on the actual buffer/ranges. It is an annotation change, not a C
implementation change or a general proof of flexible-array initialization semantics.
