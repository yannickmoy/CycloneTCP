# WP `calls` annotation on a normalized expression

Frama-C 33.0 (Arsenic) and 34.0 (Selenium) preserve a `calls exchange` annotation on a generated
sequence block when an indirect call participates in a shift or compound
assignment. WP then reports the inner call as missing its `calls` specification.
This is a conservative proof obstruction, not a demonstrated unsound result.

The small [reproducer](repro.c) requires only Frama-C/WP and Qed. It has no project,
SDK, Eva or modified libc dependency. Reproduce in a new directory:

```sh
python3 reproduce.py --out out-reproduction
```

| Case | Contract goals Valid | WP recognizes call target |
| --- | ---: | --- |
| Assignment to matching `uint8_t` destination | 6/6 | Yes |
| Shifted callback result | 1/4 | No |
| Compound assignment | 1/4 | No |
| Explicit `uint8_t` temporary, then shift | 7/7 | Yes |

These are contract/call-target checks, not full RTE proofs. The normalized C shows
where the annotation is attached. An explicit temporary is a successful control
and a possible source workaround, but changes executable C. It has not been
applied to the production SPI read functions merely to obtain a proof.

[ISSUE.md](ISSUE.md) is a draft for the repository's `bug_report` template, following
the [Frama-C reporting guidance](https://www.frama-c.com/html/bug_reporting_guidelines.html).
No issue has been submitted. Evidence records exact commands, version, source hash,
logs, normalized C and JSON goal reports. The runner asserts both failing cases
and successful controls so changed behavior is visible.

## Recent-release check (2026-12-24)

The unchanged reproducer was rerun with the official Linux Frama-C 34.0 Selenium
binary, extracted into an isolated workspace directory without running its installer.
The results are identical to 33.0 for all four cases; see
[evidence-selenium/results.json](evidence-selenium/results.json). Exact commands,
normalized C and logs are beside that report. The regular proof toolchain remains 33.0.

The [official download page](https://www.frama-c.com/html/get-frama-c.html) lists 34.0
as the current release. Its [changelog](https://www.frama-c.com/html/changelog.html)
does not list a fix for this normalization/calls issue. A public-tracker duplicate
search found no matching report in the results inspected; this is not a guarantee
that no report exists. This local draft has not been submitted.
