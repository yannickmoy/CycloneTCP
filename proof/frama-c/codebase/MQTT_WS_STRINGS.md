# MQTT hostname and URI — enabled and disabled profiles

Both setters pass **89/89 independent goals**, including 20 runtime checks, with WebSocket support enabled and the installed Frama-C `strcpy` body inlined. Each full caller passes **27/27**. All loop hints are proved; no copy guarantee is assumed from a declaration. These are explicit library-model proofs, not proofs of the native libc binary.

Both functions remain **unreviewed**. Their ordinary enabled modular proofs each pass **40/42**; output length and initialization remain open across the unchanged `strcpy` specification. All four dependency clauses are Valid there. In the explicit library-body views, three dependencies are Valid and the output dependency is Unknown for each setter.

| Profile | Host independent / caller | URI independent / caller |
| --- | --- | --- |
| Enabled, original copy specification | 40/42 / wall timeout; no complete report | 40/42 / 8/26 |
| Enabled, explicit library copy body | 89/89 / 27/27 | 89/89 / 27/27 |
| Disabled, no-copy path | 26/26 / 6/6 | 26/26 / 6/6 |

The disabled bodies still check null arguments and string length, then return success without storing anything. Their contracts require no writable context, and all three dependency clauses pass. They have no direct runtime-check-generating operations; the `strlen` call requirements are checked. The automatic disabled baselines had 2/3 goals each and were rejected for missing function/RTE coverage. They are not accepted as proofs of enabled behavior.

The enabled contracts require an initialized valid source when both arguments are nonnull. Only acceptable lengths require writable output and separation of the actual copied ranges. The host bound is 32 and URI bound is 16. Disjoint regions within the same context are retained. The model callers validate 152 host / 88 URI preconditions and 104 host / 56 URI assertions, plus five local proof assertions each. Disabled callers validate 76 / 44 preconditions and 38 / 22 assertions. Existing `strlen` and string-logic models remain in use. Eva's unsupported `LoopEntry` facts are discharged by WP.

**181,234 enabled and 175,164 disabled native calls pass ASan/UBSan**, using the original setters. Cases cover all two-byte source patterns, every byte value, lengths through 4,096 plus 65,536, null arguments, read-only destinations on allowed paths and unwritten successful destinations. Enabled cases include 6,120 disjoint intracontext copies. Whole initialized context frames and unchanged sources are checked; disabled success is also exercised with read-only contexts.

Eight strict callers, six rejected false postconditions, two rejected negative loop variants, profile/body/token audits, 31 policy tests and 15 feature tests pass. All frozen hashes are stable. Production C/H, registry and installed models are unchanged. The feature macro is explicitly set in both native and Frama-C commands, with preprocessing equality checked within each profile. TLS remains enabled in both.

[Evidence and candidate patches](mqtt-ws-strings-results.json). The library-body annotations are call-specific, and all patches describe isolated views.

~~~sh
python3 proof/frama-c/codebase/verify_mqtt_ws_strings.py --run proof/frama-c/codebase/out-mqtt-ws-strings-baseline --field host --ws enabled --out FRESH_MODULAR
python3 proof/frama-c/codebase/verify_mqtt_ws_strings_model.py --run proof/frama-c/codebase/out-mqtt-ws-strings-baseline --field host --ws enabled --out FRESH_MODEL
python3 proof/frama-c/codebase/verify_mqtt_ws_strings.py --run proof/frama-c/codebase/out-mqtt-ws-strings-baseline --field uri --ws disabled --out FRESH_DISABLED
python3 proof/frama-c/codebase/verify_mqtt_ws_strings_native.py --run proof/frama-c/codebase/out-mqtt-ws-strings-baseline --ws enabled --out FRESH_NATIVE
~~~

Use `--field uri` for the other setter and `--ws disabled` for the alternate native profile.
