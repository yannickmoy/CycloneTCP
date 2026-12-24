# Region/string.h compatibility failure

Including Frama-C's standard, unmodified `<string.h>` makes WP with the Region
memory model abort on a trivial identity function that calls no string operation.
The failure is reproduced on **Frama-C 33.0 (Arsenic), Linux x86_64**. It is an
analysis failure, not an observed unsound proof result. Newer releases have not
been tested for this report.

## Reproduce

From this directory:

```sh
python3 reproduce.py
```

Only Frama-C and Python 3 are needed; Qed handles the successful controls. No
project dependencies, custom libc models or external provers are used. Set
`FRAMAC=/path/to/frama-c` to select another installation. Fresh logs and command,
version and hash metadata go to ignored `out/`; use `--out DIR` to choose another
location. Captured evidence from the original run is retained in `evidence/`.

| Configuration | Observed outcome |
| --- | --- |
| Region, no string header | Success, two scheduled goals proved by Qed |
| Region, standard string header | Exit 1: `Attempt to load int without region` |
| Region plus `-region-logic`, standard string header | Same failure |
| Bytes+raw, standard string header | Success, two scheduled goals proved by Qed |

The script checks exit codes, the failure signature, and successful goal totals.
It exits nonzero if the recorded contrast no longer occurs, including when a
future version fixes the problem. The displayed successful total is 4/4 because
Frama-C also counts one terminating and one unreachable goal; two goals were
actually scheduled. This small functional-contract test is not a complete RTE
verification experiment.

The [issue draft](ISSUE.md) contains the reproduction command, expected and actual
results, scope and attachments. Region's documented limitations concerning
ACSL-only accesses may explain the failure, but the header-only trigger makes
this a useful standard-library compatibility report.

## Filing

Follow the [Frama-C reporting guidelines](https://www.frama-c.com/html/bug_reporting_guidelines.html):
open the [new issue page](https://git.frama-c.com/pub/frama-c/issues/new), select
`bug_report`, and transfer the English draft into its fields. Attach `repro.c`
and the evidence, or this whole directory excluding `out/`. The draft is local;
no issue has been submitted. Its headings are not asserted to match the current
GitLab template exactly. Check reproduction on the current release and for an
existing issue before filing.
