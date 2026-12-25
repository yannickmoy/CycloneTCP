# NAT session selection

[Evidence](nat-session-select-results.json), [annotation patch](nat-session-select-annotations.patch).

**natCreateSession passes 67/67 actual-body goals**, after removing only the clock declaration contract and inlining the pinned implementation. The actual clock separately passes **2/2** goals. Ordinary modular verification remains **71/72**: `typed_natCreateSession_assert_rte_initialization_15`, a clock-result initialization check, remains unresolved. The ordinary registry entry remains unreviewed.

The caller passes **27/27** supplemental goals and **173/173** selected properties, with no selected Dead properties. The target's From location and the clock's From location validate. Eva proves 21 of thirty caller assertions; WP closes nine.

The contract establishes termination, memory safety and no memory writes. The result is NULL exactly for count zero; otherwise it points to a readable session in the input table with an initialized protocol. If a free session exists, the first free session is selected. Context/count and a positive-count table pointer must be readable/initialized. Session storage and protocols are required only through the first free entry, preserving early success with an unwritten suffix or a declared count larger than the backing table. The full uint32 count/protocol/timestamp domains are retained. The clock must be initialized only when no free session exists. Timestamps are needed only when there are at least two occupied sessions and no free entry. A sole occupied session requires no timestamp initialization. No input-separation requirement is added; read-only storage is permitted. The function selects an entry without initializing or clearing it.

The proof does not establish an exact oldest-session predicate against a volatile clock. That behavior is checked separately in single-threaded native runs: when all entries are occupied, the implementation chooses the maximum modulo-uint32 elapsed age, keeping the first entry on ties. The actual-body replay uses the pinned no-RTOS clock, host branches disabled, identity tick conversion and the established addressable systemTicks setting, with no new axioms.

The caller covers empty tables with an unwritten pointer, first/second free entries with counts through UINT32_MAX and unread suffix/timestamps, one occupied entry with an unwritten timestamp, and occupied tables of lengths 2,3,4 with full-width protocols/timestamps/ticks and repeat/frame checks. The first caller used interval length 2..4: all 21 supplemental WP goals passed, but one From clause remained Unknown because computed reads merged all four entries. Separate constant-length call sites retained all length choices and validated the clause without modifying the function contract. These finite caller heaps and dependency checks do not replace the independent actual-body proof.

Native ASan/UBSan checks execute **5898256 actual calls**: three uint32 tick/nonzero-protocol partitions, counts 0..4, six free/occupied patterns, equal timestamps and wraparound ages, 256 full context/table patterns, huge declared counts with first-free prefix storage, static const occupied/empty contexts and empty NULL/one-past table pointers. Exact first-free/oldest-age/first-tie results and complete context/session/clock frames pass using a uint64 modulo oracle. One strict native caller check, token/preprocessing equality, stable input hashes, 31 policy and twelve feature tests pass. No executable C or installed-model changes. Generated configuration/interfaces/commands and the contract-free clock view are included in replay hashes.

Replay from CycloneTCP into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/nat-session-select-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_nat_session_select_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_nat_session_select_dependencies.py --run FRESH --out FRESH_DEPENDENCIES
python3 proof/frama-c/codebase/verify_nat_session_select_body.py --run FRESH --out FRESH_BODY
python3 proof/frama-c/codebase/verify_nat_session_select_helpers.py --run FRESH --out FRESH_HELPERS
python3 proof/frama-c/codebase/verify_nat_session_select_native.py --run FRESH --out FRESH_NATIVE
python3 proof/frama-c/codebase/verify_nat_session_select_native_contexts.py --run FRESH --out FRESH_NATIVE_CONTEXTS
~~~
