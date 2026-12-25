# MQTT and LLDP field updates

Follow-up to [SMALL_HELPERS.md](SMALL_HELPERS.md). [Evidence index](field-updates-results.json), [annotation and registry patch](field-updates-annotations.patch).

Both actual bodies are registered as `proved` under the recorded feature-enabled x86_64 profiles.

| Function | Independent goals | Context properties | Caller requirements | From clauses |
| --- | ---: | ---: | ---: | ---: |
| `mqttClientChangeState` | 4/4 | 6 Valid | 3 Valid | 1 Valid |
| `lldpDeleteNeighborEntry` | 12/12 | 12 Valid | 2 Valid | 3 Valid |

MQTT writes exactly the requested state and initializes that field. Every state representation in the selected unsigned 32-bit enum ABI is retained, including unnamed values. LLDP sets exactly the neighbor TTL, information length and port index to zero and initializes those fields. Neither function reads the previous contents. Both require writable objects; null is unsupported by these implementations. Unrelated fields may remain unwritten.

The contexts check exact updates, zero and UINT_MAX states, arbitrary previous LLDP fields, and preservation of index/timestamp and unwritten fields. Eva alone leaves three relational assertions Unknown: MQTT arbitrary-state equality and LLDP index/timestamp equality. Supplementary WP on the saved contexts proves all three; the resulting property reports have all eleven control assertions Valid. These supplementary goals are separate from the sixteen independent function goals. Context success does not enumerate every permitted heap.

No callees or external effect assumptions are involved. All four From clauses are Valid. Native preprocessing is identical to saved pre-annotation sources and inputs stayed frozen during each run. No executable C changed. Generic unsupported WP alignment/function-pointer checks and unselected configurations remain outside this checkpoint. The first attempted registered batch preceded registry insertion after a control-check assertion stopped the registration step; its `unreviewed_target` diagnostics are preserved. `out-field-updates-registered-r2` is the accepted registered run.

Replay the registered functions with `verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/field-updates-selection.json --out FRESH --jobs 2 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp`. Exact supplementary assertion commands and hashes are indexed in the evidence JSON.
