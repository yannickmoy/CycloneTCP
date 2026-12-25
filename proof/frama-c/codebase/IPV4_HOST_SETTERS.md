# IPv4 host-address setters

[Evidence](ipv4-host-setters-results.json), [annotation patch](ipv4-host-setters-annotations.patch).

**ipv4SetHostAddr and ipv4SetHostAddrEx are independently proved in the reviewed no-RTOS, mDNS-responder-disabled profiles**, with address-list capacities1 and4. The wrapper passes26/26 WP goals and the indexed setter93/93, including15 runtime/initialization checks. The pure-forwarding wrapper has an explicit no-direct-RTE exception, backed by the actual indexed setter and lock-helper closure.

| Capacity | Wrapper combined WP | Indexed combined WP | Selected Valid properties | Target From clauses |
|---|---:|---:|---:|---:|
|1|82/82|67/67|141 +118|6 +7|
|4|82/82|68/68|141 +118|6 +7|

All19 explicit caller assertions validate per capacity. Independent actual netLock,netUnlock,osAcquireMutex andosReleaseMutex bodies pass12/12 goals per target/profile, including2 runtime checks. The two empty no-RTOS mutex bodies have reviewed no-direct-RTE exceptions; this proves no synchronization property for other RTOS backends.

The contracts retain the complete uint32 address and uint_t index domains. NULL input has priority over all other errors; invalid indices precede multicast rejection. Multicast and invalid-index errors require no readable interface fields and accept read-only interface objects. A successful update writes only the selected address, conflict flag and state, initializes those fields, accepts the broadcast address as the implementation does, and marks zero as invalid. Previously stored address/state/conflict values need not be initialized. No separation requirement is introduced.

The no-RTOS netLock/netUnlock requirements were widened from valid(context) to valid_read(context), in both definition and declaration. The actual backend does not access mutex contents, so read-only NetContext objects are legitimate; fresh uninitialized mutex storage also remains admitted. Both helpers were explicitly re-proved, and their review flags were restored only after validation. Historical results remain bound to their own source snapshots.

Production ipv4.h is included while NetInterface is incomplete. Field-bearing contracts there caused the retained first preflight failure. Exact duplicates now reside in a maintained proof declaration header loaded after core/net.h completes the types; the actual C definition contracts and duplicate declarations are checked for equality. Ordinary header prototypes and executable C tokens are unchanged. The proof header supplies reviewed declarations for actual bodies, not assumed replacement implementations.

The mDNS-responder-enabled configuration was separately parsed and native-preprocessed. Both setter contracts correctly select their unresolved fallback and retain the actual probing call. That configuration, and other RTOS backends, remain unproved. No troublesome feature is silently disabled. The capacity4 profile records its parent source manifest and explicit configuration/command derivation, followed by fresh Eva, WP, dependency, helper and native runs.

ASan/UBSan pass **2,883,756 actual calls** across both capacities:1048641 at capacity1 and1835115 at capacity4. Cases cover65536-derived32bit address patterns, every selected valid slot and invalid boundary indices, NULL priority, multicast boundaries, broadcast acceptance, fresh output fields, read-only interfaces on errors, read-only contexts on success, and complete interface/core memory frames. The oracle classifies multicast using the first network-order address byte. Four negative proof entries validate genuine updates/error priority and reject an incorrect state with valid call preconditions. Strict native caller typing, token/preprocessing checks, frozen-input checks,31 policy tests and14 feature tests pass.

The final source replay is out-ipv4-host-setters-second. After validation, only reviewed flags changed: the two setters are newly registered and netLock/netUnlock are revalidated for their widened domain. Exact before/after registries are retained; no redundant source replay is claimed for that metadata change.

Replay from CycloneTCP into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/ipv4-host-setters-selection.json --out FRESH --jobs 2 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_ipv4_host_setters_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_ipv4_host_setters_dependencies.py --run FRESH --out FRESH_DEPENDENCIES
python3 proof/frama-c/codebase/verify_ipv4_host_setters_helpers.py --run FRESH --out FRESH_HELPERS
python3 proof/frama-c/codebase/verify_ipv4_host_setters_native.py --run FRESH --out FRESH_NATIVE
python3 proof/frama-c/codebase/verify_ipv4_host_setters_native_contexts.py --run FRESH --out FRESH_NATIVE_CONTEXTS
python3 proof/frama-c/codebase/verify_ipv4_host_setters_profile.py --run FRESH --out FRESH_PROFILE
~~~
