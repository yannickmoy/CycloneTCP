# MAC address setter

`netSetMacAddr` remains unproved. The ordinary modular proof passes **37/47** goals; a view using the actual `macAddrToEui64` body passes **118/124**, including **all 47 runtime-safety goals**. Twelve actual no-RTOS lock/mutex helper goals pass. Whole-MAC initialization and five conditional EUI byte-value postconditions remain open, with Typed packed-union warnings retained.

The contract applies to Ethernet-enabled, no-RTOS builds. Requirements are guarded by both arguments being non-NULL. It preserves unused/unwritten and one-past arguments on errors, read-only contexts, exact MAC self-copy, and source/EUI overlap. Partial overlap of the structure-assignment source and MAC destination remains excluded. The MAC copy records the original six bytes; conversion follows subsequent source reads, which may observe earlier EUI writes. Standard snapshot-style conversion values are promised only when source and EUI output are disjoint. Both declaration and definition match; executable C is unchanged.

The existing conversion-helper contract requires source/output separation and remains unchanged. It rejects the overlap caller before that path is analyzed. The separate actual-body view removes only that helper contract, retains its implementation and assertions, and checks runtime safety after inlining. Native preprocessing and executable tokens match production. The original equivalent grouped postcondition passed 118/120; splitting it into five clauses and adding diagnostic checked byte-view assertions did not close the obligations. Those failed experiments remain available.

Five separate callers pass **221/223** WP goals. Ordinary and self-copy callers close; read-only-context MAC-copy correspondence and the overlapping EUI value assertion remain open. All **13 From instances** are Valid. Caller assertions: **21 Valid, one Unknown, five deliberately false Invalid/unreachable**. Caller/builtin preconditions: **68 Valid and four Dead residual-loop rows**. Combined selected properties: 582 Valid, 68 Dead, two Unknown, two Partially proven and five false controls. The heap caller's allocation-failure return also leaves two partial entry exit/termination properties. A separately named false result postcondition is rejected, 0/1. An earlier selector generated zero goals and was rejected by the checker; it is not negative-proof evidence.

**530,949 ASan/UBSan calls** pass with full interface, context and source frames: ordinary, constant, embedded and exact self-copy sources; read-only contexts; NULL and unused one-past arguments. **6,656** calls cover thirteen overlapping source offsets in allocated storage initialized through the source `MacAddr` type. **3,584** cases differ from a snapshot conversion, while agreeing with the sequential-byte oracle; this is observed alias behavior, not a claimed C defect. Five exact caller files pass strict native type checks; final caller files are byte-identical to those checked.

The narrow executable-token checker now recognizes the no-RTOS plus Ethernet annotation guard. Its regression test confirms that executable statements, declarations, alternate code branches and unknown guards are retained. All **18 verifier, 31 policy and 15 feature tests** pass. Native preprocessing equals the before snapshots with actual Ethernet-enabled/disabled macros checked. Disabled formal analysis remains blocked by unrelated NIC annotation/configuration parsing: a command-line define was initially overridden; corrected headers expose the real parse failures. No disabled formal result is accepted.

[Structured evidence](net-mac-results.json) binds commands, source/configuration hashes, reports, controls and failed attempts. [Patch](net-mac-annotations.patch) includes annotations, replay tools and the narrowly tested checker change.

Replay from `CycloneTCP`, using `PROFILE=proof/frama-c/codebase/out-net-eui64-second` only for pinned compiler/configuration/prover settings and fresh output directories:

~~~sh
python3 proof/frama-c/codebase/verify_net_mac_body.py --run PROFILE --out FRESH_BODY
python3 proof/frama-c/codebase/verify_net_mac_context.py --run PROFILE --proof-run FRESH_BODY --out FRESH_CALLERS
python3 proof/frama-c/codebase/verify_net_mac_native.py --run PROFILE --out FRESH_NATIVE
~~~

The first two commands return nonzero for the documented open obligations. Ordinary source-runner selection is `net-mac-selection.json`; the target remains `reviewed: false`.
