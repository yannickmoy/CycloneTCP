# Base checksum initialization and switch getters

Follow-up: [BUFFER_CONCAT.md](BUFFER_CONCAT.md) records the still-unresolved concatenation proof.

This continues [CHECKSUM_TWO.md](CHECKSUM_TWO.md). The [evidence index](resume-proof-results.json) records separate frozen runs, exact source/model hashes, tool versions, unresolved properties and replay commands. Production executable C is unchanged.

## Results

The base checksum now proves **101/101 scheduled independent WP goals**, including the three word-load initialization obligations that were previously open. Two empty ghost helpers expose the byte-to-word implications. Their separate Bytes-model proof proves **4/4 goals**, with all reported postconditions, frames, termination and exit properties Valid. Removing the fourth initialized-byte requirement leaves the 32-bit postcondition unproved, while the 16-bit control still passes.

The helper postconditions are proved dependencies, not added axioms. A global-lemma experiment caused Why3 translation failures; it was not adopted. The large translation-unit experiment left one helper goal unresolved, so the accepted closure explicitly uses the separate helper proof with the same definitions and machine/memory model. Unnecessary allocation clauses were removed from the helpers and new getter contracts; the final nine-function replay succeeds without those guarantees.

**Alignment is still open.** WP skips unsupported alignment guards, so 101/101 is not complete runtime-safety certification. The combined checksum report retains alignment Unknowns, Partially proven properties and Degenerated warnings. No check was suppressed.

Eight switch getters also complete their independent schedules. Their guarded contracts accept null interfaces on branches that do not access the bus, retain all byte-sized port values, bound returned enumeration values, and expose pointer validity separately from initialization. The latter matters because WP drops initialization-bearing predicates in pure validity goals. These proofs remain conditional on the existing register-reader contracts and named callback model.

| Function | Independent WP goals | Combined context target properties |
| --- | --- | --- |
| `ipCalcChecksum` | 101/101 | 17 Partially proven, 50 Valid, 3 Unknown |
| `ksz8863GetLinkSpeed` | 27/27 | 17 Valid |
| `ksz8863GetDuplexMode` | 27/27 | 17 Valid |
| `ksz8864GetLinkState` | 20/20 | 13 Valid |
| `ksz8864GetLinkSpeed` | 28/28 | 17 Valid |
| `ksz8864GetDuplexMode` | 28/28 | 17 Valid |
| `ksz8873GetLinkSpeed` | 27/27 | 17 Valid |
| `ksz8895GetLinkSpeed` | 27/27 | 17 Valid |
| `ksz8895GetDuplexMode` | 27/27 | 17 Valid |

The four `ksz8863/8864/8873/8895ReadSwitchReg` dependencies remain unresolved. Each combined result has 69 Valid and 3 Unknown target properties. Their converted PHY reads lose the `calls` annotation during normalization; WP reports unknown callees and unsupported valid-function checks. Three independent runs hit their wall limit; KSZ8895 completed at 57/84. A separate structural-predicate diagnostic reached 67/84 for KSZ8863, but retained 17 unresolved goals and was not adopted. Getter success does not close these dependencies or validate physical SPI/SMI/NIC behavior.

## Regressions and scope

A separate fourteen-function frozen replay retained `ipCalcChecksumEx` **72/72**, `ipCalcUpperLayerChecksum` **21/21**, and `ipCalcUpperLayerChecksumEx` **24/24**. The ICMP checksum call retained **6/6 Valid preconditions**; TCP reset and NBNS UDP send-buffer retained **9/9** each. The separate IPv4-context UDP path is Dead and contributes no successful check.

Packet-handler independent goals and Typed/union limitations remain as recorded previously. Finite packet contexts retain their size, startup, alias, zero-MTU and backend restrictions. Getter contexts use initialized interfaces, all port values and all modeled SPI/SMI/NIC choices, plus null-interface calls on no-bus branches. They do not cover arbitrary board effects, DMA, interrupts or concurrency.

The final nine-function run follows removal of the unused allocation clauses. Wrapper and packet regressions retain their own preceding manifest; the reader investigation has another manifest. No untouched function is implicitly re-certified.

## Artifacts and replay

The [incremental annotation patch](resume-proof-annotations.patch) is relative to the per-file checkpoints identified in the JSON record, not upstream. It contains eight getter contracts duplicated in declarations, eight additional checksum assertions and three ghost calls. Supporting files include the two [ghost helpers](../helpers/byte_word_initialization.c), their [contracts](../helpers/byte_word_initialization.h), eight contexts and the proof-policy context entries. Their hashes are indexed separately.

Native token/preprocessor comparisons and frozen input checks passed. The 29 proof-policy tests passed. Basic report-integrity checks passed for all nine targets and both helpers; the empty helper bodies have an explicit no-RTE exception. These checks are not independent proof-certificate validation.

From the CycloneTCP root, replay the final targets into a fresh directory:

```sh
python3 proof/frama-c/codebase/verify_codebase.py \
  --all-codebase --individual \
  --selection-file proof/frama-c/codebase/resume-closed-selection.json \
  --target-overrides proof/frama-c/codebase/resume-closed-targets.json \
  --out proof/frama-c/codebase/out-resume-closed-replay \
  --jobs 3 --prover-jobs 2 --timeout 5 --wall-timeout 180 \
  --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces \
  --context-after-proved --continue-on-model-warnings \
  --string-model local-no-non-escaping --eva-before-wp
```

Also rerun the mandatory helper command indexed at `out-resume-next/helper-final/command.txt`; do not accept caller proofs without their helper dependency. Use fresh output paths. The corresponding negative command is intentionally unproved. The broader regression selection is `resume-proof-selection.json` with `resume-proof-targets.json`. Runner nonzero status reflects unreviewed/qualified targets and must be interpreted with the completed summary.

GUI replay uses `python3 proof/frama-c/gui.py` with the base checksum or getter `command.txt` under `out-resume-closed-final`. Keep the helper unit and forced helper header, which enable the ghost calls. Regenerate Eva after source changes.

## Continuing work

Investigate `netBufferConcat` next, preserving self-concatenation, empty chunks, offset/capacity errors and uninitialized payload storage. Its first bounded Eva context has 48 Valid runtime properties and one Unknown void-pointer object-validity check. Base-checksum alignment, register-reader normalization, packet callee closure and the broader investigation queue remain open.
