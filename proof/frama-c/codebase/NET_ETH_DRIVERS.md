# Ethernet driver-pointer setters

[Evidence index](net-eth-drivers-results.json), [annotation patch](net-eth-drivers-annotations.patch), [caller replay](verify_net_eth_drivers_context.py), [dependency replay](verify_net_eth_drivers_dependencies.py), [disabled-profile replay](verify_net_eth_drivers_disabled.py).

`netSetPhyDriver`, `netSetSwitchDriver` and `netSetSmiDriver` each pass **29/29 independent WP goals**, totaling **87/87**, and are registered as proved. The ordinary combined runs contain **63 Valid body properties** and **45 Valid caller requirements**. All **nine From clauses** validate. The actual `netLock`, `netUnlock`, `osAcquireMutex` and `osReleaseMutex` bodies pass **12/12 closure goals**; empty no-RTOS mutex bodies are dependency checks, not new meaningful functions.

The enabled bodies reject a NULL interface or driver before dereferencing either pointer. A one-past interface with NULL driver therefore remains a valid error case. Success requires writable interface storage and an initialized valid network-context pointer. Only the selected driver field is written and initialized. The driver object is never read, so no pointee validity, initialization or separation requirement is introduced. Caller controls include live unwritten drivers and one-past driver pointers. The PHY setter's prose comment says NULL is allowed, but its executable enabled body rejects NULL; this contract describes that existing behavior without changing C.

All **36 enabled caller controls** validate. Eva proves 33 directly; complete same-process WP closes three remaining preservation checks, passing **33/33 supplemental goals** and all **219 selected properties**. Arbitrary link-speed metadata, the network-context pointer, an unwritten interface-name byte and unwritten mutex are preserved.

The all-disabled Ethernet/virtual/VLAN/VMAN/port-tagging profile passes **6/6 independent goals**, six caller controls and three From clauses. All three disabled bodies return ERROR_NOT_IMPLEMENTED without accessing either argument. These constant-return fallback proofs are not additional meaningful function successes. As in the preceding feature-setter checkpoint, the disabled replay uses exact selected bodies and an annotation-only header view omitting an unrelated inactive parent-chain block that Frama-C cannot parse when empty. Native body and caller tokens match the originals, and the original whole translation unit passes native syntax. Mixed feature configurations and arbitrary RTOS backends are not certified.

Definition and declaration contracts match. All enabled caller contexts pass native type checks; native production preprocessing matches the saved baseline. Accepted input hashes remain unchanged. The 29 policy tests and nine feature tests pass. No executable C changed. Unrelated netStart callback-type warnings and generic unsupported WP guards remain outside this call chain. The separate Bytes [copy](COPY_MODEL_REVIEW.md) and [128-bit codec](BYTES_CODEC_REVIEW.md) limitations remain open; these proofs use Typed pointer stores.

Replay from the CycloneTCP root:

```sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/net-eth-drivers-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_net_eth_drivers_helpers.py --run FRESH --out FRESH_LOCKS
python3 proof/frama-c/codebase/verify_net_eth_drivers_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_net_eth_drivers_dependencies.py --run FRESH --out FRESH_DEPENDENCIES
python3 proof/frama-c/codebase/verify_net_eth_drivers_disabled.py --run FRESH --out FRESH_DISABLED
python3 proof/frama-c/codebase/verify_net_eth_drivers_native_contexts.py --run FRESH --out FRESH_NATIVE
```
