# DNS cache entry deletion

`dnsDeleteEntry` now has branch-sensitive source annotations and passes **36/36 modular goals**, including **11 runtime-safety checks**. Its original-contract baseline passed5/20. **General acceptance remains false:** the actual UDP callback-removal helper passes62/64, with callback-function-pointer and stored-interface-pointer checks still open. Production executable C and installed models are unchanged.

NULL entries remain no-ops. Non-null calls initialize state/refCount to NONE/zero. Inactive states do not require port or interface initialization; pending entries read the port, and only a nonzero port reads the interface and calls removal. A null interface is passed to the helper's error path and the cache entry is still cleared. Existing helper requirements are propagated only along the calling path. Only matching callback fields need be writable; read-only empty tables remain allowed. Frames cover the two reset fields and the matching callback set. The declaration documents the definition contract after NetContext is complete.

Eva validates **seven genuine caller assertions** and **eight From rows**:five DNS and three UDP. Caller/builtin preconditions are **119 Valid and two Unknown**. The selected report is **214 Valid,13 Unknown and one deliberate false assertion Invalid/unreachable**. Unknowns involve quantified initialization and helper table/frame properties. Constructed cases include unread passive fields, zero ports, null interfaces, empty and duplicate-match tables, an entry inside the network context, and read-only empty callback storage.

Combined closure remains incomplete. The initial caller, a version with explicit loop invariants, a caller-only WP selection, and a20-assignment initialization diagnostic each reached the120-second wall limit without a complete report. Scheduled goals are not counted as successes. The unfolded diagnostic pins the actual20-slot configuration and preserves caller choices, but was not adopted. The maintained caller keeps its loop annotations. An initial missing space in an ACSL range prevented macro expansion; the corrected caller parses in later replays. The main source36/36 proof is unchanged, while that run's failed original Eva phase remains recorded.

**524,772 ASan/UBSan calls** pass with the original DNS and UDP bodies:every16-bit port, empty/single/duplicate/all-miss callback tables, standalone and embedded entries, several enum representations, read-only empty contexts, partial short-circuit inputs and complete context/interface/entry frames. The callback invocation counter remains zero. Three native caller files pass strict typing; a false state postcondition is rejected,0/1. All31 policy and15 feature tests pass.

[Evidence](dns-delete-results.json) binds the source proof, actual helper, timeouts, corrected caller, hashes and native controls. [Patch](dns-delete-annotations.patch) includes source/header annotations, caller registration and replay tools. The registry remains unreviewed.

Replay from `CycloneTCP` into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/dns-delete-selection.json --out FRESH --jobs 2 --prover-jobs 2 --timeout 1 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_dns_delete_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_dns_delete_native.py --run proof/frama-c/codebase/out-net-mac-third --out FRESH_NATIVE
~~~
