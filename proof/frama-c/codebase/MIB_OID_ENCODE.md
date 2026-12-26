# MIB OID integer encoders

**Later result:** [OID encoder closure](OID_ENCODE_CLOSURE.md) proves the actual helper95/95 and registers the three independent wrapper proofs. The following is the preserved earlier85/90checkpoint.

[Evidence](mib-oid-encode-results.json), [annotation patch](mib-oid-encode-annotations.patch).

The three wrappers mibEncodeIndex, mibEncodeUnsigned32 and mibEncodePort each pass **22/22 modular WP goals**. They remain **unproved overall**: the actual oidEncodeSubIdentifier helper passes **85/90 independent goals**, with five invariant obligations open. Its 21 runtime/initialization goals are included. Pure forwarding wrappers have an explicit no-direct-RTE exception; this does not exempt their helper from checking.

The constructed full-domain callers pass 8/8 supplemental WP goals each. Including actual helper runtime and functional checks before Eva, then unfolding loops six times while retaining residual loops, gives **10/11 goals per caller**. Index and Unsigned32 each have144 Valid,34 Dead and1 Unknown selected properties; Port has132 Valid,34 Dead and1 Unknown. The single Unknown is the helper's exact encoded-byte postcondition. All ten caller assertions validate. Unreachable residual-tail properties remain Dead, not successes. No stopping-propagation path was observed in these final contexts. Both independent and context acceptance remain false.

All **24 target/helper dependency clauses** validate across the three unfolded callers (12 target rows and12 repeated shared-helper rows). The ordinary loop analysis retained a spurious old-output SELF dependency even for a fixed two-byte encoding. Matched full-domain and fixed-length unfolding controls remove it without adding old output to the declared dependencies. Complete uint32 values and uint16 ports remain admitted; distinct encoded-length call sites preserve five or three length cases. Kernel unfolding is recorded explicitly in replay commands.

Contracts preserve NULL/one-past output and read-only cursors on insufficient capacity, large cursors, and wrapped sums that the implementation rejects. Successful writes require a nonwrapping cursor increment and separation between the cursor object and the actual written output range. Direct actual-helper controls demonstrate why: a write-admitting wrapped cursor produces an ASan stack-buffer-underflow; a cursor overlapping output in an otherwise valid256-byte allocation writes byte130 with declared capacity8 and changes the cursor to131. A second overlap changes both cursor and encoded value. These are isolated API counterexamples, not evidence that production callers reach them. An earlier smaller overlap sanitizer attempt did not diagnose the logical violation and is retained without claiming success. Suggested implementation work is an overflow-safe capacity check; overlapping cursor/output still needs a defined API policy. Executable C is unchanged.

ASan/UBSan pass **2,360,028 native calls** through the actual wrappers and helper:786711 each for Index and Unsigned32,786606 for Port. Cases cover all65536 ports/repeated-halfword32bit patterns, boundary values through UINT32_MAX, three offsets, insufficient/exact/extra capacities, full buffer and cursor frames, fresh output, NULL/one-past/read-only errors, and rejected wrapped sums. The byte oracle uses division by powers of128. Each negative proof control validates encoding128 and the unwritten suffix, then rejects a deliberately false first-byte assertion with valid call preconditions. Three strict native caller checks, source-token/preprocessing checks, frozen-input checks,31 policy tests and14 feature tests pass.

Matched diagnostics retain every failure: guarded helper destinations close the former error-frame goal; duplicate indirect value sources (already permitted by direct sources) improve From; fixed byte postconditions leave five open posts instead of one; division invariants and arithmetic assertions do not close independent helper proofs. One early division experiment accidentally selected the original relative source path and is explicitly labeled an original baseline; a corrected overlay was separately checked. Tactic scripts with empty unvalidated child branches and a Qed replay remain unsuccessful. No model or new axiom was adopted.

The latest independent source run is out-mib-oid-encode-second. Later edits change companion drivers only, leaving target/helper C/H, models and independent commands unchanged; recorded source hashes establish the composition. Helper commands normalize identically across all three profiles, so its independent replay is shared. All three registry entries remain unreviewed.

Replay from CycloneTCP into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/mib-oid-encode-selection.json --out FRESH --jobs 2 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_mib_oid_encode_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_mib_oid_encode_dependencies.py --run FRESH --out FRESH_DEPENDENCIES
python3 proof/frama-c/codebase/verify_mib_oid_encode_helpers.py --run FRESH --out FRESH_HELPERS
python3 proof/frama-c/codebase/verify_mib_oid_encode_native.py --run FRESH --out FRESH_NATIVE
python3 proof/frama-c/codebase/verify_mib_oid_encode_native_contexts.py --run FRESH --out FRESH_NATIVE_CONTEXTS
python3 proof/frama-c/codebase/verify_mib_oid_encode_context.py --run FRESH --out FRESH_ACTUAL_CONTEXT --actual-helper
~~~
