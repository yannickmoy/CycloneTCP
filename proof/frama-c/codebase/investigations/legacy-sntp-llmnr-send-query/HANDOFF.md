# LLMNR SendQuery handoff

**Investigated; reviewed=false, accepted=false, certified=false.** One approved initial annotation candidate and fixed formal/native sequence; no refinement or repeated substantive schedule. Production executable code, helper contracts, models and configuration unchanged.

Target: `llmnr/llmnr_client.c:llmnrSendQuery:1`. Functional formatting/return/memory/frame/dependency/call-contract evidence only; no delivery, authenticity or cryptographic claim.

## Scope

Matched C/H annotations require only readable initialized type and give an unsupported-type error/no-write/result-From behavior. Supported-type effects remain unbounded. Original terminates-false/exits-true clauses remain; their proved rows do not establish unconditional termination or no exit. Minimal global requirements do not suffice for later supported-path safety or a complete safe public API.

Type is read before allocation. Actual allocation failure can avoid id/name/interface/port. A zero-length netBufferAt result is dereferenced without a NULL check; its contract alone supplies neither full header extent nor ownership. Actual encoder0 is unchecked, type is reread for question formatting, SetLength status is ignored, dumping precedes UDP, interface/context/port are reread, and actual free follows UDP before its error is returned. Arbitrary helper writes/aliases/lifetime preservation remain open.

Ordinary terminated64-byte name-member storage gives a source-level81-byte maximum formatted query within512 requested payload bytes, not an allocator theorem. Direct malformed-name packets and separate64-label/81-multilabel helper cases do not establish ordinary-caller malformed-name reachability. No successful provider or SetLength-failure fixture was manufactured.

## Exact WP scopes

Pilot01:19 successful zero-goal diagnostics,32 successful Eva contexts,26 WP invocations. Twenty complete nonempty exports and six90-second missing JSON exports.

| Stage | Passed / exported | RTE passed / exported | Process / announced |
|---|---:|---:|---|
| pilot/independent-send | 112/167 | 35/71 | rc 0; 167 |
| pilot/selected-invalid-type | 72/72 | 0/0 | rc 0; 72 |
| pilot/helper-dnsEncodeName | 79/83 | 37/37 | rc 0; 83 |
| pilot/helper-udpAllocBuffer | 4/7 | 2/5 | rc 0; 7 |
| pilot/helper-ipAllocBuffer | 6/9 | 4/7 | rc 0; 9 |
| pilot/helper-netBufferAlloc | 22/35 | 17/25 | rc 0; 35 |
| pilot/helper-memPoolAlloc | 4/6 | 1/2 | rc 0; 6 |
| pilot/helper-memPoolFree | 3/4 | 0/0 | rc 0; 4 |
| pilot/helper-netBufferSetLength | No nonempty JSON | — | timeout 90 s; 127 |
| pilot/helper-netBufferFree | 9/11 | 0/0 | rc 0; 11 |
| pilot/helper-netBufferGetLength | 24/24 | 9/9 | rc 0; 24 |
| pilot/helper-netBufferAt | 25/39 | 13/19 | rc 0; 39 |
| pilot/helper-udpSendBuffer | No nonempty JSON | — | timeout 90 s; 122 |
| pilot/helper-ipv4SelectSourceAddr | 165/165 | 115/115 | rc 0; 165 |
| pilot/helper-ipv6SelectSourceAddr | No nonempty JSON | — | timeout 90 s; 179 |
| pilot/helper-udpRegisterRxCallback | 70/71 | 21/22 | rc 0; 71 |
| pilot/helper-udpUnregisterRxCallback | 61/64 | 21/23 | rc 0; 64 |
| pilot/helper-swapInt16 | 2/2 | 0/0 | rc 0; 2 |
| pilot/helper-swapInt32 | 2/2 | 0/0 | rc 0; 2 |
| pilot/false-post | 1/2 | 0/0 | rc 0; 2 |
| pilot/missing-type | 72/72 | 0/0 | rc 0; 72 |
| pilot/fixture-callers | 4/10 | 0/0 | rc 0; 10 |
| pilot/general-send | 36/93 | 33/71 | rc 0; 93 |
| pilot/affected-caller-requirements | No nonempty JSON | — | timeout 90 s; 75 |
| pilot/ordinary-callers | No nonempty JSON | — | timeout 90 s; 236 |
| pilot/target-helper-independent | No nonempty JSON | — | timeout 90 s; 556 |

Completed means rc0/no timeout/exact nonempty schedule, unique goal/behavior plus function/property and strict boolean passed iff verdict valid. Seven-column CSV preserves literal recognized continuation newlines and duplicate rows. Actual overlaps are recorded, not summed as a partition/certificate. Announced goals without JSON are not inventories. The combined group is independent multi-function WP, not saved-Eva proof.

Candidate112/167 and original36/93 have different obligations. Invalid72/72 has zeroRTE. Candidate helper cuts pass1/20: only zero-length netBufferAt offset arithmetic, not storage/initialization/ownership. Fixture4/10 leaves initialization/assertion/termination/exit gaps; general caller stages have no JSON. Encoder79/83 retains three invariant-preservation and one variant-decrease gap. IPv4 source165/165 is under its existing strong domain and scope/prefix-helper contracts, without a functional selection post; it does not close UDP calls. Original helper C/H/loop and libc/model/callee assumptions remain.

## Finite Eva / From and controls

Invalid-type finite requirements/frame/post are Valid, but resultFrom is Unknown. NULL-entry readability and missing-type initialization are Invalid or unreachable. Sparse supported paths reach Invalid id initialization on allocation-success branches while malloc also permitsNULL. Normal encoding/allocation/cleanup dependencies retain Unknown rows. Actual Tick invalid-type FAILED assertion is Unknown; a later FAILED-only fixture state follows assertion reduction. Dead/pruned/Unknown/Invalid paths remain nonpositive.

False-post WP1/2 proves only the legitimate error post; finite false post is Invalid or unreachable. Missing-type selected72/72 zeroRTE is insensitive; actual Eva initialization rejection is separate. No refinement was used to suppress these boundaries.

| Candidate context | Valid target From | Valid helper From | Valid target frame | Nonvalid / Dead rows |
|---|---:|---:|---:|---:|
| pilot/eva-invalid-invalidAny | 0 | 0 | 1 | 1 / 787 |
| pilot/eva-invalid-invalidUnknown | 0 | 0 | 1 | 1 / 787 |
| pilot/eva-invalid-invalidReadonly | 0 | 0 | 1 | 1 / 787 |
| pilot/eva-invalid-supported4Sparse | 0 | 5 | 0 | 8 / 690 |
| pilot/eva-invalid-supported6Sparse | 0 | 5 | 0 | 8 / 688 |
| pilot/eva-invalid-send4 | 0 | 10 | 0 | 34 / 487 |
| pilot/eva-invalid-send6 | 0 | 10 | 0 | 34 / 484 |
| pilot/eva-invalid-ordinaryResolve4 | 0 | 22 | 0 | 45 / 369 |
| pilot/eva-invalid-ordinaryTickInvalid | 0 | 0 | 1 | 2 / 747 |

These are finite surviving-path observations, not complete caller/helper validation. All32 contexts and all seven-field rows remain in validator outputs.

## Native observations

Original/candidate plain/sanitized runs each pass37 finite cases: INVALID10,DIRECT20,RESOLVE2,TICK3,HELPER2; READONLY4 is a DIRECT subset. Per-run observers: ALLOC24,FREE24,ENCODE28,ENCODE_DEST26,SET24,UDP24,UNREGISTER5,CLOCK5,LOCK2,UNLOCK2,IDENTIFIER_CALLS2,MALFORMED10. Four runs are not148 proof obligations. Independent byte oracles check formatting and real errors/cleanup. Resolve/Tick are actual finite caller fixtures, not general caller closure.

Ten delegates preserve actual helper arguments/returns/writes. Five excluded backends are abort-only: ipSendDatagram,dnsSendQuery,mdnsClientSendQuery,nbnsSendQuery,dnsSelectNextServer. Each has a direct abort control. Actual llmnrProcessResponse is linked and registered but unexecuted. Actual IPv4/IPv6 target/UDP paths reach IP-send abort separately; no successful network return, checksum theorem or normal cleanup on those abort paths is claimed.

Each original/candidate has12 aborts: NULLentry UBSan; one-byte entry ASan READ4 atbase+8,7bytes beyond its end; NULLinterface UBSan; unterminated member ASan READ1 at168-byte allocation end; encoder overlap stack WRITE1; five direct exclusions; two real-family IP-boundary aborts. The unterminated witness passes the64-byte name-member boundary before the whole-object error, so no portable defined-prefix claim. NULLinterface/unterminated controls can satisfy minimal type requirements while exposing open later safety. Encoder overlap bypasses target and violates helper separation. Packed fields/enum/off-member behavior is compiler/ABI evidence, not effective-type/provenance/lifetime or external-reachability proof.

Both32MiB child limits retained19,682 real allocations before two type-only OOM paths and TickOOM; invalidtype avoidsallocation. Environment-specific count may vary; no resource theorem. Strict builds report only socketFindMulticastSrcAddr atcore/socket_misc.c:668:17 sign-compare, one error in each original/candidate unit. No format exception. Actual delegate/exclusion symbol maps and all40 preprocessing comparisons pass.

## Provenance and replay

All751 installed share files/eight resolved executables and project/dependency/config/task/views are frozen; formal8,026/native8,034 inputs are stable. Native actual GCC-M headers before/after are captured, not exhaustive SDK/loaded libraries/plugins/compiler subprograms. Formal local libc models versus native libc remain explicit assumptions. Measured no-RTOS and IPv4/IPv6 features remain; absent trace macros are not explicit zero definitions, while actual preprocessing eliminates logging. No debug/RTOS/unmeasured feature closure.

Exact baseline omissions are callee-contracts.c and two strategy units; actual net_mem/net_misc bodies/original headers replace generated buffer/random declarations. All24 normalized declaration/definition boundaries and consumed header differences, including historical private SNTP/NTP annotations, remain recorded. No inline path or silent helper specification removal.

Preflight01 preserves its zero-goal failed native fixture preparation. Native02 changes only early unistd/_DEFAULT_SOURCE and volatile one-byte negative extent; native driver and proof/helper contracts unchanged. Corrected preflight02 has19 successful zero-goal stages. Root approved the exact map before formal execution; native started only after formal capture closed. No additional refinement/retry occurred.

The read-only portable validator pins exact argv/goal/source/header/config/provider/model identities and allows genuine fresh solver/export variance. It never substitutes historical results. Only complete generated-header include-path and Why3 provider-path lines are narrowly normalized; all other bytes and raw/provider hashes remain. Historical tests/preservation/sealing are separate. The inherited previous-task failed-audit producer binding is verified against its exact saved snapshot, not retroactively matched to the current path.

From an equivalent CycloneTCP root:

```sh
python3 ../tmp/llmnr-send-query/baseline-assets/verify_parallel_model_freeze_v3.py --out proof/frama-c/codebase/out-UNIQUE-baseline-all-models -- python3 ../tmp/llmnr-send-query/baseline-assets/run_baseline.py --out proof/frama-c/codebase/out-UNIQUE-baseline
python3 ../tmp/llmnr-send-query/candidate01-assets/replay.py --run proof/frama-c/codebase/out-UNIQUE-baseline --out proof/frama-c/codebase/out-UNIQUE-pilot --assets ../tmp/llmnr-send-query/candidate01-assets --native-assets ../tmp/llmnr-send-query/native02-assets
python3 ../tmp/llmnr-send-query/native02-assets/replay_native.py --run proof/frama-c/codebase/out-UNIQUE-baseline --formal proof/frama-c/codebase/out-UNIQUE-pilot --out proof/frama-c/codebase/out-UNIQUE-native --assets ../tmp/llmnr-send-query/native02-assets
python3 ../tmp/llmnr-send-query/launch_validation.py --baseline proof/frama-c/codebase/out-UNIQUE-baseline --phase pilot=proof/frama-c/codebase/out-UNIQUE-pilot --native proof/frama-c/codebase/out-UNIQUE-native --native-view-phase pilot --out proof/frama-c/codebase/out-UNIQUE-validation --capture-out proof/frama-c/codebase/out-UNIQUE-validation-freeze
```

Pass `--baseline-selection` for an alternate selection path. Keep explicit native02 assets; the preserved default native01 fixture is the failed preparation version. Execute each retained phase once. Detailed scope: `tmp/llmnr-send-query/FINAL_SCOPE.md`.

Result SHA256: `8b9f4eb29d02ab11b6e63c2df028b819ee4945862c79b2da8d52e23f762b41c7`.
Patch SHA256: `c2a33fef5bf490445f91a9a8aff7febba7b5cdd8e4edd74ee7598aa49ca82db7`.
Validator SHA256: `b166f2c5eae30adccd73b5605fa1bf0b84e6c3d1c04d8e63c4d46a04c7fdbdc1`.
Assets: 74; reports: 23; input manifests: 9; raw files: 1900.
Verified 60851 prior hashes and 9698 current inputs, plus explicit inherited historical binding. Policy31/31 and feature15/15 passed after captures closed.

Reviewed/accepted/certified=false. Coordinator alone integrates or assigns another lease.
