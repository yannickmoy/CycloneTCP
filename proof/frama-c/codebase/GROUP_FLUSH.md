# IGMP and MLD unused-group flushing

Follow-up to [GROUP_DELETE.md](GROUP_DELETE.md). [Evidence index](group-flush-results.json), [annotation patch](group-flush-annotations.patch), [context replay](verify_group_flush_context.py).

`igmpHostFlushUnusedGroups` and `mldNodeFlushUnusedGroups` each pass **45/45 independent WP goals**, **30 Valid combined body properties**, **63 Valid context caller requirements**, **five Valid requirements on helper calls**, and **17 Valid controls**. Both are registered as proved. The group-status and deletion callees are rechecked at 14/14 independent goals per protocol. Those repeated helper goals are not counted as new functions. From validates three dependency clauses per protocol, including both helpers.

Each row is cleared exactly when it was active, had no retransmissions pending, used INCLUDE filtering and had a zero filter count. Every other state is preserved, and only the state column may be modified. The four IGMP rows and eight MLD rows admit every state, mode and unsigned count representation. The functions read no source-array elements, so no source-count capacity bound is required. Initialization follows the actual short-circuit conditions: inactive counters and skipped ALLOW/BLOCK/mode/filter-count fields may remain unwritten. No separation requirement is introduced.

The loops have bounds, initialized states, an unchanged suffix, the exact processed-prefix result, a state-column frame and a decreasing variant. The current native/proof profile leaves the subsystem trace macro undefined. Explicitly defined tracing remains outside the guarded contracts. A debug-level-5 parse/native control confirms the unreviewed branch is selected. No logging define or executable C was changed to obtain a proof.

The final harnesses use nine alternative cases: arbitrary metadata in all rows; all inactive rows with unwritten metadata; each retransmission and filter short-circuit branch; last-row deletion; and simultaneous first/last deletion. All cases remain reachable and retain unwritten address/source-array controls. A same-process Eva/From/WP replay checks the target, actual helpers and wrapper together: **58/58 supplemental goals per protocol**, with all **362 selected WP-view properties Valid**, plus the two MLD union controls validated separately in the original Eva run. The independent production proofs and supplemental scalar replays use Typed and do not access union fields. The MLD analysis view omits only the two already-Valid union initialization assertions; executable C, production contracts, RTE checks and caller requirements are unchanged. Original controls remain in the versioned harness and evidence. Typed experiments that translated those union assertions are diagnostic only; a Bytes attempt exceeded its wall limit and is also not accepted evidence.

Earlier sequential harness replays stalled on quantified initialization requirements; expanding initialization loops alone did not resolve them. Checked inactive-prefix assertions closed the IGMP sequence, but the MLD sequence exceeded its 120-second limit. The alternative-case harness preserves the intended per-call inputs and controls without claiming that the earlier sequential caller obligations have been discharged. No precondition was strengthened to avoid those diagnostics. The first contract-order parser error and the empty tracing-annotation parser error are also retained.

Zero multicast-source capacity passes 53/53 goals per target/helper chain (106 total). Its pending-retransmission condition reduces to the group counter alone. Temporary analysis views preserve executable C and the target/helper contracts, omitting only unrelated annotations and an unused generated interface unit. Native preprocessing matches the saved pre-annotation sources for normal, zero-capacity and explicit-trace profiles. Accepted runs retain unchanged input hashes. The 29 policy tests and nine feature tests pass. Other machine/table/feature profiles and unsupported generic WP guards remain outside this checkpoint. Earlier proofs are historical, source-bound evidence.

Replay from the CycloneTCP root:

```sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/group-flush-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_group_flush_context.py --run FRESH --out FRESH_CONTEXT
```

Exact helper, dependency and alternate-profile commands are indexed above.
