# DHCPv6 Confirm / Dad — unreviewed investigation

Both targets remain unaccepted. Actual target/helper bodies, modular callers, combined residual obligations and finite native observations are separate. No previous package supplies an accepted provider.

Fixed recorded attempts: 34/36 successful nonempty WP exports; 11/11 completed Eva invocations; 126 commands. Completed Eva is not an alarm-free/general theorem. The first 31 policy and 15 feature tests passed.

## Independent results

- `proof-01/dhcpv6ClientStateConfirm-original`: 24/64.
- `proof-01/dhcpv6ClientStateDad-original`: 10/22.
- `proof-01/dhcpv6ClientStateConfirm-scoped`: 34/66.
- `proof-01/dhcpv6ClientStateDad-scoped`: 12/24.

## Source and contract scope

Confirm samples the actual volatile clock before the wrapped timestamp+timeout comparison. Both due and future branches read retransmitCount. Due zero count reaches raw transaction-ID generation before Send; due positive count sends, updates timestamp/randomized timeout and increments count. Send errors are ignored. Only the future positive-count branch reads exchangeStartTime+CNF_MAX_RD and can change to BOUND. Every path then calls CheckTimeout, with fresh clock samples and callback-mutated fields reread in source order. The broad candidate requires only unconditional timer/count storage and initialization: later MRD, send, writes and callback fields remain admitted unresolved obligations. Finite future native clocks do not constrain formal volatile samples.

Dad loops over the fixed two client entries. It reads each reached validLifetime; a positive lifetime calls actual ipv6GetAddrState. The first TENTATIVE result returns without reading later client entries. INVALID changes to DECLINE then returns. Only loop exhaustion reaches the actual trace-disabled DumpConfig body and ChangeState(BOUND). The candidate requires only first-lifetime storage/initialization and does not globally require later fields, an interface, netContext, writable state, or initialization of state when unused. This preserves first-match readonly/sparse entry paths but leaves admitted unsafe late-path inputs; it is not a full API memory theorem.

The existing getter C/private specification requires full interface/addr readability and all three address/state initializations, even when actual first match or all-invalid states avoid later reads. It has no functional-result postcondition. Those inherited caller cuts and declaration/definition differences remain explicit; fresh body counts do not supply a successful provider. The measured no-RTOS clock candidate is freshly selected independently: termination/no exits/assigns systemTicks only, with no return-value, initialization or equality bridge. Both target and clock contracts are matched C/header/private; all production executable bodies remain source-identical.

Actual Tick callers and direct sparse fixtures are included. The extracted netTick artifact is unused. Combined runs after Eva can contain only residual termination/exits and pruned contexts; they are not independent full-body/RTE closure. Typed union warnings, skipped alignment/function-pointer checks, Send flexible-array translation limitations, and the empty trace-disabled DumpConfig schedule stay nonpositive/model-qualified. Functional random-range degeneracy uses the real wrapper; no primitive body, security property or successful backend replacement is investigated.

## Native observations

- `native-01`: {"original": {"checks": 345, "ticks": 2, "messages": 0, "callbacks": 4, "locks": 4, "unlocks": 4, "states": [0, 0, 0, 0, 45, 64, 0, 0, 0, 0, 0]}, "scoped": {"checks": 345, "ticks": 2, "messages": 0, "callbacks": 4, "locks": 4, "unlocks": 4, "states": [0, 0, 0, 0, 45, 64, 0, 0, 0, 0, 0]}}.

Both native views use actual source bodies and declared entry observers only. Cases cover readonly future Confirm, MRD before/at/after boundaries with wrapped clocks and count UINT_MAX, Dad first-match precedence, first tentative returns, INVALID-to-DECLINE and exhausted-to-BOUND effects, ordinary Tick dispatch, degenerate range calls and finite clock/frame samples. Context/interface frames and all three replacement NetContext frames are checked. Actual Confirm state/timeout callbacks mutate count/state/timestamp/clock/interface/netContext; Dad callbacks independently test BOUND and DECLINE dispatch with changed lock pointers. These finite fixtures do not establish arbitrary callback ownership/lifetime or general uninitialized-memory safety.

Candidate-only controls separate excluded first storage/helper inputs, admitted late-entry, interface, readonly and context-lifetime holes caused by callbacks freeing the context, deliberately false result oracles, and named raw-RNG/Send abort boundaries. Short Confirm violates timeout storage and later count storage together; it is not an isolated requirement-necessity test. Native failure attribution binds actual first source/frame/hash and read width/region, distinguishing load start from reported invalid address. NULL member formation and reached field-read compiler attributions were enumerated before execution. Readonly controls additionally require the emitted WRITE classification. No returning send/error/OOM/network or arbitrary callback path is claimed.

## Provenance and limitations

Fresh original fixed15s baseline is diagnostic and lacks an SDK fingerprint. Every separate setup/identity/proof/native phase captures all751 installed share files and32376 SDK/toolchain files from start; the historical wrapper field does not negate that capture. It is not a whole-host/Python-module freeze. Actual whole-source preprocessing and complete body comparisons, matched contracts, full CSV continuations/duplicates and all actual argv remain available. No prior saved states or accepted providers are reused.

Qualification metadata:
{
  "target_domains": "Broad Confirm unconditional initialized readable timer/count fields only; future positive count can read MRD timestamp and transition BOUND. Dad only first lifetime read/init; first tentative can return before later client fields. Admitted late-field, interface, readonly and context-lifetime holes caused by callbacks freeing the context remain unsafe candidate-domain cases, not rejected-precondition successes or complete API theorems.",
  "getter": "Actual ipv6GetAddrState body and inherited C/private clauses, no result postcondition. Existing requirements unnecessarily cover all interface addresses/states and query bytes in legitimate first-match/all-invalid paths; no public/private synchronization or provider certificate claimed.",
  "clock": "Fresh initial Common noRTOS C/H/private candidate permits systemTicks effects only, with termination/no exits; no return-value/init/equality bridge. Independently selected again under exact profile; all model warnings remain.",
  "helper_model": "Typed union-unsoundness, skipped alignment/function-pointer checks, Send flexible-array translation limitations, helper preconditions and empty/weak trace-disabled DumpConfig reports remain nonpositive/model-qualified. Functional random-range wrapper only; primitive body opaque formally and abort boundary natively.",
  "native": "Both-view345checks predicted and checked on closure;18candidate-only controls:5excluded entry/helper,6admitted late/readonly/lifetime,5false oracles,2named abort boundaries. Native byte patterns/ASan do not establish initialization safety. Actual Confirm state+timeout and separate Dad BOUND/DECLINE callbacks mutate state/count/time/context/interface and lock arguments. Full three NetContext and both interface frames checked; no returning Send/OOM/random/network or arbitrary callback theorem.",
  "caller": "Actual Tick + sparse direct fixtures. Confirm future caller data is not a formal volatile sample premise; combined Eva/WP can be pruned/residual only. Dad sparse/full-interface first-match callers distinguish inherited helper precondition and missing-result cuts. Full seven-column From/Dead/Extern statuses remain distinct from independent full-body closure.",
  "provenance": "Fresh diagnostic15s baseline lacks SDK fingerprint. Every separate setup/identity/proof/native phase captures751shares/32376SDK from start; historical wrapper field does not negate these captures. Not whole-host/Python-module freeze. Unexecuted final-reader drafting had one inline preparation substring error before emitting reader files; preserved separately, no evidence reader or source/analysis rerun.",
  "refinements": 0,
  "reviewed": false,
  "accepted": false,
  "certified": false
}

Code-finding reconciliation:
{
  "new_production_defect_confirmed": false,
  "candidate_domain_controls": "Minimal-entry candidates admit late-array storage, NULL interface, readonly transitions and callback-ending context lifetime. These are candidate specification holes and ownership boundaries, not proof of valid public API misuse or network reachability. No new executable repair applied.",
  "known_private_parser_repairs": [
    {
      "path": "/home/moy/framac_parallel_repaired_20261228_082231/worker-dhcp/tmp/dhcpv6-ia-cursor-fix/fixes/dhcpv6-ia-na-cursor/implementation.patch",
      "sha256": "b01a2d89cfac94cd02e40c172abe74cf91fd082a283b90cc9f3010ee8cc7c9c1",
      "installed_in_this_snapshot": false,
      "owner": "coordinator serialized main integration"
    },
    {
      "path": "/home/moy/framac_parallel_repaired_20261228_082231/worker-dhcp/tmp/dhcpv6-advertise-reply-cursor-fix/fixes/dhcpv6-client-option-cursors/implementation.patch",
      "sha256": "0a7216bc2d6d13f9d74ff26edd6b15a894fc281cc21101cb58de1c8c11358310",
      "installed_in_this_snapshot": false,
      "owner": "coordinator serialized main integration"
    }
  ],
  "source_binding": "Captured snapshot bodies remain unchanged. Prior private parser fixes are not installed or substituted; actual parser/Message return paths are not exercised by these native state fixtures.",
  "reviewed": false,
  "accepted": false,
  "certified": false
}

Replay and read-only validator: `/home/moy/framac_parallel_repaired_20261228_082231/worker-dhcp/tmp/dhcpv6-state-confirm-dad/REPLAY.md`. All flags remain false; coordinator integration/acceptance is separate.
