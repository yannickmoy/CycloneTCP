# IGMP and MLD compatibility-mode changes

Follow-up to [GROUP_FLUSH.md](GROUP_FLUSH.md). [Evidence index](compatibility-results.json), [annotation patch](compatibility-annotations.patch), [context replay](verify_compatibility_context.py).

`igmpHostChangeCompatibilityMode` and `mldNodeChangeCompatibilityMode` each pass **116/116 independent WP goals**, **72 Valid combined body properties**, **20 Valid context caller requirements**, and **ten Valid immediate helper requirements**. Both are registered as proved. The complete actual callee chain (group flushing, retransmission status, deletion and timer stopping) passes **63/63 independent goals per protocol**. Repeated helper checks are not counted as new functions. From validates nine target clauses and four helper clauses per protocol.

The contract accepts every representation of the requested mode, group state, filter mode and unsigned filter count. Context storage and all group states are initialized as required; active entries require initialized filter modes, and INCLUDE entries additionally require initialized filter counts. Prior mode, counters, list counts and timer flags may be unwritten. No source-count capacity bound or separation requirement is introduced.

The requested compatibility mode is stored, both context timers are stopped, and entries active on entry have their retransmission counter, pending-list counts and group timer flag cleared and initialized. Their final state is inactive for an empty INCLUDE filter and idle otherwise. Initially inactive states stay inactive. The frame covers the compatibility mode, timer flags and specified group metadata columns. The exact reset guarantees apply to entries active on entry; inactive-field preservation is checked in the listed contexts. Addresses, source-array elements, filter metadata and timer timestamps/intervals are outside the write frame.

The first independent attempts reached 90/93 goals per target. Explicit loop invariants preserving filter values and initialization closed the two flush-call requirements, leaving 96/97. The printed remaining goal showed that WP omitted mixed value/initialization invariants from the value-only state postcondition. Splitting those facts into separate invariants and postconditions preserved the logical contract and closed the complete 116-goal proofs. There are no added input restrictions, admitted facts or executable changes.

The existing `netStopTimer` contract is strengthened with termination, normal exit, a dependency clause and initialization of the running flag, and is also placed on its public declaration. Its validity requirement is unchanged. The actual body passes four independent goals in each callee-closure run.

Five alternative contexts cover arbitrary metadata, all inactive rows with unwritten fields, EXCLUDE with an unwritten filter count, nonempty INCLUDE, and simultaneous first/last empty INCLUDE removal. The same-process context replay passes **87/87 IGMP and 90/90 MLD supplemental goals**. All **426 selected scalar-view properties are Valid**, including every caller and helper requirement. Two further MLD union controls are Valid in the retained original Eva run. The original Eva runs have 15 Valid controls and one Unknown equality for the arbitrary requested mode; WP closes that equality. All 32 controls are therefore validated in their stated analyses.

The original Eva replay includes the complete `core/net_misc.c`. For WP, an analysis unit retains the exact timer contract and body, excluding unrelated ancillary constant initializers that triggered Hoare-model union warnings. Source-token and native-preprocessed function-token comparisons confirm the timer body is unchanged. This is actual-body composition, not a replacement timer model. The MLD scalar view also omits only its two already-Valid union initialization assertions; all executable harness code, production contracts, RTE checks and caller requirements remain. Replays containing the original Hoare/Typed union warnings are diagnostic only. The temporary timer unit's first include-order parser failure is retained, as are incomplete attempts and printed goals.

The current native/proof profile leaves the subsystem trace macro undefined. Explicit tracing selects an unreviewed contract; a debug-level-5 parse/native control checks that boundary. Zero multicast-source capacity is checked separately with the actual target/helper chain at **141/141 goals per protocol**. Source-dependent pending-list fields are absent in that profile; the timer and final-state guarantees remain.

Native preprocessing matches the saved pre-annotation sources, including the timer unit and zero-capacity profile. Accepted runs retain unchanged input hashes. The 29 policy tests and nine feature tests pass. No executable C changed. Other machine/table/feature/logging configurations and unsupported generic WP guards remain outside this checkpoint. Earlier results remain historical, source-bound evidence.

Replay from the CycloneTCP root:

```sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/compatibility-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_compatibility_context.py --run FRESH --out FRESH_CONTEXT
```

Exact helper, dependency and alternate-profile commands are indexed above.
