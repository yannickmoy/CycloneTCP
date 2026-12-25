# BSD device binding

[Evidence](bsd-bind-device-results.json), [annotation patch](bsd-bind-device-annotations.patch).

**socketSetSoBindToDeviceOption passes all 164 scheduled independent WP goals**, including 38 runtime/initialization checks, under the existing external strncmp specification. It remains **unregistered**: four of eight From clauses and five caller goals are unresolved. Actual errno/lock/mutex helpers separately pass sixteen goals; their errno dependency and four lock/mutex frames validate. The two empty mutex no-RTE exceptions are explicit.

The contract covers negative-length unbinding, first prefix match, empty tables and missing names. It retains full signed lengths and uint32 interface counts without a numerical table cap, and requires readable initialized name prefixes or terminated initialized strings only on paths that use them. A zero-length nonempty-table search permits uninitialized name bytes but requires a non-NULL object pointer for optval. Negative lengths and empty tables do not require a name pointer. Socket/context storage need not be separate; the caller places the Socket inside its owning NetContext. Four loop invariants retain the index bound, context identity, scalar initialization and absence of an earlier match; a decreasing count-minus-index variant proves termination.

The implementation disagrees with its comment: **negative lengths clear the binding; zero length selects the first available interface**. Prefixes and duplicate names select the first match. Native checks confirm this behavior without changing production C.

A zero-length NULL name with a nonempty table reaches native strncmp and triggers UBSan's nonnull-argument check. The existing Frama-C valid_read_nstring model permits NULL at length zero, so that library contract alone is insufficient for this native boundary. The explicit non-NULL/object-pointer precondition excludes the reproduced case. A separate Eva control reaches that call, validates its other six requirements and reports this requirement invalid (CSV spelling: Invalid or unreachable). It does not count downstream dead checks as proofs. Public API reachability of this helper input is not assessed; no code fix was applied.

The final caller replay closes **67/72 goals**, with 184 Valid, nine Unknown and six Partially proven selected properties. Its five failed goals concern zero-length binding, first prefix match, full first match, an absent name and the arbitrary zero-length case. Nine of eighteen assertions pass in Eva alone. Initial caller-only initialization loops caused an incomplete 120-second supplemental run; replacing them with six explicit byte assignments preserves minimally initialized terminated names and eliminates those harness-only loop obligations. Splitting the empty-count path improves From from two Valid/six Unknown to four Valid/four Unknown. Independent target source and proof settings are unchanged; only affected caller/dependency/type checks were replayed.

Eva reports that it cannot evaluate the logic function strncmp and uses its specification. Its declared full-n read region also includes unused allocation suffixes for large lengths. The installed Eva builtin list contains no strncmp builtin. Found/missing behavior dependencies therefore retain unresolved path/self effects; no fake old-output or unrelated-field dependencies were added. The existing string header and axiomatic companion are pinned and unchanged. Actual libc comparison code is an external assumption, including generated termination/no-exit clauses; 164 green goals do not close this model dependency gap.

ASan/UBSan execute **5505034 valid-input calls**: all 256 name/query octet pairs, zero through three interfaces, seven signed lengths, three object/input positions, full Socket/input frames per call and context/interface frames per seed. Ten minimal/containing-context controls include an unterminated one-byte prefix, duplicate names, input aliasing an interface name, zero-length unused bytes and full context frames. A separate call reproduces the excluded NULL/zero failure. These finite controls do not exhaust table count or strings.

The first candidate required an ACSL-only array-to-pointer notation correction; its parse failure and stopped waiting companion launchers are retained. The final ordinary proof, valid-input native checks, strict caller compilation, input hashes, native token/preprocessing equality, 31 policy tests and thirteen feature tests pass. No installed model, new axiom or executable C changed. Registry reviewed flags remain false.

Replay from CycloneTCP into fresh directories (caller/dependency checks intentionally retain unresolved results):

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/bsd-bind-device-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_bsd_bind_device_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_bsd_bind_device_dependencies.py --run FRESH --out FRESH_DEPENDENCIES
python3 proof/frama-c/codebase/verify_bsd_bind_device_native.py --run FRESH --out FRESH_NATIVE
python3 proof/frama-c/codebase/verify_bsd_bind_device_native_contexts.py --run FRESH --out FRESH_NATIVE_CONTEXTS
python3 proof/frama-c/codebase/verify_bsd_bind_device_helpers.py --run FRESH --out FRESH_HELPERS
~~~
