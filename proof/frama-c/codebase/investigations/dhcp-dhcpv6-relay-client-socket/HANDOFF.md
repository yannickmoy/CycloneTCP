# DHCPv6 relay client socket: fresh repaired-snapshot investigation

Self-reviewed local handoff; reviewed, accepted and certified remain false. General and exhausted-table scopes remain distinct. The target and required helper/model/caller obligations are unresolved.

| Selection | Valid / exported | Classification |
| --- | --- | --- |
| proof-fixed-01/general-independent | 25/45 | initial general API diagnostic |
| proof-fixed-01/independent | incomplete (exit -9, timeout True) | independent contract-relative candidate; helper/model gaps retained |
| proof-fixed-01/allocation | incomplete (exit -9, timeout True) | independent contract-relative candidate; helper/model gaps retained |
| proof-fixed-01/open | 18/22 | independent contract-relative candidate; helper/model gaps retained |
| proof-fixed-01/udp-port | 61/62 | independent contract-relative candidate; helper/model gaps retained |
| proof-fixed-01/registry | 140/141 | independent contract-relative candidate; helper/model gaps retained |
| proof-fixed-01/reclaim | 103/104 | independent contract-relative candidate; helper/model gaps retained |
| proof-fixed-01/locks-clock-task | 16/16 | independent contract-relative candidate; helper/model gaps retained |
| proof-fixed-01/functional-wrappers | 78/79 | independent contract-relative candidate; helper/model gaps retained |
| proof-fixed-01/ip-compare | 87/91 | independent contract-relative candidate; helper/model gaps retained |
| proof-fixed-01/address-bind | 58/61 | independent contract-relative candidate; helper/model gaps retained |
| proof-fixed-01/multicast-create | 64/65 | independent contract-relative candidate; helper/model gaps retained |
| proof-fixed-01/modular-callers | 340/346 | modular caller dependent on unproved target contracts |
| proof-fixed-01/combined-proofExhaustedFirst | 334/339 | combined finite caller context with helper/model cuts |
| proof-fixed-01/combined-proofExhaustedLast | 334/339 | combined finite caller context with helper/model cuts |
| proof-fixed-01/combined-proofOrdinaryClientFailure | 260/266 | combined finite caller context with helper/model cuts |
| proof-fixed-01/false-target | 1/5 | negative control; no positive theorem |
| proof-fixed-01/false-reclaim | 1/2 | negative control; no positive theorem |
| proof-fixed-01/false-clock | 0/1 | negative control; no positive theorem |
| proof-fixed-01/false-task | 0/1 | negative control; no positive theorem |
| proof-fixed-01/missing-null | 4/13 | negative control; no positive theorem |
| proof-fixed-01/missing-index | 11/13 | negative control; no positive theorem |
| proof-fixed-01/missing-index-max | 11/13 | negative control; no positive theorem |
| proof-fixed-01/missing-unused | 12/13 | negative control; no positive theorem |
| proof-fixed-01/missing-entropy | 12/13 | negative control; no positive theorem |
| proof-fixed-01/missing-registry | 11/13 | negative control; no positive theorem |

## Native observations

- native-fixed-01/original: observed [direct calls, successes, errors, ordinary client failures, ordinary no-RTOS successes, checks] = [3264, 3072, 192, 3, 3, 68608918]; positive finite observation=True.
- native-fixed-01/view: observed [direct calls, successes, errors, ordinary client failures, ordinary no-RTOS successes, checks] = [3264, 3072, 192, 3, 3, 68608918]; positive finite observation=True.

Successful native allocation cases are outside the exhausted candidate; finite observations do not close general network/callback paths.

## Scope, failures and limitations

The original general `dhcpv6RelayOpenClientSocket(context,index)` body is a separate diagnostic. The candidate theorem requires an index within the declared eight-element client socket array, a readable initialized `netContext` field, writable selected output, explicit separation from that pointer field and the network object, valid network storage, initialized socket type fields with no UNUSED or STREAM entries, guarded UDP local-port/registry-port initialization, initialized registry callbacks, 36 functional RNG state bytes/entropy, and initialized reached volatile clock storage. It predicts `ERROR_OPEN_FAILED`, a NULL initialized selected output and a finite RNG/output frame. These are candidate obligations, not an accepted certificate. Whole-object network validity and separation are conservative restrictions. Successful allocation, reclaimable STREAM entries, aliases excluded by separation and any other legitimate inputs outside this scoped domain are not covered by the target theorem.

The target does not read `numClientInterfaces`. The declared-array index bound is separate from that count. On the exhausted path it does not read `clientInterfaces[index]`, the previous selected output, other output elements, server socket or count. The sparse first/last caller fixtures leave those unused fields uninitialized and check their preservation. Ordinary caller and complete API coverage must not be inferred from these local fixtures.

Actual `socketOpenEx` and `socketAllocate` bodies have conditional exhausted/other contracts in the private proof view. The other behavior has no finite frame or successful-return guarantee, while global preconditions and conditional termination still restrict the helper candidate domain. Those are fresh unproved candidates, not transferred providers. The preparation-only exits correction changes post-memory `!full` to explicit `!\old(full)` for both helpers; it prevents a free-slot entry from acquiring an unintended exit restriction after allocation changes the table. Target requirements, bodies and all other clauses remain unchanged. The original setup and exact nine-file/sixteen-occurrence correction remain archived.

The actual ordinary `dhcpv6RelayStart` path opens/configures a server first. Its full-table-at-entry failure never calls this target. The fresh client-failure fixture therefore starts with exactly one free slot, observes server configuration before client allocation fails, and checks real cleanup. Ordinary success fixtures use the actual no-RTOS `osCreateTask`, whose dummy return value is 1 and whose body does not invoke the task callback. This is neither task execution nor scheduler/network closure. The selected no-RTOS lock, clock, IP/UDP/socket and state bodies remain source-exact; helper requirements, model warnings and finite From evidence remain separate from any target result.

Actual clock samples remain volatile. There is no clock-equality premise or statement-contract replacement inside the clock body. Existing functional RNG wrapper contracts remain explicit; the primitive body is not selected in formal analysis and its existing contract is not independently certified here. Native linkage uses the unchanged implementation only, with no primitive or security claim.

The finite native proposal covers every first free socket index, all eight target indices, four initialized seeds, three stored interface values and two event values, plus full-table errors. Interface values include NULL, a real object and one-past that object; the captured zero-network-interface path stores these values without dereferencing their storage. Exact complete frames protect the context except the selected output and the network except RNG bytes and allocated socket blocks; selected socket fields distinguish descriptor/event preservation, client TTL zero, ports, addresses, multicast entry and timeout. These are finite observations only, and successful direct cases are outside the exhausted candidate. Native control counts and source attribution are taken from the completed logs, never from this proposal alone.

Named abort-only native boundaries cover excluded TCP reclamation, hardware multicast filters, receive-buffer freeing and the task callback. They provide no normal-return or success behavior. Seven invalid storage/index/writability controls and two excluded-backend controls are separate from valid-input production defects. Source/frame, read-versus-write width, allocation geometry and actual first reported fault are retained individually; an unmatched or missing diagnostic is nonpositive. No external reachability claim follows from these controls.

Typed union, padding, initialization, specification merge, function-pointer conversion and library/memset/memcmp model limitations remain explicit in each raw schedule. Exact new C/private helper prototypes defer the corresponding public incomplete-type contract only in private views; matched target/no-RTOS C/H boundaries are checked separately. Neither all-Valid finite contexts nor caller contracts close the independent general helpers. Dead properties in uncalled fixtures are not caller coverage. Full seven-column CSV rows, including literal multiline continuations, duplicated rows and finite From statuses, are preserved. Failed, timed-out, empty or missing JSON exports never count as completed proofs.

All preparation histories remain immutable. The first audit reader failed because identical helper contracts occur twice; the second matched the `osGetSystemTime64` macro call as a declaration. The final reader requires exact typed-prototype/definition adjacency and passes all nine contract boundaries. These are reporting-only corrections, not proof retries. Source and preprocessing byte identity is distinguished from comment/string-aware executable-token identity.

The diagnostic baseline has no SDK fingerprint. Every separate setup/formal/native phase starts with a full source/header/generated-profile/tool capture, all 751 installed share files and 32,376 SDK headers. These declared roots do not freeze the entire host, all runtime dynamic libraries or all Python imports. Actual commands and captured inputs determine the scope. Earlier server-socket and 17 other handoffs remain historical, source-bound and unaccepted. No production executable, installed model, shared feature configuration or central queue was edited by this investigation.

The measured combined-unit trace prefix is `TRACE_LEVEL DHCPV6_TRACE_LEVEL`, matching actual RelayStart. `DHCPV6_TRACE_LEVEL` is undefined in the captured profile and evaluates to zero in preprocessor conditions. RelayStart is the only selected body with a trace macro; its log is disabled. Ordinary caller observations therefore do not establish safety under logging callbacks in an enabled logging profile. No feature or macro was changed to obtain this result.

## Controls

- native-fixed-01/null-context: excluded entry domain; actual fault attribution required, not external reachability; observed source/boundary match=True.
- native-fixed-01/index-bound: excluded entry domain; actual fault attribution required, not external reachability; observed source/boundary match=True.
- native-fixed-01/index-max: excluded entry domain; actual fault attribution required, not external reachability; observed source/boundary match=True.
- native-fixed-01/short-context: excluded entry domain; actual fault attribution required, not external reachability; observed source/boundary match=True.
- native-fixed-01/short-output: excluded entry domain; actual fault attribution required, not external reachability; observed source/boundary match=True.
- native-fixed-01/short-network: excluded entry domain; actual fault attribution required, not external reachability; observed source/boundary match=True.
- native-fixed-01/readonly-context: excluded entry domain; actual fault attribution required, not external reachability; observed source/boundary match=True.
- native-fixed-01/excluded-tcp-reclaim: abort-only excluded backend reach; no normal return/backend behavior claim; observed source/boundary match=True.
- native-fixed-01/excluded-network-filter: abort-only excluded backend reach; no normal return/backend behavior claim; observed source/boundary match=True.
- proof-fixed-01/false-target: {"property": "dhcpv6RelayOpenClientSocket_ensures_deliberately_false", "count": 5, "valid": 1, "classification": "false property remains unproved; partial valid splits are not a false theorem"}
- proof-fixed-01/false-reclaim: {"property": "tcpKillOldestConnection_ensures_deliberately_false_reclaim", "count": 2, "valid": 1, "classification": "false property remains unproved; partial valid splits are not a false theorem"}
- proof-fixed-01/false-clock: {"property": "osGetSystemTime_ensures_deliberately_false_clock", "count": 1, "valid": 0, "classification": "false property remains unproved; partial valid splits are not a false theorem"}
- proof-fixed-01/false-task: {"property": "osCreateTask_ensures_deliberately_false_task", "count": 1, "valid": 0, "classification": "false property remains unproved; partial valid splits are not a false theorem"}
- proof-fixed-01/missing-null: selected target call requirement remains unproved; coupled violations do not establish isolated necessity; selected requirements 2/11 Valid.
- proof-fixed-01/missing-index: selected target call requirement remains unproved; coupled violations do not establish isolated necessity; selected requirements 9/11 Valid.
- proof-fixed-01/missing-index-max: selected target call requirement remains unproved; coupled violations do not establish isolated necessity; selected requirements 9/11 Valid.
- proof-fixed-01/missing-unused: selected target call requirement remains unproved; coupled violations do not establish isolated necessity; selected requirements 10/11 Valid.
- proof-fixed-01/missing-entropy: selected target call requirement remains unproved; coupled violations do not establish isolated necessity; selected requirements 10/11 Valid.
- proof-fixed-01/missing-registry: selected target call requirement remains unproved; coupled violations do not establish isolated necessity; selected requirements 9/11 Valid.

## Replay and preservation

Generate a fresh diagnostic profile with run_baseline.py --assets --out. The corrected primary-fixed/run_socket.py accepts --run --assets --out --phase setup/proof/native. Use capture_native_sdk.py with the complete task as --assets and fresh inner/outer outputs; follow exact phase lineage in the result. Fixed 120-second wall limit, 1-second prover limit and one analyzer/prover. The original 15-second baseline lacks SDK fingerprint.

final-tools/validate_replay.py is read-only and accepts --baseline, --assets, repeated corresponding --phase and --sdk, and a fresh --out. It reconstructs ordered argv, preserves full CSVs and exact unique goal identities, and permits real solver variance. It runs no analysis, native executable or tests. First 31 policy and 15 feature tests ran after all captures closed. All 18 prior seals are rehashed. Initial and corrected setup captures, and both failed audit readers, remain immutable. No installed model, production executable or shared configuration was changed.
