# FTP/SMTP state setters with the no-RTOS clock

[Evidence](more-state-clock-results.json), [annotation patch](more-state-clock-annotations.patch).

**Actual-body proofs pass:** ftpClientChangeState and smtpClientChangeState each close **9/9 independent goals** after inlining the actual pinned clock body with its declaration contract removed. The clock itself separately closes **2/2** goals in each of the two build profiles. Ordinary modular proofs remain **12/13 each**: `typed_ftpClientChangeState_ensures_3` and `typed_smtpClientChangeState_ensures_3` are the timestamp-initialization postconditions. The existing clock declaration specifies initialization requirements, termination, frame and dependencies but no initialization postcondition for its returned value. Both ordinary registry entries remain unreviewed; the actual-body result is recorded separately.

Caller replays close **14/14** supplemental goals and **58/58** selected properties, with no Dead properties. All four target From locations validate, as does the clock's From location in both caller profiles. Eva proves ten of fourteen caller assertions directly; WP closes the remaining four. These caller results remain distinct from the universal actual-body proofs.

Each setter requires a writable context and an initialized systemTicks global. It stores the exact new state, initializes that field and the timestamp, and preserves other fields. All uint32 enum representations are retained; destination fields may initially be unwritten. The proof uses the default no-RTOS implementation with host OS clock branches disabled and the identity tick conversion. It makes no exact volatile-time, clock-accuracy or asynchronous-update claim. No separation precondition was added: the per-target alias_vars setting keeps systemTicks addressable, following the existing ARP/NDP clock integration.

The body replay removes only the existing clock declaration's ACSL contract, checks token equality, inlines osGetSystemTime without inline-stmt-contracts, and inspects the parsed caller for residual calls or statement contracts. Native preprocessing of the original declaration and stripped view is identical in each build profile. Generated configuration, command and contract-interface files are included in the before/after hashes. No new clock model or executable C change was introduced.

Native ASan/UBSan checks execute **1572864 actual calls** (786432 per setter), linking Common/os_port_none.c. Three uint32 state partitions, zero/max/low/repeated-word ticks, and 256 context byte patterns pass exact state/timestamp and complete context/global-tick frame checks in the single-threaded native run. Two strict native caller checks, token/native-preprocessing equality, stable hashes, 31 policy tests and twelve feature tests pass. Production C and installed models remain unchanged. No selected cast, union or implicit memory-model hypothesis warning appears.

Replay from CycloneTCP into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/more-state-clock-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_more_state_clock_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_more_state_clock_dependencies.py --run FRESH --out FRESH_FROM
python3 proof/frama-c/codebase/verify_more_state_clock_native.py --run FRESH --out FRESH_NATIVE
python3 proof/frama-c/codebase/verify_more_state_clock_native_contexts.py --run FRESH --out FRESH_TYPES
python3 proof/frama-c/codebase/verify_more_state_clock_helpers.py --run FRESH --out FRESH_CLOCK
python3 proof/frama-c/codebase/verify_more_state_clock_body.py --run FRESH --out FRESH_BODY
~~~
