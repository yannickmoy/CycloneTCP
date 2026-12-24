# First deeper-review batch

All 24 selected functions passed a fresh independent WP run and a separate
generated-context Eva+WP run. The runner's input, native executable-equivalence
and evidence checks completed; checkpoints were revalidated before updating the
investigation queue. These are source-bound follow-up results, not a simultaneous
proof of the whole codebase. The original 6,613-function sweep remains unchanged.

The batch contains seven parity helpers, two network accessors and fifteen core
helpers that previously had successful obligations but no explicit review decision.
Only annotations and proof configuration changed; executable C is unchanged.

## Repairs and review decisions

- The seven parity helpers operate solely on `uint32_t` values using XOR,
  complement, AND and constant shifts of 1, 2, 4, 8 and 16. The compiled bodies
  have no memory accesses, calls or loops. Their safe guards simplify away, so a
  zero remaining RTE count is documented per function rather than treated as a
  missing proof. Each still has seven nonempty WP obligations, including the new
  `result <= 1` guarantee. Complete mathematical parity correctness is not claimed.
- `netGetDefaultSettings` and `netGetDefaultContext` use Bytes with the referenced
  global listed in `-wp-alias-vars`. This removes the extra separation hypotheses;
  warnings are not suppressed. Their output/return contracts are refined.
- Initialization guarantees name the actual output fields, avoiding a claim that
  structure padding is initialized. The whole-object settings frame includes
  untouched bytes, so its dependency clause retains the old object as an input.
  This does not require the caller's output storage to be initialized.
- Source-based From runs separately validated the assigns/from clauses for all
  nine changed contracts in generated entry contexts. This dependency check has
  narrower scope than the independent WP proofs.
- The other fifteen compiled bodies were reviewed individually. They use field
  operations and bounded loops with existing contracts and have no unresolved
  callee specifications in the selected profile.

## Coverage limits

The machine model is x86_64 with the recorded feature configuration and local
string model. Combined proofs retain their generated-entry scope. In particular:

- `BSD_SOCKET_SET_ERRNO` expands to no operation for the two errno helpers.
- `memPoolGetStats` covers the fixed-pool-disabled branch, including nullable and
  aliased output pointers; it does not verify the enabled pool implementation.
- `tcpIsDuplicateAck` covers window scaling enabled with the existing shift-bound
  precondition. The separate disabled-profile annotation issue remains open.
- None of these proofs establishes behavior of a physical network device or a
  different RTOS backend. Caller obligations remain part of the contracts.

## Evidence and replay

The [result record](review-wave1-results.json) contains all 24 per-function reviews,
WP counts, combined property reports, From checks and source/evidence hashes.
The [incremental patch](review-wave1.patch) includes the annotation refinements and
reviewed target settings. Large raw artifacts are ignored under
`out-review-wave1/expanded-final`; earlier diagnostic runs remain separate.

From the project root, with the recorded toolchain on PATH:

```sh
python3 proof/frama-c/codebase/verify_codebase.py \
  --all-codebase --individual \
  --selection-file proof/frama-c/codebase/review-wave1-selection.json \
  --jobs 1 --prover-jobs 1 --timeout 5 --wall-timeout 60 \
  --diagnostic-wall-timeout 20 --eva-timeout 20 --context-wp-timeout 45 \
  --eva-before-wp --eva-gate-wp --contract-interfaces --context-after-proved \
  --string-model local-no-non-escaping \
  --out proof/frama-c/codebase/out-review-wave1-replay
```

Use a new output directory for a fresh run. For GUI investigation of the settings
helper in the saved combined setting:

```sh
python3 proof/frama-c/gui.py proof/frama-c/codebase/out-review-wave1/expanded-final/core__net.c/netGetDefaultSettings/eva/netGetDefaultSettings/combined/command.txt
```

Its outer `command.txt` replays independent WP. Other functions use the same
directory pattern with `/` in the source filename replaced by `__`.

The queue now links these 24 identities to their review record. This closes their
current function-level review under the stated scope; it does not mark untouched
functions reviewed or update historical cumulative totals automatically.
