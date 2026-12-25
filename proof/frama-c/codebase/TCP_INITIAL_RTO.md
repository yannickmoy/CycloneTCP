# TCP initial retransmission timeout

[Evidence](tcp-initial-rto-results.json), [annotation patch](tcp-initial-rto-annotations.patch), [caller replay](verify_tcp_initial_rto_context.py), [dependency replay](verify_tcp_initial_rto_dependencies.py), [native controls](verify_tcp_initial_rto_native.py).

`tcpSetInitialRto` passes **45/45 independent WP goals** and is registered as proved. The ordinary combined run has **21 Valid body properties and 39 Valid caller requirements**. Full caller replay passes **13/13 supplemental goals and all 106 selected properties**. All **three From clauses** validate. The actual `netLock`, `netUnlock` and pinned no-RTOS mutex helpers pass **12/12 closure goals**; these are existing dependencies.

NULL interface or a zero timeout returns ERROR_INVALID_PARAMETER without accessing the interface. In particular, zero is accepted as an error case with an unwritten interface or a one-past pointer. Positive values require a valid interface with an initialized valid network-context pointer. The function initializes only `initialRto`, storing the exact result of taking the minimum with TCP_MAX_RTO and then the maximum with TCP_MIN_RTO. The old timeout need not be initialized. No interface/context separation requirement is introduced.

The proof uses the default bounds of 1000 and 60000 milliseconds and retains the entire positive unsigned 32-bit input domain. All **20 caller controls** validate, including endpoints, values immediately around both thresholds, UINT32_MAX, preservation after a zero request, unrelated interface metadata and unwritten mutex/link state. Eva validates 18 directly; WP closes two remaining equalities. Native caller types and native preprocessing equivalence pass. The contract is definition-side because the interface layout is incomplete at TCP-header declarations; the old unresolved header candidate is removed.

Native GCC/UBSan controls pass **224 calls** across bound pairs `(1000,60000)`, `(100,1000)`, `(1000,1000)` and `(4000,1000)`, using the actual setter and lock bodies. The last pair passes the header's individual configuration checks despite having inverted bounds; the actual function then stores 4000 for every positive request. The contract describes this operation order and does not promise both interval bounds when minimum exceeds maximum. These alternate pairs have finite native evidence only; the independent proof claim is for the default profile.

All accepted inputs stayed unchanged. The 29 policy tests and nine feature tests pass. No executable C or installed model changed. The scope is the recorded enabled TCP profile, x86_64 unsigned time type and actual no-RTOS backend; other RTOS effects are not certified.

Replay from the CycloneTCP root into fresh directories:

```sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/tcp-initial-rto-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_tcp_initial_rto_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_tcp_initial_rto_dependencies.py --run FRESH --out FRESH_DEPENDENCIES
python3 proof/frama-c/codebase/verify_tcp_initial_rto_helpers.py --run FRESH --out FRESH_HELPERS
python3 proof/frama-c/codebase/verify_tcp_initial_rto_native_context.py --run FRESH --out FRESH_NATIVE_CONTEXT
python3 proof/frama-c/codebase/verify_tcp_initial_rto_native.py --run FRESH --out FRESH_NATIVE
```
