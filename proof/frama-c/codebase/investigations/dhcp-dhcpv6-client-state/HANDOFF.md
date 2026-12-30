# Repaired-snapshot DHCPv6 state-change investigation

Self-reviewed local submission; reviewed, accepted and certified remain false. Broad target and finite caller contexts remain distinct.

## Exported schedules

| Selection | Valid / exported | Scope |
| --- | --- | --- |
| proof-01/independent | 51/59 | selected contracts/models/context only |
| proof-01/helpers | 14/14 | selected contracts/models/context only |
| proof-01/fixture-callback | 4/4 | selected contracts/models/context only |
| proof-01/actual-clock-body | 54/61 | actual inline volatile-clock body; callback gaps remain |
| proof-01/modular-callers | 99/125 | selected contracts/models/context only |
| proof-01/combined-proofStateQuietRange | 24/25 | selected contracts/models/context only |
| proof-01/combined-proofStateSparse | 17/18 | selected contracts/models/context only |
| proof-01/combined-proofStateUnusedNull | 17/18 | selected contracts/models/context only |
| proof-01/combined-proofStateCallback | 24/26 | selected contracts/models/context only |
| proof-01/ordinary-bound | 15/49 | actual Bound caller obligations |
| proof-01/false-target | 1/2 | selected contracts/models/context only |
| proof-01/missing-requirements | 24/60 | selected contracts/models/context only |
| guarded-proof-01/independent | 52/60 | selected contracts/models/context only |
| guarded-proof-01/actual-clock-body | 54/61 | actual inline volatile-clock body; callback gaps remain |
| guarded-proof-01/modular-callers | 105/125 | selected contracts/models/context only |
| guarded-proof-01/combined-proofStateQuietRange | 26/26 | selected contracts/models/context only |
| guarded-proof-01/combined-proofStateSparse | 19/19 | selected contracts/models/context only |
| guarded-proof-01/combined-proofStateUnusedNull | 19/19 | selected contracts/models/context only |
| guarded-proof-01/combined-proofStateCallback | 25/27 | selected contracts/models/context only |
| guarded-proof-01/ordinary-bound | 15/49 | actual Bound caller obligations |
| guarded-proof-01/false-target | 1/2 | selected contracts/models/context only |
| guarded-proof-01/missing-requirements | 24/60 | selected contracts/models/context only |
| guarded-proof-01/false-exits | 3/4 | named false-exit negative control; inspect exact exported property, not aggregate |

## Native observations

- native-01/original: calls=791556 checks=4780057 callbacks=4096.
- native-01/view: calls=791556 checks=4780057 callbacks=4096.
- exit-native-01/original: exits=4 checks=50.
- exit-native-01/view: exits=4 checks=50.

## Scope and limitations

The current repaired snapshot and fresh baseline define this investigation; no pre-repair saved state or earlier DHCP/IPv6 certificate is reused. The selected no-RTOS profile enables IPv6 and DHCPv6 client code and leaves DHCPV6_TRACE_LEVEL undefined, below INFO=4. INFO logging branches are excluded by this measured profile. Full-Wall target syntax retains the two original unused-parameter failures; actual fixture and format/type unit checks pass separately. The ordinary source caller is actual dhcpv6ClientStateBound in both phases, under its original weak contract. Its source includes saturated T1 conversion, real volatile clock and wrapped lease deadline; its open obligations are not assumed away. No ordinary caller native execution is claimed.

The candidate requires only the four written fields writable, initialized readable callback, and initialized systemTicks. A nonnull callback additionally requires readable initialized interface/netContext values, a valid-read NetContext under the existing lock specification, and valid_function. Callback-null inputs do not require old state/timestamp/timeout/count initialized, unused interface/netContext values initialized, a whole writable context, or pointed interface validity. The lock helper’s whole pointed NetContext requirement is conservative in the empty no-RTOS implementation. Sparse and partly readonly native objects are finite host observations, not proof of all alias/storage shapes. The broad callback domain admits lifetime and mutation holes; an entry valid_function condition does not specify what a callback may free or modify.

Actual ordering is clock sample, timestamp/timeout/count/state writes, callback test, netUnlock using context->netContext, callback invocation with reread context fields, then netLock using a newly reread context->netContext. C does not order the separate designator and argument evaluations relative to each other. A callback can replace interface/netContext, clear itself, mutate output fields, reenter the target or leave through exit. No callback frame, lifetime, successful backend or initialization bridge is assumed. The real no-RTOS mutex helpers are empty, but netLock/netUnlock still form the mutex member address. A source-only Deinit body clears the context; that review is not an executed Deinit-as-callback theorem.

The sole refinement changes global exits true to exits at(context->stateChangeEvent,Pre) != NULL, preserving all requirements, behavior assumptions, normal postconditions and frames. No statement assertion or helper annotation is added. Pre is necessary because an entry nonnull callback may clear its field and then exit. This is a stronger output guarantee with unchanged input domain, not a NULL-only theorem. All four formal fixtures and actual Bound are rerun from fresh Eva states. Existing helper/fixture-event proofs are retained from the exact initial bytes and profile, with their own model assumptions; they do not supply a general callback certificate.

The privately appended clock declaration is the unchanged project snmp_boot_clock.h, newly included relative to the generated baseline. The alternate body selection removes only that private declaration annotation and inlines actual osGetSystemTime. Parsed source confirms the real volatile systemTicks read and no residual statement contract. The initial result-initialization gap and callback memory/pointer gaps are reported separately. No equality to a later volatile sample is assumed. Unsupported alignment/valid_function RTE checks, missing calls specification, assumed recursive self-call and unknown-callee/nonterminating warnings are material to every affected schedule. Typed results do not prove omitted guards or arbitrary indirect-call behavior.

The initial native matrix uses actual target, clock and lock bodies in both original and annotation views: 791556 target entries, 4780057 checks and4096 callbacks per view. Callback modes cover observation, field mutation, pointer replacement and a nested NULL-callback call after changing the clock; parent and nested clock samples stay distinct. Context/canary and both NetContext byte frames are checked. Three candidate-only excluded storage controls diagnose null, short timestamp storage and readonly context. Two admitted broad-domain controls diagnose a callback freeing the464-byte context before an8-byte postcallback read at offset0, and a callback nulling netContext before the actual core/net.c mutex member expression. First fault source line/hash and allocation geometry are explicit. Neither admitted control establishes ordinary external reachability or justifies a blanket callback-preservation implementation repair.

The separate guarded native fixture checks four real libc exit(37) callbacks in each view through MAP_SHARED handshake and waitpid status. All four old output fields differ from the expected new values before entry. The callback verifies the writes, clears itself, records the shared handshake and exits; the parent checks full shared-object bytes and its unchanged clock. This is abnormal-exit prefix evidence, not a normal target return or universal fork/runtime theorem. The unexpected-return _Exit(99) is failure-only. Installed exit has an explicit exits status specification; its unchanged header is captured. No statement about the separate _Exit model omission is used to validate exit(37).

Finite From rows, entry call preconditions, body/callee checks, Dead successors and combined Eva/WP results remain separately exported. The three NULL-callback fixtures preserve sparse/uninitialized old storage and initialized unused NULL pointers; they do not use the historical IPv4 integer-address fixture. The real fixture callback is independently specified and proved only for that fixture body; its contract does not transfer to native mutation modes or arbitrary callbacks. Missing-requirement and false controls retain exact identities; if a const-local write requirement is Valid, that control is ineffective and the native readonly failure does not repair it.

Every separate setup/proof/native phase has intact before/after source/config/tool/input hashes, all751 installed share files and32376 declared SDK/toolchain files. The automatic baseline has no native SDK fingerprint; no retroactive SDK claim is made. The wrapper’s legacy no_retroactive_primary_or_parse_capture field is retained, but all separate phases in this task are wrapped from their start. These roots are not a whole-host, dynamic-library or Python-module freeze; libc is pinned, whereas libm and the loader are not comprehensively captured. Historical evidence and all12 prior local seals remain immutable. Reviewed, accepted and certified are false.

The named false-exit control exports two deliberate_false_exit splits: one Valid and one timeout. The two additional positive guarded-exits splits are Valid and counted separately. The false control therefore does not close; no all-Valid false-exit theorem or new model defect is claimed. Unresolved indirect-call warnings still prevent promoting the positive guarded-exit result into an arbitrary-callback certificate.

The first final validator failed unchanged at its own outer-argv assertion: it incorrectly expected full-task --assets for every SDK phase. Actual primary setup/proof/native and guarded setup use the candidate directory; guarded proof and exit-native use the full task. Fresh validator_v2 binds those exact declared scopes. The failed reader/status/log and exact correction are retained; no source, proof, native or test was rerun for this reporting-only correction.

## Runtime controls

- native-01/negative-null-context: candidate-only excluded storage-domain control; first intended memory site matched=True; reported width=None.
- native-01/negative-short-timestamp: candidate-only excluded storage-domain control; first intended memory site matched=True; reported width=4.
- native-01/negative-readonly-context: candidate-only excluded storage-domain control; first intended memory site matched=True; reported width=None.
- native-01/negative-callback-free-context: admitted broad candidate callback lifetime/mutation hole; first intended memory site matched=True; reported width=8.
- native-01/negative-callback-null-net: admitted broad candidate callback lifetime/mutation hole; first intended memory site matched=True; reported width=None.

## Formal controls

- proof-01/false-target: false property did not close; partial Valid split goals are not a false theorem.
- guarded-proof-01/false-target: false property did not close; partial Valid split goals are not a false theorem.
- guarded-proof-01/false-exits: false property did not close; partial Valid split goals are not a false theorem.

## Replay

From CycloneTCP generate a fresh matching diagnostic profile using run_baseline.py --assets --out. primary/run_state.py accepts --run --assets --out and --phase setup/proof/native. guarded/run_state.py uses setup/guarded-proof/exit-native. Each phase runs under capture_native_sdk.py with fresh inner and outer outputs; the first four use their candidate directory as --assets, while guarded proof/exit-native use the full task; never reuse an old saved Eva state with changed sources. Limits are 120s wall/1s prover/par1. All finite Eva fixtures use program entry (-no-lib-entry). Both ordinary-bound schedules select actual Bound under its unchanged weak contract. No ordinary caller native execution is claimed.

The read-only final-tools/validate_replay_v2.py accepts explicit --baseline, repeated --phase, --assets and fresh --out. It checks captures, ordered argv, nonempty successful exports, bool verdicts, unique two-/four-field goal keys, all seven CSV fields and actual source-bound native first faults without rerunning analysis or tests; solver variance is allowed. Exact false-exit keys remain distinct from other exits properties. First31policy/15feature tests ran after substantive capture closure. All12 prior local seals and the956-file initial seal were rehashed.
