# LLMNR Resolve/Response handoff

**Investigated; reviewed=false, accepted=false, certified=false.** Annotation/tooling only. One approved initial candidate, fixed pilot/native sequence, no refinement or repeated substantive schedule. No aggregate certificate.

Targets: `llmnr/llmnr_client.c:llmnrResolve:1` and `llmnrProcessResponse:1`. Scope is functional parsing, return, memory, frame/dependency and ordinary call-contract verification. Production executable code, models, configuration and helper contracts remain unchanged.

## Scope and actual ordering

Resolve C/H adds readable initialized string requirements, a long-name error/frame/dependency behavior and an unbounded other-name behavior. It calls strlen and the NULL-destination encoder before interface/output use. Cache creation returns a borrowed existing slot; clearing can change an aliased source name before strcpy. Cached IpAddr output stores precede the final reread of interface->netContext for unlock. Actual registration/send failures retain prefix writes and cleanup ordering. The measured profile is no-RTOS; RTOS polling/refcount/backoff/logging paths are excluded and unproved.

Response has a C-definition-only contract for readable initialized context-pointer and chunk-count/length metadata. Its modulo-size_t short-message guard has a no-write frame. The original public header is unchanged because NetInterface is incomplete at that header point. The minimal global requirements do not suffice for general later paths, so neither target has a complete safe public API contract. Short paths need no context-pointee, payload, UDP/pseudo-header or unrelated output initialization.

Response caches interface context before the short-length guard. Total-minus-offset can wrap, and netBufferAt requests the entire computed payload contiguously. Source calls dnsDumpMessage before header rejection; actual measured preprocessing makes it empty. Absent trace macros are not explicit zero definitions. The first matching cache port stops the search even on later rejection. Answer owner name is parsed but not compared and answer class is ignored. Address copies precede clock/TTL reads; uint32 TTL*1000 wraps before the upper 60,000 cap. Actual unregister uses the then-read port before setting RESOLVED. Answer count and skipped-record length rereads remain present. Arbitrary packet/cache/port/interface overlap and lifetime preservation remain open.

## Exact WP scopes

Pilot01 contains 27 successful zero-goal diagnostics, 55 successful Eva contexts and 29 WP invocations: 21 complete nonempty exports, seven 90-second timeouts without JSON, and one rc1 zero-goal model error.

| Stage | Passed / exported | RTE passed / exported | Process / announced |
|---|---:|---:|---|
| pilot/independent-resolve | No nonempty JSON | — | timeout 90 s; 176 |
| pilot/independent-response | No nonempty JSON | — | timeout 90 s; 297 |
| pilot/selected-long-name | 62/62 | 0/0 | rc 0; 62 |
| pilot/selected-short-message | 94/94 | 0/0 | rc 0; 94 |
| pilot/helper-dnsFindEntry | 22/41 | 10/24 | rc 0; 41 |
| pilot/helper-dnsCreateEntry | No nonempty JSON | — | timeout 90 s; 40 |
| pilot/helper-dnsDeleteEntry | 36/36 | 11/11 | rc 0; 36 |
| pilot/helper-dnsEncodeName | 79/83 | 37/37 | rc 0; 83 |
| pilot/helper-dnsParseName | 59/72 | 24/30 | rc 0; 72 |
| pilot/helper-dnsCompareName | 55/78 | 26/41 | rc 0; 78 |
| pilot/helper-netBufferGetLength | 24/24 | 9/9 | rc 0; 24 |
| pilot/helper-netBufferAt | 25/39 | 13/19 | rc 0; 39 |
| pilot/helper-udpRegisterRxCallback | 70/71 | 21/22 | rc 0; 71 |
| pilot/helper-udpUnregisterRxCallback | 61/64 | 21/23 | rc 0; 64 |
| pilot/helper-udpGetDynamicPort | 5/17 | 3/7 | rc 0; 17 |
| pilot/helper-netLock | 4/5 | 1/1 | rc 0; 5 |
| pilot/helper-netUnlock | 4/5 | 1/1 | rc 0; 5 |
| pilot/helper-swapInt16 | 2/2 | 0/0 | rc 0; 2 |
| pilot/helper-swapInt32 | 2/2 | 0/0 | rc 0; 2 |
| pilot/false-resolve-post | 1/2 | 0/0 | rc 0; 2 |
| pilot/false-response-post | 0/1 | 0/0 | rc 0; 1 |
| pilot/missing-name-long | 62/62 | 0/0 | rc 0; 62 |
| pilot/missing-context-short | 94/94 | 0/0 | rc 0; 94 |
| pilot/fixture-callers | No nonempty JSON | — | rc 1;  |
| pilot/general-resolve | No nonempty JSON | — | timeout 90 s; 112 |
| pilot/general-response | No nonempty JSON | — | timeout 90 s; 201 |
| pilot/affected-caller-requirements | 6/12 | 0/0 | rc 0; 12 |
| pilot/ordinary-callers | No nonempty JSON | — | timeout 90 s; 66 |
| pilot/target-helper-independent | No nonempty JSON | — | timeout 90 s; 691 |

Completed means rc0/no timeout plus an exact nonempty schedule, unique goal/behavior and function/property identities, and strict boolean passed iff verdict valid. Full seven-column CSV preserves literal recognized behavior-list continuation newlines and duplicate rows. The four actual goal-set overlaps are recorded, not summed. Selected long-name 62/62 and short-message 94/94 have zero RTE exports and do not close global safety. Announced goals without JSON are not a whole-function inventory. The target/helper group is independent multi-function WP, not a saved-Eva proof.

Fixture caller WP fails before scheduling with `Validity of unsized-array not implemented yet` and `Undefined array-size (__anonstruct_ChunkDesc_3[])`. Response initialization exporter `unbound variable in of_term` errors remain diagnostic. Helper scopes retain original C/H/loop clauses and all library/callee/model limitations. Encoder invariant/variant goals remain open despite its RTE rows passing. Delete remains modular on incomplete unregister.

Affected caller requirements export 6/12, all from getHostByName; both llmnrResolve requirements are unproved (0/2). No udpInvokeRxCallback or named Response cut is exported. Zero named cuts are not dynamic-callback/API closure. General ordinary caller proofs remain incomplete.

## Finite Eva / From and formal controls

The candidate long-name requirements, frame and error post are Valid, but its result From is Unknown: computed dependency is indirect name bytes, while the declared clause has direct bytes and indirect pointer. No dependency refinement was applied. Short/partial candidate requirements and frames are Valid. Wrapped-offset accessor preconditions are Invalid or unreachable, so a surviving Valid frame does not make that context positive. A/AAAA state assertions and broader cache/output/name recursion contexts retain Unknown rows. The original creation-error assertion is Valid with Unknown encoder/register rows.

| Candidate context | Valid target From | Valid helper From | Valid target frame | Nonvalid / Dead rows |
|---|---:|---:|---:|---:|
| pilot/eva-early-resolveLong | 0 | 0 | 1 | 1 / 825 |
| pilot/eva-early-resolveEmpty | 0 | 1 | 0 | 0 / 801 |
| pilot/eva-early-resolveResolved | 0 | 22 | 0 | 44 / 489 |
| pilot/eva-early-resolveOutputAlias | 0 | 22 | 0 | 44 / 487 |
| pilot/eva-early-responseShort | 0 | 1 | 1 | 2 / 808 |
| pilot/eva-early-responsePartial | 0 | 1 | 1 | 2 / 803 |
| pilot/eva-early-responseUnderflow | 0 | 1 | 1 | 4 / 809 |
| pilot/eva-early-responseA | 0 | 6 | 0 | 13 / 551 |
| pilot/eva-early-responseAAAA | 0 | 6 | 0 | 13 / 548 |
| pilot/eva-early-ordinaryHost | 0 | 0 | 1 | 1 / 824 |
| pilot/eva-early-ordinaryCallback | 0 | 2 | 1 | 2 / 770 |

These are finite surviving paths, not aggregate positive caller/helper validation. All 55 complete context/property records remain in the result and validator output. Unknown/Invalid/Dead/pruned/library-specification paths remain nonpositive.

False Resolve post: 1/2, with only the legitimate error post passing. False Response: 0/1. Both finite Eva false posts are Invalid or unreachable. Missing-name 62/62 and missing-context 94/94 are insensitive selected zero-RTE diagnostics. Retained valid_read_string masks the sparse-name removal; missing-context Eva reaches Invalid initialization and Unknown guards. No successful missing-requirement proof is claimed.

## Native behavior and controls

Both original and candidate pass plain/sanitized runs with 242 finite cases per run: EARLY=24, CACHE=16, CREATE=5, REJECT=126, ANSWER=64, CALLER=2, READONLY=2, ALIAS=3. Observer totals per run are ALLOC=2, FREE=2, UDP=2, UNREGISTER=70, CLOCK=72, LOCK=25, UNLOCK=25, IDENTIFIER_CALLS=6. This is four executions of a finite matrix, not 968 independent proof obligations.

Actual IPv4/IPv6 paths cover TTL wrap/cap boundaries, first-match rejection, malformed/truncated records, cache/registration/full-table/zero-source-send failures, read-only storage, self-output and slot-name aliasing. Two ordinary caller fixtures execute actual getHostByName and udpInvokeRxCallback. Eight observers delegate real helper bodies unchanged; unregister observes initialized fixture state/TTL before delegation. Four excluded functions—ipSendDatagram and the three nonselected resolvers—are abort-only, absent as actual linked bodies, and have direct controls. No successful network provider or delivery is claimed.

Both isolated 32 MiB address-space children retained 19,682 actual UDP allocations before two Resolve OOM-prefix and cleanup observations. This count is environment-specific; a fresh replay may differ. It is not an allocator/resource theorem.

Each original/candidate view has 13 abort controls:

1. NULL name: UBSan null argument.
2. NULL interface: UBSan member access.
3. Unterminated string: ASan read 65 at the end of a 64-byte allocation.
4. NULL resolved output: UBSan store.
5. Response NULL interface: UBSan member access.
6. NULL buffer: UBSan member access.
7. Claimed header in a one-byte allocation: ASan qr read of one byte at base+2, one byte beyond the allocation end.
8. Direct encoder source/destination overlap: ASan stack write overflow, not an assertion witness.
9. Output-over-interface cast: context becomes 0x4; actual later unlock rereads a misaligned NetContext.
10. Direct ipSendDatagram exclusion abort.
11. Direct mdnsClientResolve exclusion abort.
12. Direct nbnsResolve exclusion abort.
13. Direct dnsResolve exclusion abort.

Controls 1/3/5/6 violate candidate requirements. Controls 2/4/7/9 can satisfy minimal global entry requirements but lie outside selected early guarantees and expose the unresolved later domain. Control 8 violates encoder separation and bypasses targets; controls 10–13 also bypass targets. No external reachability claim follows. Packed packet overlays and output/interface casts are captured compiler/ABI observations, not portable effective-type/provenance theorems. Exact raw categories/hashes qualify the frozen native binding text. Strict diagnostics permit only socket_misc sign-compare; no format-warning exception.

## Provenance and replay

The fresh baseline is a 15-second diagnostic attempt. Root approved the exact initial map before pilot01; native01 started only after formal capture closed. Approved assets and all earlier seals remain unchanged. No refinement or substantive limit increase occurred.

Captures include all 751 installed share files, eight resolved executables, project/dependency/config/task/generated-view inputs and path inventories. Native actual GCC-M headers are captured before execution and rechecked afterward; this is not exhaustive SDK/loaded-library/plugin/compiler-subprogram capture. Formal local libc models and native system libc remain explicit assumptions. Typed packed/IpAddr-union, recursion, initialization and unsupported-RTE limitations remain unresolved.

Actual baseline argv includes generated callee-contracts.c declarations. The chosen Resolve frontend omits that unit and two strategy units; actual net_mem/net_misc bodies and original headers replace Free/GetLength/SetLength/GenerateRand generated declarations. Original helper assumptions remain. Both target omission inventories and 18 normalized declaration/definition boundaries are recorded. No inline path or silent helper specification removal. Historical worker SNTP/NTP header annotation differences remain captured.

The first read-only preparation audit failed only on GCC macro parameter-space normalization. It ran no proofs/native programs. Its closed manifest binds the old producer path to the exact saved audit_preparation01.py snapshot; preparation-audit-lineage.json preserves the complete correction. It is not claimed to match the current producer path. The corrected audit has a separate fresh stable capture.

The read-only validator uses explicit phase paths, exact argv/goal/source/header/config/provider/model identities and genuine fresh solver/export variance. It never substitutes historical outputs. Only complete generated-header include-path lines and complete Why3 provider-path assignments are narrowly normalized, with raw hashes, provider-file hashes and all other bytes retained. Tests/history/seal are separate. From an equivalent CycloneTCP root:

```sh
python3 ../tmp/llmnr-resolve-response/baseline-assets/verify_parallel_model_freeze_v3.py --out proof/frama-c/codebase/out-UNIQUE-baseline-all-models -- python3 ../tmp/llmnr-resolve-response/baseline-assets/run_baseline.py --out proof/frama-c/codebase/out-UNIQUE-baseline
python3 ../tmp/llmnr-resolve-response/candidate01-assets/replay.py --run proof/frama-c/codebase/out-UNIQUE-baseline --out proof/frama-c/codebase/out-UNIQUE-pilot --assets ../tmp/llmnr-resolve-response/candidate01-assets
python3 ../tmp/llmnr-resolve-response/native01-assets/replay_native.py --run proof/frama-c/codebase/out-UNIQUE-baseline --formal proof/frama-c/codebase/out-UNIQUE-pilot --out proof/frama-c/codebase/out-UNIQUE-native --assets ../tmp/llmnr-resolve-response/native01-assets
python3 ../tmp/llmnr-resolve-response/launch_validation.py --baseline proof/frama-c/codebase/out-UNIQUE-baseline --phase pilot=proof/frama-c/codebase/out-UNIQUE-pilot --native proof/frama-c/codebase/out-UNIQUE-native --native-view-phase pilot --out proof/frama-c/codebase/out-UNIQUE-validation --capture-out proof/frama-c/codebase/out-UNIQUE-validation-freeze
```

An alternate baseline can pass `--baseline-selection` to the formal replay. Run each retained phase once. Detailed scope: `tmp/llmnr-resolve-response/FINAL_SCOPE.md`.

Result SHA256: `a87de3730b020149be84670a1ae078a759bbc45bd243ed51b771a562170c897a`.
Patch SHA256: `e9811f5683e7536c366a895db228c51af2b7bead87a81be58ce9f2ad0289494d`.
Validator SHA256: `aa29b63a6fc7bc29329fbb4a2832b057fa0097d9256da5e285cad0422e16e59c`.
Assets: 70; reports: 23; input manifests: 7; raw files: 1704.
Verified 59070 prior hashes and 9727 current inputs, plus the explicit historical producer binding. Policy 31/31 and feature 15/15 passed after captures closed.

Reviewed/accepted/certified=false. Coordinator alone integrates or assigns another lease.
