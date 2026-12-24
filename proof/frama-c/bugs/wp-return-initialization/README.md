# WP modular return-value initialization

This standalone example leaves one initialization goal unproved in WP even
though the callee returns the constant `7` and has that return value specified.
It reproduces with both Typed and Bytes on Frama-C 33.0 (Arsenic). Analysis-time
inlining or Eva followed by WP resolves the example. This is a suspected WP
limitation, not a C runtime error or a demonstrated unsound proof result.

Run all four comparisons with:

```sh
python3 reproduce.py
```

The script checks the expected outcomes and writes commands, JSON goal reports
and logs under ignored `out/`. The retained `evidence/` directory records this
installation's results. Qed alone suffices; no external prover is needed.

[ISSUE.md](ISSUE.md) is a local English filing draft following the
[Frama-C reporting guidelines](https://www.frama-c.com/html/bug_reporting_guidelines.html).
Attach `repro.c`, `reproduce.py`, and `evidence/` to the `bug_report` template.
Nothing has been submitted upstream. The draft asks whether this is an expected
limitation and whether a modular specification workaround exists.
