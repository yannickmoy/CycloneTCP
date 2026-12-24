# Eva equality-domain path-loss reproducer

A standalone 24-line C reduction of the filter-insertion analysis problem.
There are no project dependencies, headers, ACSL assumptions, solver requirements,
or custom library models. `repro.c` uses Eva's `Frama_C_show_each_*` diagnostic
builtin; the native witness supplies its ordinary C implementation.

From this directory:

```sh
./reproduce.sh
```

This runs four domain configurations, the separate-call-site workaround, and a
native witness. Logs and the native binary go into ignored `out/`. Override
`FRAMAC` or `CC` to select tools. The script exits nonzero if the characteristic
failure no longer reproduces, or if a control/witness check fails; that is useful
when testing a future fixed version, not a claim that the future version is wrong.

Observed with Frama-C 33.0 (Arsenic):

| Configuration | Observed result |
| --- | --- |
| `cvalue,equality` | `insert` and `main`: `NON TERMINATING FUNCTION`; final diagnostic unreachable |
| `cvalue` | final `reached = 1` |
| `cvalue,gauges` | final `reached = 1` |
| `cvalue,symbolic-locations` | final `reached = 1` |
| `cvalue,equality`, separate calls with definite table addresses | final `reached = 1` |
| Native execution, both possible table indices | `reached = 1` for each |

All slots are statically zero-initialized. The two-iteration loop must select the
first slot, set `reached` to 1 and return. The volatile read is masked to an index
of 0 or 1. Both concrete possibilities are exercised by `witness.c`, which includes
the exact `repro.c` code and calls its renamed entry point. The failure appears
to be a loss of feasible paths, potentially an unsound analysis result, rather
than an ordinary precision loss. Its internal implementation cause is not known.

`evidence/` contains the captured full logs, native witness output, environment
metadata and source/log hashes. The precision-setting messages show the selected
domains in the Eva stage. `split_entry.c` preserves both choices while using
separate calls; it is a workaround/control, not the failing reproducer.

## Filing

Follow the [Frama-C bug-reporting guidelines](https://www.frama-c.com/html/bug_reporting_guidelines.html):
open the [new issue page](https://git.frama-c.com/pub/frama-c/issues/new), select
`bug_report`, and transfer the English text from [ISSUE.md](ISSUE.md) into the
corresponding template fields. Attach `repro.c` and the evidence logs; attaching
this whole small directory also includes the script and controls.

The issue template itself was not accessible anonymously during preparation
(the new-issue endpoint returned access denied and the raw-template endpoint
returned an access notice). The draft covers the problem, reproduction, expected
and actual results, versions, impact and attachments; adjust the field headings
to the displayed template when filing. No issue has been submitted.
