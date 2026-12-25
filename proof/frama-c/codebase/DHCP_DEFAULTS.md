# DHCP defaults and client state

[Evidence](dhcp-defaults-results.json), [annotation patch](dhcp-defaults-annotations.patch), [caller replay](verify_dhcp_defaults_context.py), [dependency replay](verify_dhcp_defaults_dependencies.py), [actual lock helpers](verify_dhcp_defaults_helpers.py).

Three functions are registered as independently proved, with **118/118 WP goals**:

| Function | Independent goals | Body properties | Caller requirements | Supplemental goals |
|---|---:|---:|---:|---:|
| `dhcpClientGetDefaultSettings` | 40 | 33 | 2 | 4 |
| `dhcpServerGetDefaultSettings` | 60 | 44 | 2 | 15 |
| `dhcpClientGetState` | 18 | 17 | 16 | 12 |

Both settings initializers require writable settings storage; old fields may be unwritten. Every assigned field is specified exactly and initialized individually, without asserting padding initialization. Client defaults clear its interface, index, rapid-commit/manual-DNS flags, timeout and five callbacks. Server defaults clear its interface, index, rapid-commit flag, address range, mask, gateway, DNS array and two callbacks; lease time is the configured default (86,400 seconds here). The recorded server profile has two DNS slots. Three loop invariants cover the index bounds, zeroed prefix and initialized prefix, with a precise frame and decreasing remaining-count variant.

The state getter returns the exact initialized incoming state, including unnamed uint32 values, and writes nothing. It requires readable context storage, an initialized valid network-context pointer and initialized state. Other fields and the no-RTOS mutex may be unwritten; no context/network separation is added. Its definition-side contract is guarded for the no-RTOS implementation. Both settings contracts also appear in their public headers; the getter remains definition-side because the network type is incomplete through header include cycles.

Caller replay passes **31/31 supplemental goals and all 227 selected properties**. All **45 controls** validate: Eva proves 38 directly and WP closes seven. Controls include initially unwritten settings, arbitrary previous scalar values, non-NULL compatible callback addresses, a one-past interface pointer, repeated initialization, adjacent markers, full-width state values, and preservation of unrelated unwritten fields. Callbacks are only overwritten, never invoked, so their bodies are not assumptions.

All **22 normalized From properties** validate. The first server replay retained a conservative old-DNS-array dependency in From's computed loop effects. The final DNS clause explicitly permits that self-dependency, without requiring old values initialized; the exact zero-output postcondition is unchanged. The other ten server field dependencies remain indirect on the settings address alone. The first replay also exposed missing frame/termination annotations on the harness's old-value initialization loop. Adding its bounds, frame (including the Frama-C entropy source) and variant closes those caller obligations and adjacent-marker assertions. Initial failed evidence is retained.

The actual `netLock`, `netUnlock`, `osAcquireMutex` and `osReleaseMutex` bodies pass **12/12 separate helper goals**. Only the two empty no-RTOS mutex bodies have no-direct-RTE exceptions; they are not counted as new functions. Native type checks pass for all three callers, and preprocessing equivalence confirms unchanged executable production C. Accepted inputs remain frozen; 29 policy tests and nine feature tests pass. No installed model changed.

These are source-bound results for the recorded enabled IPv4/DHCP client/server configurations and x86_64 layout. Alternate DNS capacities, other RTOS backends and surrounding DHCP operations require their own replay. The evidence does not certify DHCP start/stop or callback execution. Generic unsupported WP alignment/function-call guard classes remain visible; no selected call uses a function pointer, and no Dead/unreachable property is accepted as positive evidence. Duplicate pre-existing scalar-helper model declarations are retained diagnostics and do not supply a callee to either settings initializer.

Replay from the CycloneTCP root into fresh directories:

```sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/dhcp-defaults-selection.json --out FRESH --jobs 2 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_dhcp_defaults_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_dhcp_defaults_dependencies.py --run FRESH --out FRESH_DEPENDENCIES
python3 proof/frama-c/codebase/verify_dhcp_defaults_native_contexts.py --run FRESH --out FRESH_NATIVE
python3 proof/frama-c/codebase/verify_dhcp_defaults_helpers.py --run FRESH --out FRESH_HELPERS
```
