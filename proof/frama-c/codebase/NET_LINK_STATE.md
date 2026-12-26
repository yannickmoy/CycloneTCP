# Administrative link-state setter

The full `netSetLinkState` remains unproved: its original-contract baseline passes **2/13 goals**. A separate **no-RTOS, NULL-or-unchanged-state** theorem passes **24/24 independent goals**, including **nine runtime-safety checks**. Executable C and production contracts are unchanged.

For a non-null interface, the scope requires readable initialized `netContext` and `linkState` fields, a readable context, and equality between the existing and requested state. It admits read-only interfaces/contexts, otherwise uninitialized context storage, and the complete signed `bool_t` range. The result is the null-parameter error or NO_ERROR, with no writes and return dependency only on interface nullness. This scope does not cover an actual state transition.

The changed path invokes the actual `netProcessLinkChange`, which updates statistics, notifies protocol/cache handlers, invokes registered user callbacks and refreshes socket events. Baseline Eva reaches missing IPv4/IPv6/cache contracts and cannot preserve the context needed by the later unlock. It also loses the arbitrary integer equality in the unchanged caller, spuriously reaching uninitialized event fields. Those alarms are recorded as analysis/closure limitations, not C-defect findings.

The final view adds a checked `scope_no_dispatch` assertion at the start of the change branch. Independent WP proves its contradiction from the scope precondition. Eva still labels it Invalid/unreachable and kills that infeasible path. Combined WP passes **7/7**, with **four genuine assertions**, **19 caller/builtin preconditions**, and **one From clause** Valid. The raw selected table retains **46 Valid, two Invalid/unreachable, two Partially proven and one Dead**. One Invalid row is the deliberate false caller assertion; the other is the separately proved unreachable-branch assertion. The partial termination/exit rows are covered by the complete independent target proof. This composition is explicit in the evidence; raw statuses are not rewritten. Twelve actual no-RTOS lock/mutex goals are reused after exact source/profile matching.

**262,177 ASan/UBSan calls** pass:65,536 signed-state patterns and eight edges, null inputs, writable and read-only interface/context combinations, partially initialized contexts and full object frames. These tests run the original target and lock bodies. A linker trap replaces the forbidden dispatch branch; a changed-state negative control confirms that the trap aborts. This establishes finite unchanged-path behavior only, not the native behavior of event dispatch. Two strict native callers and a rejected false return postcondition,0/1, also pass their checks.

The final view redirects the dispatcher unit to the same annotated header. Earlier attempts accidentally merged the original header's termination clause and are retained as diagnostics. Net and dispatcher preprocessing match native originals. The31 policy and15 feature tests pass. [Evidence](net-link-state-results.json) includes the scoped composition and all input hashes; [patch](net-link-state-proof.patch) contains replay drivers. Maintained copies match the recorded `/tmp` drivers byte for byte.

Replay from `CycloneTCP` with the pinned profile and fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_net_link_state.py --run proof/frama-c/codebase/out-net-mac-third --scope baseline --out FRESH_BASELINE
python3 proof/frama-c/codebase/verify_net_link_state.py --run proof/frama-c/codebase/out-net-mac-third --scope unchanged --out FRESH_UNCHANGED
python3 proof/frama-c/codebase/verify_net_link_state_native.py --run proof/frama-c/codebase/out-net-mac-third --out FRESH_NATIVE
~~~
