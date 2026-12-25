# Buffer concatenation investigation

Follow-up: [MV_SMI.md](MV_SMI.md) records the next driver proof checkpoint.

Follow-up to [RESUME_PROOFS.md](RESUME_PROOFS.md). [Evidence index](concat-results.json), [incremental annotation patch](concat-annotations.patch).

## Result and scope

`netBufferConcat` remains **unresolved**. The final frozen independent run reports **106/120 scheduled WP goals Valid** (runner status `unproved`). Combined target properties: `{'Partially proven': 9, 'Valid': 72, 'Unknown': 9}`. These are candidate annotations, not a complete safety or termination certificate. Proved properties may depend on unresolved invariant/assertion obligations. The console numerator also includes termination/unreachability bookkeeping; this report counts the actual JSON goal schedule.

The contracts accept exact self-concatenation or separated metadata, all offsets and requested lengths, capacity failures, empty source buffers/chunks, and uninitialized payload bytes. Partial metadata overlap is excluded. Source address/length fields and the header fields read by the body must be initialized; payload bytes, source size fields and the separate source maximum need not be initialized. Destination storage must cover its declared capacity. Active pointers may be null or live/one-past; the described nonempty payload ranges must be readable. No data bytes are copied by this function.

Both loop variants, descriptor/header separation facts, and explicit metadata-preservation cuts are checked proof obligations. Remaining failures concern initialization/pointer-range preservation and byte-memory frames; see the exact goal records in JSON. No assumption or admitted lemma replaces them. WP continues to warn about skipped unsupported alignment/function-pointer guards and the void-pointee checks; the raw reports are retained.

## Context and caller checks

The primary finite Eva context uses four-descriptor buffers, counts 0..4, lengths 0..8, offsets 0..33 and requested lengths 0..40, with separate buffers or exact self-aliasing. It initializes only fields read by the function. Additional fixed three-chunk calls exercise a null and a one-past pointer in an empty middle chunk. Their quantified validity preconditions remain partly Unknown in Eva, so these additional calls are **not** counted as established caller closure. The initial wider Cartesian null/one-past experiment lost precision through state merging; it is retained as a diagnostic, not silently discarded coverage.

Reached actual IPv4 caller checks remain Valid: ICMP error concatenation **10/10**, fragmentation concatenation **10/10**, and subsequent ICMP checksum **6/6**. Other call sites are not certified; Dead paths do not count.

## Controls and limitations

A small void-pointer control leaves Eva's void-pointee check Unknown while WP discharges it from a byte-pointer fact. A separate null-plus-zero control passes its generated checks under the installed model. These results concern the installed analysis model, not an independent claim about every C pointer-arithmetic interpretation.

A small descriptor-store control isolates initialization preservation of untouched header fields: the full control retains one unresolved goal. Splitting its paths and allowing a longer focused proof still leaves an initialization postcondition open. An attempted statement contract is explicitly skipped by this WP version and was not adopted. Typed-model diagnostics encounter incompatible-pointer casts and Why3 translation failures; Bytes remains selected. These are observed analysis limitations, not evidence of a concrete runtime defect or a proved model bug.

Native executable-token/preprocessor checks pass. The 29 proof-policy tests and reverse patch check pass; report-integrity checking confirms the 120-goal schedule and its 14 unresolved goals. The run manifest, source/model/configuration hashes, commands, exact failed properties and diagnostic controls are indexed in JSON. Historical checksum/getter evidence remains bound to its own earlier sources; this checkpoint does not recertify untouched functions.

The first final caller replay accidentally reused a relative output path and replaced an earlier diagnostic. That superseded directory is excluded as evidence for the earlier source; the indexed final caller replay uses fresh absolute output paths.

## Replay

From the CycloneTCP root, use a fresh output directory:

```sh
python3 proof/frama-c/codebase/verify_codebase.py \
  --all-codebase --individual \
  --selection-file proof/frama-c/codebase/concat-selection.json \
  --target-overrides proof/frama-c/codebase/concat-targets.json \
  --out proof/frama-c/codebase/out-concat-replay \
  --jobs 1 --prover-jobs 3 --timeout 2 --wall-timeout 240 \
  --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces \
  --context-after-proved --continue-on-model-warnings \
  --string-model local-no-non-escaping --eva-before-wp
```

GUI replay: `python3 proof/frama-c/gui.py` with the final target's `command.txt`. Regenerate Eva after source changes. The IPv4 caller command and frozen local source hashes are indexed separately.

Continue with MV88E6060 register-access helpers, then the remaining investigation queue. This function stays open for metadata-frame proof work.
