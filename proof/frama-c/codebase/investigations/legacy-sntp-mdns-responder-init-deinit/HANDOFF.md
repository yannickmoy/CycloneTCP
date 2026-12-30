# mDNS responder Init/Deinit handoff

**Investigated; reviewed=false, accepted=false, certified=false.**

Targets: `mdns/mdns_responder.c:mdnsResponderInit:1` and `mdnsResponderDeinit:1`. One approved fixed candidate03 substantive sequence, no annotation refinement/retry. Candidate01/02 preparation, parser failure and exact dependency/annotation clause corrections remain separate. Native01 stopped before fixtures on a sanitizer symbol-version check; the mapped binding-only native02 correction remains separately qualified.

## Final source-bound scope

# Final functional scope

reviewed=false, accepted=false, certified=false. This is a bounded functional return/initialization/memory/frame/dependency/call-contract investigation of mdnsResponderInit and mdnsResponderDeinit. No production executable, public header, helper specification, installed model, or enabled feature was changed. No random/cryptographic/authenticity/network-delivery claim. netGenerateRandRange is an unselected source-binding dependency only.

## Exact source and domains

The candidate is a C-only body-contract diagnostic. The public responder header is included before the complete NetInterface/NetContext definitions and remains byte-identical; this is not matched public C/H API closure. Original terminates-false/exits-true scope is retained. The actual measured noRTOS target preprocessing eliminates TRACE_INFO, which syntactically precedes Init's NULL checks; absent trace macros are not explicit zero definitions. Debug/RTOS/unmeasured configurations remain outside this result.

NULL context/settings Init exits preserve unrelated unread storage. With both pointers present, only readable initialized settings.interface is needed before NULL-interface rejection. The successful candidate requires whole writable context for the actual clear, just the reached initialized settings fields, readable initialized interface.netContext, the original lock API's readable NetContext domain, and writable attachment. Context is individually separated from the reached settings fields, interface.netContext and attachment; no mutual separation among the other inputs or whole NetContext separation is imposed. These are explicit narrower successful domains, not conclusions about original arbitrary aliases.

Init caches interface, clears context, rereads settings/interface and copies fields, locks, attaches via the cached interface, rereads netContext for unlock and returns. Deinit locks, detaches even an attachment pointing elsewhere, rereads netContext for unlock and then clears context. Its candidate separates context from the attachment field; it does not require the old attachment to equal context. Deinit has no message free. Byte-zero posts do not fabricate typed pointer initialization or ownership/lifetime guarantees.

Candidate01 and header01 are preserved. Candidate02 adds direct context to Init's grouped From because the attachment stores that pointer. Its preflight01 failed on multiple assertions in one ACSL comment after49 successful zero-goal diagnostics; all source and merge diagnostics remain. Candidate03 splits only those assertion comments and aligns target C termination/exit clauses with unchanged H. Requirements, behavior/From/post clauses otherwise remain unchanged. Termination was already effectively false under the earlier merge; dropping explicit exits-false weakens that earlier draft guarantee. These were preparation corrections, not successful proof refinements. Candidate03's separate preflight02 passed52 zero-goal diagnostics; the preparation audit passed12 compile-only commands and audited11 normalized boundaries. None is a proof certificate.

## Formal outcomes and limits

The approved pilot completed52 diagnostics,35 finite Eva runs and27 WP invocations. There are24 completed nonempty WP exports, two empty mutex exports and one general-Init90-second timeout without JSON (42 announced goals, not an inventory). All actual argv and full seven-field CSV properties remain preserved, including recognized continuation newlines and duplicates. No substantive refinement/retry or limit increase occurred.

Independent Init is125/136 with31/37 exported RTE; independent Deinit32/38 with10/11 RTE. Selected absent behaviors are26/26 and8/8; Init no-interface26/26; selected present behaviors36/40 and8/12. Those selected behavior exports have zero RTE and do not close full runtime obligations. The independent multi-function group is165/184 with43/50 RTE; it is not saved-Eva proof, helper closure or a disjoint goal partition. Actual overlapping goal identities are recorded rather than summed.

Actual lock/unlock each export4/5 (RTE1/1), with the no-write frame unresolved because the actual empty mutex bodies have no explicit contracts. Their empty independent schedules are nonpositive. DefaultSettings16/16 (4/4RTE), Start36/36 (8/8), Stop36/36 (8/8), GetState18/18 (9/9) remain separate actual-body scopes. Existing libc memset specifications and inherited helper assumptions remain explicit. Init retains initialization, pointer-value, memset validity, selected post and frame gaps; Deinit retains pointer-value, memset validity, byte posts/frame gaps. Unsupported alignment/function-pointer checks and Typed strengthening/degeneration warnings remain visible. No initialization bridge is supplied.

The original general Deinit export is6/16 (4/11RTE), distinct from the narrower candidate. No production Init/Deinit calls were found in captured C/H outside definitions/declarations. Finite constructed callers export54/66; the real-body constructed DefaultSettings→Init→Start/GetState/Stop→Deinit requirements export27/27 and its full sequence33/36, all with zero RTE. Earlier callee assumptions and C-only merged contract limitations remain; these are not ordinary repository callers or a public API theorem.

The false-Init selected schedule is1/2 and false-Deinit0/1, retaining the actual false-post rows and separate Eva rejection. Removing settings initialization yields124/136 (30/37RTE), compared with125/136 (31/37). Removing Deinit netContext initialization yields31/38 (9/11), compared with32/38 (10/11). Removing Init separation yields120/136. Removing Deinit separation yields the same32/38 and is an insensitive formal control; no stronger conclusion is inferred from it.

Finite scoped sparse Init has a Valid frame and return From, but both context-byte and attachment grouped From clauses remain Unknown: raw dependencies include indirect settings.interface and direct copied values/context. The preparation direct-context correction did not resolve this. Sparse Deinit has a finite Valid frame and two Valid From clauses. All finite contexts retain actual Unknown/Invalid/Dead/pruned/library-specification outcomes; helper From rows stay separate. Raw Valid clauses can be inactive (for example present posts in absent-input runs); source-behavior/activity/reached/precondition qualifications are recorded separately and raw status counts are not all positive path evidence. Original overlapping settings/context reaches Invalid memory access after clear. Scoped separation rejection is not positive alias validation. The complete reader will retain every raw row and computed dependency block.

## Native and provenance

Native01 closed unchanged after63 successful compiler/dependency/link/symbol commands, before any fixture execution. All ten strict checks and20 object builds passed with no diagnostic exception. The first sanitized-original linked binary exposed unversioned malloc/free/memset references plus __asan_init; the initial driver wrongly demanded GLIBC-version suffixes. Its exact assertion failure, symbol maps,221 raw files and full input capture remain. No69-case or11-abort prediction became an observation in native01.

A separately mapped native02 driver changes only this binding check and emitted qualification: sanitized references must be unversioned with __asan_init; plain binaries must separately exhibit versioned references if reached. Fixture/source/header/helper/build flags/99-command plan are unchanged except output path. Symbol names and link flags are linkage evidence, not a general libc/runtime identity theorem. Native02 completed its exact99-command plan and closed unchanged. Ten strict checks and20 object builds had no diagnostic exceptions. All four original/scoped plain/sanitized case0 runs report69 scenarios:54 matrix,6 early,3 Deinit,2 readonly,1 pending-holder,1 API,1 direct empty-mutex and1 direct memory-observer control. Each reports121 lock/unlock,122 acquire/release,118 clears,1 direct-control allocation/free and0 callback invocations. These are finite actual-body observations, not a universal byte/frame/ownership theorem. The actual plain binaries now show versioned GLIBC references; sanitized binaries show the separately checked unversioned references. Source/preprocessing/symbol binding and actual-M capture are retained, not an exhaustive runtime identity claim.

Each sanitized view reached11 abort controls. Mode1 is ASan heap-buffer-overflow READ8 from the start of a one-byte allocation, straddling its end by7 bytes. Mode2 is a WRITE-caused SEGV in the observed libc memset path on readonly context; no byte width is reported. Modes3/5 are NULL NetContext member formation in netLock, mode4 NULL interface detachment, mode6 erased overlapping settings.interface, mode7 erased overlapping interface.netContext, and mode8 attachment store followed by a confirmed NULL netUnlock reread. The union/slab overlap modes are outside candidate separation, with captured compiler/ABI/effective-type/provenance/lifetime qualification. Modes9/10 are reached deliberately false assertions after real return/clear, not sanitizer witnesses. Mode11 is direct fixture callback abort; copying its pointer in the target is not callback invocation coverage.

Readonly and pending-holder checks retain exact storage extents and actual delegates. The pending fields hold real allocated NetBuffer/header storage that the fixture observes and frees after Deinit; this does not establish a general packet ownership/leak theorem. Native poisoned unused bytes do not replace formal uninitialized-storage evidence. Native matrices are broader finite original/candidate observations, not universal confirmation of the candidate's separated domain. No production backend was replaced with a successful provider; four actual production helper delegates and three libc/sanitizer library references remain separately qualified.

Actual GCC-M discovery binds every generated target C/H/fixture path before formal syntax/preprocessing/analysis, independently from prepared-view discovery. Native independently reenumerates ten actual source/fixture dependency sets before/after. Full source/config/helper/task/model/tool captures include all751 installed share files and eight resolved executable files, plus path reenumeration. This is actual-M system-header capture, not exhaustive SDK/loaded libraries/plugins/compiler subprograms. Prior seals and historical producer-version bindings remain unchanged. The final read-only validator, expectation generator and publication tools require coordinator review before execution.

## Exact independent, helper and caller WP schedules

| Stage | Passed / exported | RTE passed / exported | Process / announced |
|---|---:|---:|---|
| pilot/independent-mdnsResponderInit | 125/136 | 31/37 | rc 0; 136 |
| pilot/selected-absent-mdnsResponderInit | 26/26 | 0/0 | rc 0; 26 |
| pilot/selected-present-mdnsResponderInit | 36/40 | 0/0 | rc 0; 40 |
| pilot/independent-mdnsResponderDeinit | 32/38 | 10/11 | rc 0; 38 |
| pilot/selected-absent-mdnsResponderDeinit | 8/8 | 0/0 | rc 0; 8 |
| pilot/selected-present-mdnsResponderDeinit | 8/12 | 0/0 | rc 0; 12 |
| pilot/selected-no-interface | 26/26 | 0/0 | rc 0; 26 |
| pilot/helper-netLock | 4/5 | 1/1 | rc 0; 5 |
| pilot/helper-netUnlock | 4/5 | 1/1 | rc 0; 5 |
| pilot/helper-osAcquireMutex | No nonempty JSON | — | rc 0;  |
| pilot/helper-osReleaseMutex | No nonempty JSON | — | rc 0;  |
| pilot/helper-mdnsResponderGetDefaultSettings | 16/16 | 4/4 | rc 0; 16 |
| pilot/helper-mdnsResponderStart | 36/36 | 8/8 | rc 0; 36 |
| pilot/helper-mdnsResponderStop | 36/36 | 8/8 | rc 0; 36 |
| pilot/helper-mdnsResponderGetState | 18/18 | 9/9 | rc 0; 18 |
| pilot/false-init | 1/2 | 0/0 | rc 0; 2 |
| pilot/false-deinit | 0/1 | 0/0 | rc 0; 1 |
| pilot/missing-settings-init | 124/136 | 30/37 | rc 0; 136 |
| pilot/missing-netctx-init | 31/38 | 9/11 | rc 0; 38 |
| pilot/missing-init-separation | 120/136 | 31/37 | rc 0; 136 |
| pilot/missing-deinit-separation | 32/38 | 10/11 | rc 0; 38 |
| pilot/general-mdnsResponderInit | No nonempty JSON | — | timeout 90 s; 42 |
| pilot/general-mdnsResponderDeinit | 6/16 | 4/11 | rc 0; 16 |
| pilot/fixture-callers | 54/66 | 0/0 | rc 0; 66 |
| pilot/constructed-api-requirements | 27/27 | 0/0 | rc 0; 27 |
| pilot/constructed-api-sequence | 33/36 | 0/0 | rc 0; 36 |
| pilot/target-helper-independent | 165/184 | 43/50 | rc 0; 184 |

Completed means rc0/no timeout/exact nonempty schedule, unique goal/behavior plus function/property and strict boolean passed iff verdict valid. Seven-column CSV preserves literal recognized continuation newlines and duplicate rows. Overlapping goals and independent selected scopes are not summed into a certificate. Announced goals without JSON are not inventories. The combined group is independent multi-function WP, not saved-Eva proof.

## Finite candidate dependency/frame observations

| Context | Raw Valid target From | Raw Valid helper From | Raw Valid target frame | Nonvalid / Dead rows |
|---|---:|---:|---:|---:|
| pilot/eva-scoped-initBothNull | 1 | 0 | 1 | 0 / 107 |
| pilot/eva-scoped-initNullContext | 1 | 0 | 1 | 0 / 107 |
| pilot/eva-scoped-initNullSettings | 1 | 0 | 1 | 0 / 107 |
| pilot/eva-scoped-initNoInterface | 1 | 0 | 1 | 0 / 103 |
| pilot/eva-scoped-initSparse | 1 | 0 | 1 | 2 / 58 |
| pilot/eva-scoped-initReadonly | 1 | 0 | 1 | 2 / 58 |
| pilot/eva-scoped-initDefaults | 1 | 4 | 1 | 2 / 54 |
| pilot/eva-scoped-initOverlappingSettings | 0 | 0 | 0 | 2 / 131 |
| pilot/eva-scoped-deinitNull | 0 | 0 | 1 | 0 / 107 |
| pilot/eva-scoped-deinitSparse | 2 | 0 | 1 | 0 / 88 |
| pilot/eva-scoped-deinitDifferentAttachment | 2 | 0 | 1 | 0 / 88 |
| pilot/eva-scoped-apiSequence | 3 | 11 | 2 | 2 / 0 |

Raw counts can include inactive/unreached behavior clauses; the reader separately records source behavior, fixture guard, reached target and unresolved entry requirements. Target and helper From/frame rows remain distinct and subject to surviving-path, libc/model/helper assumptions and Unknown/Invalid/Dead/pruning. Init grouped From remains unresolved; no sum is a universal dependency proof.

## Portable replay

From an equivalent CycloneTCP root, preserve the complete private assets and prepared annotation views. Use fresh output directories and execute each retained phase once. The required header manifest pins the actual fixture and every discovered dependency before formal preprocessing.

```sh
python3 ../tmp/mdns-responder-init-deinit/baseline-assets/verify_parallel_model_freeze_v3.py --out proof/frama-c/codebase/out-UNIQUE-baseline-all-models -- python3 ../tmp/mdns-responder-init-deinit/baseline-assets/run_baseline.py --out proof/frama-c/codebase/out-UNIQUE-baseline
python3 ../tmp/mdns-responder-init-deinit/capture_native_headers02.py --run proof/frama-c/codebase/out-UNIQUE-baseline --formal-assets ../tmp/mdns-responder-init-deinit/candidate03-assets --views ../tmp/mdns-responder-init-deinit/preparation03-views --out proof/frama-c/codebase/out-UNIQUE-native-headers
python3 ../tmp/mdns-responder-init-deinit/candidate03-assets/replay.py --run proof/frama-c/codebase/out-UNIQUE-baseline --out proof/frama-c/codebase/out-UNIQUE-pilot --assets ../tmp/mdns-responder-init-deinit/candidate03-assets --native-assets ../tmp/mdns-responder-init-deinit/native01-assets --native-header-manifest proof/frama-c/codebase/out-UNIQUE-native-headers/header-dependencies-before.json
python3 ../tmp/mdns-responder-init-deinit/native02-driver/replay_native.py --run proof/frama-c/codebase/out-UNIQUE-baseline --formal proof/frama-c/codebase/out-UNIQUE-pilot --out proof/frama-c/codebase/out-UNIQUE-native --assets ../tmp/mdns-responder-init-deinit/native01-assets
python3 ../tmp/mdns-responder-init-deinit/launch_validation.py --baseline proof/frama-c/codebase/out-UNIQUE-baseline --phase pilot=proof/frama-c/codebase/out-UNIQUE-pilot --native proof/frama-c/codebase/out-UNIQUE-native --native-view-phase pilot --out proof/frama-c/codebase/out-UNIQUE-validation --capture-out proof/frama-c/codebase/out-UNIQUE-validation-freeze
```

An alternate selection can be supplied through the formal driver `--baseline-selection`. Read-only fresh validation permits genuine solver/export variance while checking exact source/config/provider/model/header/argv and exported goal identities. History verification, policy tests and sealing remain separate.

Result SHA256: `1817f0ef85647783dd05d7bd03dc0a13f79451915cf696fbae9f8db6949a45ac`.
Patch SHA256: `b0ea75d6f6057e9366bba14cfae3cfedc5dcfe615086e1293a64465adc17c35b`.
Validator SHA256: `b8a754a51cdc209a4f8c2a60c08588853843ecb3a2f174bcbaa7734f2d542ec9`.
Assets: 124; reports: 24; input manifests: 11; raw files: 1754.
Verified 65260 prior hashes and 9317 current inputs, with exact inherited historical-version binding and preserved prior seals. Policy31/31 and feature15/15 passed after substantive captures closed.

Coordinator alone reviews, integrates or assigns another lease.
