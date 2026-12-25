# SNMP response metadata initialization

Follow-up to [SNMP_FORMATTER_CONTEXT.md](SNMP_FORMATTER_CONTEXT.md). [Evidence index](snmp-response-results.json), [annotation/runner patch](snmp-response-annotations.patch), [WP crash reproducer](contexts/inline_statement_label_control.c).

`snmpInitResponse` now passes **191/191 independent actual-body WP goals**, with the overhead helper's full contract independently checked at **49/49** and all **five original-source call preconditions Valid**. The modular-only attempt passes **170/171 goals**. Its remaining obligation is initialization of the local status returned by `snmpComputeMessageOverhead`; the printed goal asks for `Init_error_0 = true` without a corresponding initialization fact. The callee's return-value alternatives do not establish that separate model flag. This modular model limitation remains recorded. It is handled in the separate full-body proof below without an assumed initialization fact. The actual-body combined context has **129 Valid target properties**, all **21 caller preconditions Valid**, and both preserved-storage assertions Valid. From validates all **26 dependency clauses**.

The definition contract requires a writable complete context and initialization of only the fields read. Three copied pointer values must be null or object pointers; their pointees need not be readable or initialized. The v1 response enterprise length is required only when that version is selected. All int32 versions and size_t lengths, including invalid versions, capacity failures and unsigned wrap, remain in scope. The contract records the 23 metadata assignments, preserves unrelated storage, and forwards the overhead helper's success-region guarantee. It does not assert nonwrapping mathematical header reservations for arbitrary lengths.

The public declaration occurs while `SnmpAgentContext` is incomplete through circular headers. Its old conflicting placeholder was removed; the detailed field contract is on the definition. Modular callers need that definition unit parsed to obtain the contract. The accepted context includes the actual source and helper body. Copied pointer fields share a choice among null, live and one-past addresses of an unwritten array; other pointer layouts are covered only by the independent theorem's assumptions. Response payload and `bufferLen` remain unwritten.

The initial attempt stopped at the runner's clean-Common prerequisite after the preceding verified dependency annotations. The pinned-source check now permits annotation-only token changes in **only `cpu_endian.c` and `cpu_endian.h`**, while retaining the pinned revision, before/after source hashes and rejection of other modified dependency files. Worktree and staged edits are both checked. Four new regression cases cover accepted annotations, changed executable tokens, another modified file and a staged-only other-file edit. All 26 baseline tests and 29 policy tests pass. Native token/preprocessor checks pass; no executable C was changed.

The first proof attempt had three additional pointer-value failures, now discharged by the explicit copied-pointer requirements. Inlining the actual overhead helper produced 191/191 scheduled goals, but WP skipped its generated statement contract, so those two runs are **excluded as certificates**. Performing statement-contract conversion in a later phase exposes ten explicit checks, then crashes WP with `Wp__NormAtLabels.LabelError`. A five-line scalar/pointer example reproduces the same exit-125 failure. The base profile remains modular; no optional inlining-runner change was retained. Generic unsupported WP alignment/function-pointer guard classes remain outside any independent certification claim.

The accepted composition uses [verify_response_body.py](verify_response_body.py). It first checks the real callee contract, then generates a temporary view omitting only that callee's ACSL contract, and inlines the actual implementation to prove the unchanged caller contract. The original modular run proves every callee entry requirement separately. The view has identical executable tokens and byte-identical native preprocessing, and its parsed caller has no residual statement contract. All 191 body goals pass, including 106 RTE/initialization goals. Source/configuration manifests are frozen before and after. No production contract is removed or weakened. The composed result concerns scheduled WP checks; generic unsupported guard classes remain excluded.

Replay the modular baseline from the CycloneTCP root into a fresh output directory:

```sh
python3 proof/frama-c/codebase/verify_codebase.py \
  --all-codebase --individual \
  --selection-file proof/frama-c/codebase/snmp-response-selection.json \
  --target-overrides proof/frama-c/codebase/snmp-response-targets.json \
  --out proof/frama-c/codebase/out-snmp-response-replay \
  --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 \
  --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces \
  --context-after-proved --continue-on-model-warnings \
  --string-model local-no-non-escaping --eva-before-wp
```

Then replay the independent body/interface composition using that baseline:

```sh
python3 proof/frama-c/codebase/verify_response_body.py \
  --modular-run proof/frama-c/codebase/out-snmp-response-replay \
  --out proof/frama-c/codebase/out-snmp-response-body-replay
```

Exact argv, source/configuration hashes, tool versions, diagnostic schedules and the crash backtrace are indexed. No issue was submitted externally. Further work continues on the unresolved queue.
