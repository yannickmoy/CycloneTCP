# strncmp length-case split: WP reproduction and filing draft

The requested `strlen(s1) >= n` guard has been added to the project's local
`strncmp_zero` axiom. This directory isolates its effect without any project
headers, Eva state or changes to the installed Frama-C library.

On both Frama-C **33.0 Arsenic and 34.0 Selenium**, the symbolic-prefix assertion
in [repro.c](repro.c) times out with the bundled axiom and proves with the explicit
case split. These are selected-assertion experiments, not full RTE certificates.
The observed improvement is a specification/automation issue; **no unsound result
from the original axiom has been demonstrated**. The report explains why the
guard is redundant for valid NUL-terminated strings.

Use [ISSUE.md](ISSUE.md) as the filing draft. It includes a separate literal
control: `-wp-no-init-const` prevents this proof even with `-wp-literals`, for
both forms of the axiom. Enabling `-wp-init-const` resolves that control.
No issue has been submitted externally.

## Replay

From this directory, with Frama-C and the selected provers on `PATH`:

```sh
python3 reproduce.py --out out-reproduction
```

Use `--frama-c /path/to/frama-c` to compare releases, and
`--why3-config /path/to/why3.conf` when a project-specific Why3 configuration is
needed. `--provers qed,alt-ergo` also isolates the prover used by the recorded
successful guarded goal. The default portfolio is Qed, Alt-Ergo, Z3 and CVC5,
with a three-second timeout. Each output directory must be new.

The script saves exact argv, logs, per-goal JSON, versions and header/source
hashes. It generates an isolated companion-header copy with exactly one edit;
it never writes to the Frama-C installation. It reports outcomes without assuming
that another version or prover must reproduce a timeout.

Recorded runs: [Arsenic results](evidence-arsenic/results.json) and
[Selenium results](evidence-selenium/results.json). `out-*` directories are
temporary; the `evidence-*` directories are intentional report attachments.

To inspect the original symbolic case in the GUI:

```sh
frama-c-gui repro.c -machdep x86_64 -wp -wp-model Bytes \
  -wp-fct prefix_length -wp-prop @assert \
  -wp-no-init-const -wp-no-init-summarize-array -wp-literals -wp-pruning \
  -wp-prover qed,alt-ergo,z3,cvc5 -wp-timeout 3
```

For the patched case, add the force-include argument recorded by the script in
`out-reproduction/guarded-prefix_length-no-init-const/command.txt`. Its header
must be imported before `string.h`; simply adding an include directory is not
sufficient for a quoted include from the installed header.

Follow the [Frama-C reporting guidelines](https://www.frama-c.com/html/bug_reporting_guidelines.html),
choose the `bug_report` template, and attach `repro.c`, `reproduce.py`, the
model [patch](../../models/string-no-non-escaping/strncmp-zero.diff), and the
two evidence directories. The draft asks whether an axiom refinement or a derived
lemma is preferred; it does not claim that a timeout establishes a semantic bug.
