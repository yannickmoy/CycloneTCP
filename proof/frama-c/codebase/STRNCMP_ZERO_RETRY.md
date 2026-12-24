# Local strncmp axiom and IPv6 parser retry

The requested `strlen(s1) >= n` condition is now in the local
[`strncmp_zero` axiom](../models/string-no-non-escaping/__fc_string_axiomatic.h).
The runner pins both `string.h` and its companion header, validates their exact
changes, and records their hashes. The installed Frama-C files and production C
are unchanged by this retry.

The [reproducer and filing draft](../bugs/strncmp-zero-length/README.md) compare
Frama-C 33.0 and 34.0. The guarded form resolves a symbolic-prefix timeout.
For valid NUL-terminated strings this is an equivalent case split; the evidence
does not demonstrate an unsound original axiom. No issue was submitted.

## Result

Frama-C 33.0, Bytes, Qed/Alt-Ergo/Z3/CVC5; Eva starts from the existing
48-byte initialized arbitrary input, with its last byte NUL and a separate output.
This covers strings of length 0 through 47 in that storage arrangement, not every
heap allowed by the contract.

| Attempt | Independent WP | Eva+WP |
| --- | --- | --- |
| Guarded axiom with previous constant options | 203/208 goals Valid | 104/105 goals Valid; length assertion remains Unknown |
| Guarded axiom, constant initialization, selective union aliases, 10 s | 203/208 goals Valid | **105/105 goals Valid; all 117 target-body properties Valid** |

The final combined result is `context_proved`, with all four entry requirements
and all four wrapper call checks Valid. There are no blocking model warnings.
The nonfatal unsupported statement-specification diagnostic from the inlined
byte-swap helper remains visible; the runner does not suppress it.
Independent WP still has five unresolved obligations: four initialization checks
and preservation of an output-initialization loop invariant. Their exact identities
are in [the recorded result](strncmp-zero-ipv6-results.json). Combined success is
not reported as an independent full-contract proof.

The axiom edit alone did not repair the literal-specific failure. In this
configuration `-wp-no-init-const` prevented use of the contents of `"::"`, despite
`-wp-literals`. `-wp-init-const` enables the needed facts. Its additional IPv6
union constants must be represented in memory using `-wp-alias-vars`; otherwise
WP emits Hoare/union soundness warnings. The successful profile lists those six
constants explicitly, keeps Bytes, and leaves unrelated targets' constant policy
unchanged. The active target manifest and the runner now support this setting.

## Replay

From the repository root, with the recorded toolchain on `PATH`:

```sh
python3 proof/frama-c/codebase/verify_codebase.py \
  --all-codebase --individual \
  --selection-file proof/frama-c/codebase/shared-blockers-r2-ipv6-selection.json \
  --target-overrides proof/frama-c/codebase/strncmp-zero-ipv6-targets.json \
  --out proof/frama-c/codebase/out-strncmp-zero-human \
  --jobs 1 --prover-jobs 2 --timeout 10 --wall-timeout 180 \
  --eva-timeout 60 --context-wp-timeout 120 \
  --contract-interfaces --context-after-proved --continue-on-model-warnings \
  --string-model local-no-non-escaping --eva-before-wp
```

The runner's nonzero exit reports the incomplete independent proof even when
its separate combined result succeeds. Use a fresh output directory for each run.
Changing a model requires rerunning Eva from source; older saved projects contain
the old parsed axiom.

Open the completed Eva+WP attempt:

```sh
python3 proof/frama-c/gui.py \
  proof/frama-c/codebase/out-strncmp-zero-final/ipv6__ipv6.c/ipv6StringToAddr/eva/ipv6StringToAddr/combined/command.txt
```

After the human replay, replace `out-strncmp-zero-final` with
`out-strncmp-zero-human`. The helper loads that saved Eva state and keeps the WP
model, aliases, constant settings and prover limits. `--print` validates and
displays the launch command without opening another GUI.

Validation: 54 Python tests and 101 subtests passed, including companion-model
tampering checks. Native approved-token checks passed before and after both runner
attempts. The standalone model comparison was repeated on 33.0 and 34.0; the full
project function was analyzed on 33.0 only. Earlier broad-pass results retain their
original model hashes and are not recertified by this targeted retry.
