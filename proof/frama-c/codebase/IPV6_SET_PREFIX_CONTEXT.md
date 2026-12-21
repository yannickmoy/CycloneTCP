# ipv6SetPrefix: Eva/WP success and caller obligations

The rerun with the revised runner accepts `ipv6SetPrefix` as `context_proved`:
**37 of 37 function obligations are Valid**, and **18 of 18 WP goals pass**
(17 by Qed, one by Alt-Ergo). Eva proves both alignment assertions before WP.
The `\aligned not yet implemented` messages remain visible in the log and no
longer stop analysis or reject the completed result.

The function's five entry preconditions have four Valid statuses and one Unknown.
The same statuses appear at the generated wrapper's call. The Unknown condition
is the requirement that a non-null interface has an initialized, valid
`netContext`. This is a caller obligation, not a defect in the function's proof.
Both views of these preconditions are preserved separately in the JSON record.

This remains a generated-entry-context result, with Eva context depth and width
both set to one. It does not establish coverage of every memory state allowed by
the function contract. Independent WP still reaches the 45-second wall-clock
limit; the full-contract proof count is unchanged. The generated wrapper and
production C have not been changed by this runner update.

The [result record](ipv6-set-prefix-context-results.json) preserves the source and
runner hashes, profile, tool versions, results and evidence hashes. Raw outputs
are in ignored `out-ipv6-set-prefix-warning-policy/`; historical result records
have not been reclassified.

## Shared runner policy

All runners now use the same blocking-warning list. The substring
`not yet implemented` is no longer a blocker during execution or acceptance.
Actual unproved goals and target properties still prevent proof acceptance;
existing checks on reports, coverage and other blocking diagnostics remain.

For Eva and combined Eva/WP property reports:

- `target_properties`, `target_status_counts` and `unproved_target_properties`
  cover the target's obligations, excluding its own entry preconditions.
- `entry_preconditions` and `entry_precondition_status_counts` preserve its
  function-level `precondition` rows, whose statuses aggregate caller checks.
- `wrapper_call_preconditions` and `wrapper_call_precondition_status_counts`
  preserve checks at the generated wrapper's call.
- `precondition of <callee>` rows inside the target remain target obligations,
  including recursive calls. Postconditions, assertions and frame obligations
  remain target obligations too.

Combined acceptance still requires a reachable target, nonempty property and WP
reports, every scheduled WP goal, and Valid target properties. The result retains
`scope: generated-entry-context` and `full_contract_certificate: false`.

Validation: 106 runner tests pass (29 shared, 38 core, 28 codebase, 11 TCP),
including process continuation after the warning, successful function proof with
an unknown wrapper precondition, and rejection of unknown body/callee properties.

## Replay

From the CycloneTCP root:

```sh
python3 proof/frama-c/codebase/verify_codebase.py --dirs ipv6 \
  --functions ipv6SetPrefix --individual \
  --string-model local-no-non-escaping --eva-before-wp \
  --jobs 1 --prover-jobs 1 --timeout 5 --wall-timeout 45 \
  --eva-timeout 60 --context-wp-timeout 120 \
  --out proof/frama-c/codebase/out-ipv6-set-prefix-warning-policy-replay
```

Exit 1 is expected while independent WP remains unresolved. Inspect
`context_proof.status` in the summary for the separate combined result.

After replay, open WP on the saved Eva state with:

```sh
python3 proof/frama-c/gui.py \
  proof/frama-c/codebase/out-ipv6-set-prefix-warning-policy-replay/ipv6__ipv6.c/ipv6SetPrefix/eva/ipv6SetPrefix/combined/command.txt
```

For the completed local run, omit `-replay` from the directory name. Its GUI
command was validated with `gui.py --print` without opening a desktop window.
