# Parallel IGMP Host current-state and state-change report investigation

No primary certificate or general API closure is claimed. The initial bounded dynamic domains and separate quiet readable domains remain distinct; all timeout/missing reports, helper/caller gaps, capacity cuts and four unresolved negative controls are retained. Current coordinator schedules are appended after this source-bound historical account.

Coordinator review verifies all captured project C/H and exact command/source/config/header inputs, four-field nonempty goal identities, complete seven-column CSVs, source contracts and statement maps, separate Qed inventories, full preprocessing with the exact two indentation-only lines, actual native split definitions/prefixes and source bindings. Native observations concern initialized bounded layouts and constructed error paths, not universally protocol-valid memberships, successful transmission or public-call-chain closure.

## Worker account (historical evidence)

# Host Current-State / State-Change reports — sealed, unreviewed

Targets: `igmp/igmp_host_misc.c:igmpHostSendCurrentStateReport:1` and `igmpHostSendStateChangeReport:1`. `reviewed=false`, `accepted=false`, `certified=false`. **Neither primary has a completed portfolio report. No general or no-emission sender theorem is certified.** Actual bodies, partial helpers/callers, finite native results, unresolved controls and all timeouts remain separate. No production executable/model changes or installed public contract.

## Domains, ordering and the single follow-up

Both functions allocate an actual1024-byte report before reading context. Real allocation failure returns without reading even a NULL context. The formal candidates require valid context storage; this NULL/OOM class is native-only, not an assumed failure provider or a claim that NULL is safe when allocation succeeds.

Initial Current-State is a bounded dynamic memory/size diagnostic: writable context, initialized group states and guarded active/matching address, mode, filter-count/source and query-count/source fields; reached counts are at most4. General requests avoid queried-count/source reads. Inactive/unmatched rows need no mode/list initialization. Some field requirements are conservative (including initialized filter-source slots and potential record addresses). No whole-context initialization or interface/send guarantee is supplied. The original `terminates false` / `exits true` and unbounded effects remain; there are no functional posts.

Initial State-Change likewise requires writable context and initialized states. Active rows need an initialized retransmission counter. Positive counters require mode/filter/count/source data; pending lists are unused. Zero counters require bounded initialized active allow/block entries, including their counters; filter mode/list data are unused. Addresses are required for potentially emitted records. No initialized interface or successful send/allocator assumption is added. General downstream memory, lifetime, frame and callback obligations remain open.

Current-State processes **every matching group**, including duplicate group addresses. With a general request or an empty recorded-query list it copies the filter. With recorded sources, INCLUDE keeps the intersection; other modes take the removal branch, removing one recorded occurrence for each filter occurrence. This is ordered list behavior, not an assumed mathematical-set rewrite. A matched row's queried count is finally cleared even if no record is emitted, but initial OOM skips that write.

State-Change serializes filter records when the group counter is positive, otherwise ALLOW then BLOCK records from pending lists. It then invokes actual DecGroupRetransmitCounters before the final Flush. Positive group counters decrease; zero counters process pending lists backwards and remove the first matching address when a source counter reaches zero. Duplicates affect order and identity of shifted entries; no blanket per-entry decrement theorem is claimed. A later real send error does not undo these earlier changes. The function itself does not change group state/filter mode or schedule timers.

The single separate follow-up is a **different theorem**, not an equivalent frame rewrite:

| Follow-up | Domain and new claims | Deliberate exclusions |
|---|---|---|
| Current no-emission | Readable context, initialized states/guarded active addresses, every row unmatched; attempted termination/no-exit and state initialization/state-value/guarded-address-value preservation | Every matched row, including legitimate INCLUDE-empty cases |
| State no-emission | Readable context, initialized states, all NON_MEMBER; attempted termination/no-exit and state initialization/value preservation | Every active row, including legitimate empty-pending cases |

Readable storage admits readonly objects; unreachable dynamic-list requirements are dropped. `quiet-domain-change.json` maps every unchanged/changed/dropped/added requirement and each new post exactly. Both primary contracts retain **unbounded assigns**: selected caller-owned field posts are not a whole write-frame theorem, and actual allocation/free/heap/errno effects need separate reasoning. No blanket `assigns nothing` is used for the senders. Original full candidates remain unchanged. The actual empty-Flush contract is freshly re-proved in this profile, with its own separate scope.

## Capacity and public-caller boundary

Under captured four-group/four-source counts, each Current record is at most8+4×4=24 bytes, at most four records, for104 bytes total. State produces at most two24-byte records per group, at most eight records, for200 bytes total. These source-level bounds depend on preserved reached count bounds and actual helper/object ownership. They make the internal1024-byte capacity Flush branches unreachable in that bounded ordinary traversal; only the final Flush remains. **Formal capacity/loop obligations did not close.** Three raw capacity assertions per function remain (Current has two active assertions and one inactive zero-source branch in this profile); their downstream goals are conditional on unproved cuts.

The native maxima and6902 observed calls per variant confirm one final Flush for those finite layouts. They do not turn the source argument into a general API proof. The earlier direct repeated16/24-byte buffer-growth/OOM witnesses from Flush/Merge are not imported as sender/public/network defects: these bounded senders allocate once, build a report below1024 and flush finally, rather than grow a previously shortened report.

HostTick calls Current-State for general/group timers and State-Change for retransmission; HostStateChangeEvent calls State-Change after updating membership/filter state. Later timer/RNG/status/cleanup operations and arbitrary callback/alias preservation remain unproved here. No fresh full HostTick/StateChangeEvent execution/certificate is claimed. Direct ordinary caller fixtures are distinct from these public-call-site source observations. No RNG or volatile clock is reached by these two primaries in the investigated paths.

Captured profile stays Host/IPv4/IPv6/Ethernet/VLAN/VMAN/port-tag enabled, Router/Snooping/IPsec disabled as generated, actual no-RTOS libc heap and1536-byte blocks, group4/source4/tick200/robustness2/max-message1024, little endian and undefined IGMP_TRACE_LEVEL. Features/models/limits were not changed.

## Exact formal evidence

Initial Current announced1283 and State710 goals: both100s wall timeout, no JSON. Follow-up no-emission Current1817 and State985 also timeout/noJSON. A full Current Qed-only inventory attempt announced1283 and timed out/noJSON. The separate full State Qed report has710 unique exact goal/behavior/property/function keys,217 Valid and185/531 RTE: **inventory only, not additional portfolio evidence**. No partition or union claim, no synthetic prover report, no combined certificate and no second refinement.

| Function/scope | Valid/total | RTE valid/total |
|---|---:|---:|
|primary/igmpHostDecGroupRetransmitCounters|230/232|92/92|
|primary/igmpHostFindSrcAddr|35/35|13/13|
|primary/igmpHostFlushReportRecords|8/35|5/20|
|primary/igmpHostMatchGroup|18/18|8/8|
|primary/igmpHostRemoveSrcAddr|76/78|21/21|
|primary/ipAllocBuffer|7/10|5/8|
|primary/ipv4FindSrcAddr|35/35|13/13|
|primary/ipv4RemoveSrcAddr|77/77|22/22|
|primary/netBufferAt|43/59|15/21|
|primary/netBufferFree|9/11|0/0|
|primary/netBufferGetLength|24/24|9/9|
|followup/quiet-igmpHostFlushReportRecords|52/52|20/20|

Match console output says20/20, but its scheduled/nonempty raw JSON inventory is18; only18 is reported here. Dec retains the two `loop_invariant_rows*_preserved_part1` obligations. HostRemove retains shifted-invariant preservation and `remove_ensures_4_part1`. Allocation retains two returned-local/offset initialization goals and a writable-offset goal; At/Free and original nonempty Flush retain their actual memory/helper/frame/lifetime gaps. Dependent successes do not close these providers. The empty Flush52/52 result prunes all buffer/interface/send work and does not certify either primary.

Private C definitions and complete-type providers match. Their private headers remove old attached specs, but no scoped public contract is installed. Captured SetLength and Free C definitions retain stronger existing specifications than fallback headers; both differences are unchanged and hashed. Other audited helper C/H specifications match. Existing helpers/bodies/loop annotations are retained; no initialization bridge, successful provider or installed-model repair. Typed only; no Bytes acceptance. Exact no-filter-init/no-init-const/no-init-summarize-array/literals/split/no-pruning/cache-none/par1/prover1s settings and translation warnings are preserved.

## Callers, finite From and controls

| Caller | Modular WP | Selected actual-body Eva | Selected From |
|---|---:|---|---|
|proofCurrentEmpty|full 7/19; quiet 7/12|248Valid, 625Dead, 10Unknown|9Valid, 5Unknown|
|proofCurrentMismatch|full 5/21; quiet 7/14|252Valid, 623Dead, 10Unknown|9Valid, 5Unknown|
|proofCurrentQuietActive|full 11/23|259Valid, 11Unknown, 617Dead|9Valid, 5Unknown|
|proofCurrentSourceEmpty|full 11/14|347Valid, 11Unknown, 529Dead|12Valid, 5Unknown|
|proofStateEmpty|full 3/20; quiet 6/11|242Valid, 629Dead, 10Unknown|8Valid, 5Unknown|
|proofStateQuietActive|full 9/26|295Valid, 593Dead, 10Unknown|12Valid, 5Unknown|
|proofCurrentReadonly|quiet 3/7|234Valid, 13Unknown, 645Dead|9Valid, 5Unknown|
|proofStateReadonly|quiet 4/6|225Valid, 652Dead, 10Unknown|8Valid, 5Unknown|

Modular callers remain conditional on unproved full/quiet definitions and helper cuts. Readonly globals keep WP initialization/known-value gaps under no-init-const. Actual-body Eva is finite and uses standard library models; it is not a combined WP/Eva certificate. Dead, Considered-valid and unselected properties are not independent success; selected From results remain finite-context results.

Frozen `-eva-help` confirms allocator builtins nondeterministically return NULL by default. Existing flags preserve that default. Both active Current clearing assertions are Unknown: OOM legitimately returns before clearing the queried list, independently of other model/precision gaps. No successful-allocation assumption is introduced to make them pass.

Fourteen of eighteen intended requirement controls reject the intended label. Four remain unresolved: case6 `filter_sources` is Unknown and also lacks a required record address; case9 `query_sources`, case13 `allow_entries`, and case14 `block_entries` are Unknown. Case9 reaches an uninitialized-value alarm. Other guarded preconditions are also Unknown in these diagnostics; no specific model/translation cause is asserted. They are **not effective intended rejections** and are not counted as passed negative controls. Exact rows/logs are retained; no fixture/contract retry.

Both reachable false posts are0/2 in WP and Invalid in actual-body Eva. Ordinary true/false separation is1/2 as intended. Actual native false-return controls abort after real calls. Reader changes classify the observed four diagnostics explicitly and add binding checks; old exact reader versions are archived, and the earlier reader version was not executed. No raw proof report or verdict is rewritten.

## Native actual-body evidence

Both uninstrumented variants pass900 Current and6000 State initialized context/interface/system byte-frame cases, plus two explicit maxima, four partial calls and two readonly calls. Counts/sources vary0..4, duplicate ordering is retained, and counters include0/1/2/UINT_MAX with ID/statistics wrap cases. An independent record-byte/order oracle and ordered removal/counter reference check actual outcomes.

These are initialized bounded record layouts, **not universally protocol-valid memberships**: fixtures deliberately include filterMode7, a stored nonmulticast192.0.2.9 group address, duplicates and synthetic source values. Interfaces deliberately mark a broadcast source VALID, so actual source selection/IPv4 header/router-alert/checksum construction executes and source validation returns ERROR_INVALID_ADDRESS before excluded services. This is a constructed direct error path, not Init/configuration acceptance, successful transmission, valid-network behavior or public-caller reachability.

Separate observers delegate actual Flush, Send and malloc/free unchanged. Per variant,6902 grid/max calls each make exactly one final Flush, one real allocation and one free, with zero borrowed frees. Before Flush the host-order count, complete initialized payload and record ordering are checked; before real Send, count byte order, destination, logical length, one-chunk span and checksum are checked. Observation is disabled for the four partial and two readonly extras; those are not added to the6902 observer total. Uninstrumented results remain separate.

Eight uninstrumented children each impose only their own64MiB address-space limit, exhaust real1536-byte libc allocations, assert positive exhaustion, verify actual ipAllocBuffer returns NULL without changing offset123, then execute Current/State with NULL or poisoned context. Context bytes stay unchanged. Counts are environment-dependent and not emitted/golden. Held blocks are released by child exit, not manually freed. These observations are not an allocator theorem or failure injection.

Ten excluded services per variant are abort-only sentinels with direct controls. Both primary false-return controls and the wrong-count observer control also abort:26 executions total, plus two trace compile rejects. No excluded service supplies success.

Thirty-five definitions are selected/linkable actual bodies, not universal execution coverage. HostMisc's seven selected definitions are compiled in separate units, each retaining its exact per-variant full declaration prefix and definition, to expose same-source Flush calls to link wrapping. Both uninstrumented and observer binaries use this extraction transformation; they are not whole-production-binary equivalence claims.

The frozen read-only binding audit finds no static declaration or object definition in either captured HostMisc prefix; its entire remainder contains22 function definitions and no other global definitions. The prefix inventory has542 type declarations,140 external-function declarations,599 function prototypes and23 external-object declarations. None of the seven selected HostMisc bodies references those external objects or contains a static declaration. Their direct callees map to the recorded single actual definitions; other selected units remain unsplit, with actual shared constants and libc/global effects retained. This is an explicit audit of this captured source/profile, not a generic C parser or a universal splitting theorem.

HostMisc full preprocessing differs only in leading indentation introduced alongside capacity annotations. Full string/comment-aware token comparison and separate indentation normalization pass; exact raw diffs and each variant's own full-preprocessing/definition/prefix hashes are retained. The other ten units are byte-identical. Selected HostFind and IPv4Multicast units narrowly retain the inherited sign-compare exception for unchanged actual int_t/uint_t loops; all other selected units and caller fixtures are strict. Whole-TU syntax checks separately qualify existing sign-compare/incompatible-pointer-types warnings. UBSan only; packed accesses, pointer/type/lifetime behavior and byte frames are captured GCC/ABI observations, not portable effective-type/provenance or whole-object/padding initialization theorems.

## Provenance and replay

Every substantive phase captures source/config/runner inputs, exact argv, all751 installed share files including158drv/30gen, all27856 native system/compiler header files and six resolved executables. Generated config, Why3 config and original native/WP commands are explicit wrapper inputs. Twenty-eight dependency units bind reached native headers. This is the stated scope, not a complete host OS/runtime-image freeze. All historical task-input versions are preserved with no metadata exception; the previous1282-file Flush/Merge seal is reverified unchanged. The worker's historical HostInit annotation remains captured but is not a provider.

Fifty-five full seven-column CSV reports preserve literal behavior continuations and multiplicities. Read-only validation enforces actual commands, consumed source/header bytes, exact raw goal identities, native/binding identity, full properties and the explicitly classified controls; genuine solver/property status variance and missing-report limitations are reported. Synthetic reader rejection fixtures are not prover evidence. All31 policy and15 feature tests pass. No production executable/model changes, commits or central queue edits.

From snapshot `CycloneTCP`, set `TASK=../tmp/host-state-report` and use fresh output names:

```sh
python3 "$TASK/full_share_freeze.py" --out BASE_FULL -- python3 "$TASK/baseline.py" --out BASE_PARENT
# BASE=BASE_PARENT/run
python3 "$TASK/run_frozen.py" --baseline BASE --out PRIMARY -- python3 "$TASK/replay.py" --run BASE --out PRIMARY
python3 "$TASK/run_frozen.py" --baseline BASE --out FOLLOWUP -- python3 "$TASK/followup.py" --run BASE --out FOLLOWUP
python3 "$TASK/run_frozen.py" --baseline BASE --out EVIDENCE -- python3 "$TASK/evidence.py" --run BASE --out EVIDENCE
python3 "$TASK/run_frozen.py" --baseline BASE --out NATIVE -- python3 "$TASK/native_replay.py" --run BASE --out NATIVE
python3 "$TASK/replay_validator.py" --baseline BASE --primary PRIMARY --followup FOLLOWUP --evidence EVIDENCE --native NATIVE --reference "$TASK/replay-expectations.json"
```

The fresh validator is read-only and does not require historical seal/queue/history/test logs. Raw outputs: `proof/frama-c/codebase/out-igmp-host-state-report-*`; result: `result-host-state-report.json`; completion manifest: `tmp/host-state-report/completed.json`. No further target started.

| Schedule | Coordinator result | Runtime checks Valid/total |
|---|---:|---:|
| primary/igmpHostDecGroupRetransmitCounters | 232/232 | 92/92 |
| primary/igmpHostFindSrcAddr | 35/35 | 13/13 |
| primary/igmpHostFlushReportRecords | 8/35 | 5/20 |
| primary/igmpHostMatchGroup | 18/18 | 8/8 |
| primary/igmpHostRemoveSrcAddr | 76/78 | 21/21 |
| primary/igmpHostSendCurrentStateReport | No JSON; announced 1283 | Unavailable |
| primary/igmpHostSendStateChangeReport | No JSON; announced 710 | Unavailable |
| primary/ipAllocBuffer | 7/10 | 5/8 |
| primary/ipv4FindSrcAddr | 35/35 | 13/13 |
| primary/ipv4RemoveSrcAddr | 77/77 | 22/22 |
| primary/netBufferAt | 43/59 | 15/21 |
| primary/netBufferFree | 9/11 | 0/0 |
| primary/netBufferGetLength | 24/24 | 9/9 |
| followup/full-qed-igmpHostSendCurrentStateReport | No JSON; announced 1283 | Unavailable |
| followup/full-qed-igmpHostSendStateChangeReport (Qed inventory only) | 217/710 | 185/531 |
| followup/quiet-igmpHostFlushReportRecords | 52/52 | 20/20 |
| followup/quiet-igmpHostSendCurrentStateReport | No JSON; announced 1817 | Unavailable |
| followup/quiet-igmpHostSendStateChangeReport | No JSON; announced 985 | Unavailable |
| evidence/false-igmpHostSendCurrentStateReport | 0/2 | 0/0 |
| evidence/false-igmpHostSendStateChangeReport | 0/2 | 0/0 |
| evidence/proofCurrentEmpty | 7/19 | 3/4 |
| evidence/proofCurrentMismatch | 5/21 | 5/6 |
| evidence/proofCurrentQuietActive | 11/23 | 7/8 |
| evidence/proofCurrentSourceEmpty | 11/14 | 0/0 |
| evidence/proofSeparation | 1/2 | 0/0 |
| evidence/proofStateEmpty | 3/20 | 3/4 |
| evidence/proofStateQuietActive | 9/26 | 9/10 |
| evidence/quiet-proofCurrentEmpty | 7/12 | 3/4 |
| evidence/quiet-proofCurrentMismatch | 7/14 | 5/6 |
| evidence/quiet-proofCurrentReadonly | 3/7 | 0/0 |
| evidence/quiet-proofStateEmpty | 6/11 | 3/4 |
| evidence/quiet-proofStateReadonly | 4/6 | 0/0 |

Neither initial nor quiet primary has a completed proof report. The quiet domains are distinct theorems with unbounded assigns and attempted field-preservation/termination posts. Fresh empty Flush is a separate helper scope; Qed inventories are diagnostic only. Four intended negative controls remain unresolved. Native direct error-path layouts and per-function extraction are explicitly qualified.

Goal outcome differences: {"primary/igmpHostDecGroupRetransmitCounters": [{"behavior": null, "coordinator_passed": true, "goal": "typed_igmpHostDecGroupRetransmitCounters_loop_invariant_rows_preserved_part1", "worker_passed": false}, {"behavior": null, "coordinator_passed": true, "goal": "typed_igmpHostDecGroupRetransmitCounters_loop_invariant_rows_2_preserved_part1", "worker_passed": false}]}

Stage status differences: {}

Warning differences: {"followup/quiet-igmpHostSendCurrentStateReport": {"coordinator": {"Cast with incompatible pointers types": 13, "Degenerated": 0, "Unknown callee": 0, "\\aligned not supported": 1, "\\valid_function not supported": 1, "might be unsound": 0, "unbound variable in of_term": 547, "valid_function not yet implemented": 0}, "worker": {"Cast with incompatible pointers types": 13, "Degenerated": 0, "Unknown callee": 0, "\\aligned not supported": 1, "\\valid_function not supported": 1, "might be unsound": 0, "unbound variable in of_term": 477, "valid_function not yet implemented": 0}}, "followup/quiet-igmpHostSendStateChangeReport": {"coordinator": {"Cast with incompatible pointers types": 14, "Degenerated": 0, "Unknown callee": 0, "\\aligned not supported": 1, "\\valid_function not supported": 1, "might be unsound": 0, "unbound variable in of_term": 613, "valid_function not yet implemented": 0}, "worker": {"Cast with incompatible pointers types": 14, "Degenerated": 0, "Unknown callee": 0, "\\aligned not supported": 1, "\\valid_function not supported": 1, "might be unsound": 0, "unbound variable in of_term": 552, "valid_function not yet implemented": 0}}, "primary/igmpHostSendCurrentStateReport": {"coordinator": {"Cast with incompatible pointers types": 13, "Degenerated": 0, "Unknown callee": 0, "\\aligned not supported": 1, "\\valid_function not supported": 1, "might be unsound": 0, "unbound variable in of_term": 577, "valid_function not yet implemented": 0}, "worker": {"Cast with incompatible pointers types": 13, "Degenerated": 0, "Unknown callee": 0, "\\aligned not supported": 1, "\\valid_function not supported": 1, "might be unsound": 0, "unbound variable in of_term": 481, "valid_function not yet implemented": 0}}, "primary/igmpHostSendStateChangeReport": {"coordinator": {"Cast with incompatible pointers types": 14, "Degenerated": 0, "Unknown callee": 0, "\\aligned not supported": 1, "\\valid_function not supported": 1, "might be unsound": 0, "unbound variable in of_term": 643, "valid_function not yet implemented": 0}, "worker": {"Cast with incompatible pointers types": 14, "Degenerated": 0, "Unknown callee": 0, "\\aligned not supported": 1, "\\valid_function not supported": 1, "might be unsound": 0, "unbound variable in of_term": 539, "valid_function not yet implemented": 0}}}

Fresh helper DecGroupRetransmitCounters232/232 has2 additional WP obligations Valid. Its80distinct CSV property statuses/82rows are reporting effects, not82 extra proof goals; dependency closure remains separate. Generated-path differences and failed reader comparisons are preserved in coordinator evidence.
