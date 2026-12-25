# LLDP MIB mutex wrappers

[Evidence](lldp-mib-locks-results.json), [annotation patch](lldp-mib-locks-annotations.patch), [profile correction](lldp-mib-locks-profile.patch).

**lldpMibLock and lldpMibUnlock are proved and registered for the pinned no-RTOS backend.** Each passes7/7 independent goals, including2 runtime/initialization checks. Actual lldpMgmtLock/lldpMgmtUnlock and osAcquireMutex/osReleaseMutex bodies pass12/12 closure goals. The empty mutex bodies have one nonempty frame goal each and explicitly reviewed zero-RTE exceptions; this proves no synchronization behavior or other RTOS implementation.

Each contract requires only that the global context pointer is initialized and points to a readable LLDP context. The context can be read-only and all its fields can be unwritten. The wrappers terminate without exits or memory changes. No separation requirement is introduced. Matching full declarations live in a late proof header after the MIB global declaration; obsolete generic ordinary-header candidates were removed. Other RTOS backends retain an unresolved fallback in the full contracts.

The proof runner now enables LLDP_SUPPORT whenever it enables LLDP_MIB_SUPPORT. Without that dependency, the actual management helper bodies were excluded. TX/RX retain their enabled defaults; no feature is disabled. A regression test covers the dependency. This changes future LLDP MIB proof profiles and does not recertify historical results.

Each actual-body caller passes6/6 supplemental goals and32 selected Valid properties, including11 assertions. Cases cover initially unwritten storage, full32bit interval/mutex values, initialized read-only storage and read-only unwritten storage. Context fields and the global pointer are preserved. Eva validates each assigns-nothing clause; there are no From locations, which is not presented as a nonempty dependency proof. Two negative controls preserve genuine pointer/unread assertions and reject false mutex-initialization claims, with all caller requirements Valid.

ASan/UBSan pass3,078 calls linked with the original management and no-RTOS helper bodies. Tests cover all256 uniform byte patterns, three context-array positions, both functions, repetition, unwritten storage and both read-only cases. Complete array and MIB-base byte frames are checked. The first native build failed because ASan retained the unrelated MIB callback descriptor table. The corrected native-only replay compiles the exact original base-object declaration in an isolated fixture, with its source hash pinned. Target/helper bodies and default ASan global instrumentation remain intact; no callback stub or alternate mutex implementation is used. Formal runs include the complete original module source.

Strict native caller types, source/preprocessing equality, frozen input checks,31 policy tests and15 feature tests pass. Selected proofs contain no cast, union or implicit-separation warning; generic unsupported alignment/function-pointer guards and unrelated endian contract merges remain visible. No executable C, library model or proof axiom changed. Registration changed only the two reviewed flags after validation.

Replay from CycloneTCP into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/lldp-mib-locks-selection.json --out FRESH --jobs 2 --prover-jobs 2 --timeout 1 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
~~~

Companions: verify_lldp_mib_locks_{context,dependencies,helpers,native,native_contexts}.py with --run FRESH --out FRESH_MODE.
