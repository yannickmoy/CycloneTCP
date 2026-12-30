# mDNS Announcement/Goodbye handoff

**Investigated; reviewed=false, accepted=false, certified=false.**

# Announcement/Goodbye bounded investigation

Targets: mdns/mdns_responder_misc.c:mdnsResponderSendAnnouncement:1 and mdnsResponderSendGoodbye:1. Functional return, packet formatting, memory/frame/call contracts only. Reviewed, accepted and certified remain false. No executable production, helper specification, installed-model or feature changes are proposed.

Both actual targets call mdnsCreateMessage(TRUE) before reading context. The actual helper may fail allocation or clean up a successful allocation after netBufferAt failure. An unused or NULL context is therefore a legitimate creation-error path, not an unconditional NULL-safe call. The candidate adds no global context validity, whole-object initialization or allocation-success requirement. No native allocator-success/failure substitute or formal initialization bridge is used.

After creation succeeds, the exact generator order is IPv4 A, IPv4 PTR, IPv6 AAAA and IPv6 PTR, each breaking at its first nonzero return. Send runs only after all four succeed. The entered block is followed by one actual outer Delete call. Announcement passes cacheFlush TRUE and MDNS_DEFAULT_RR_TTL; Goodbye passes TRUE and zero, independently of context.ttl. Each generator rereads live valid flags and uses corresponding rdata/reverse/hostname fields only when reached. An all-inactive context avoids the names, payload fields and address counters but still creates, sends and deletes a real message.

The C-only candidate gives an unrestricted return-set diagnostic: NO_ERROR, ERROR_FAILURE, ERROR_OUT_OF_RESOURCES, ERROR_OUT_OF_MEMORY or ERROR_MESSAGE_TOO_LONG. Its separately named no_records behavior requires only readable/initialized valid flags under the all-inactive assumptions and excludes the formatter MESSAGE_TOO_LONG result. It has no frame, completeness or general memory-safety claim. The actual successful-path interface/allocator/helper cuts remain open. The missing-valid-init view removes only that behavior's initialization clauses; false views add false posts. Global requirements and the public H remain unchanged. Parsed declaration/definition merges and ordinary caller cuts must be checked; C-only evidence does not establish a matched public API contract.

No new helper return-set guarantee is imported. The actual Create, all four generators/formatters, Send, Delete, buffer allocation/SetLength/free, name encoder/parser/duplicate checker, endian/string and UDP bodies retain their captured C/H/loop clauses. Existing general contracts are assumptions at modular call sites until independently checked; prior scoped helper results are historical context only. Independent targets, selected posts/behavior, each helper, actual callers, finite Eva/From and controls stay distinct. Missing/empty/timeout output is diagnostic. No full-inventory or aggregate-certificate claim is made.

Actual mdnsSendMessage converts all four header counts in place, calls netBufferSetLength, and returns that saved status. On SetLength success, it calls dnsDumpMessage before IPv4 then IPv6 multicast UDP calls. Both UDP results are ignored. It rereads interface->netContext for each call and uses the constant MDNS port for multicast. NO_ERROR is not a delivery or successful-source-selection claim. Packet and message extent, partial writes, ownership and later rereads retain actual source order. No arbitrary callback, lifetime, separation, pointer provenance or frame preservation is inferred.

Actual ordinary callers in this snapshot are Tick for Announcement and SetHostname for Goodbye. The root preparation note mentioning Stop as a Goodbye caller is corrected: the captured Stop body only logs/locks, writes running/state, and unlocks. Direct fixture target/helper cases are not native ordinary caller coverage. Tick's ignored send result and later counter/timing writes, and SetHostname's old-name/link guards plus later strcpy/probing/unlock remain separate actual-caller obligations.

Measured original profile: noRTOS, IPv4/IPv6 and additional records enabled, DNS-SD disabled; native Linux/FreeBSD macros undefined. Trace macros are recorded exactly; absence is not an explicit zero definition. No alternative profile is proposed. Full project/sibling source and consumed annotation/model headers, all 751 installed share files and resolved executables are frozen. Native actual GCC-M dependencies are captured before syntax/proof/program execution and again afterward; this is not exhaustive SDK, compiler-subprogram, loaded-library or runtime capture.

The native fixture uses six cross-translation-unit delegating observers: Create, Send, Delete, SetLength, Free and UDP; all call exact actual bodies and have 12 real/wrap compile-time type assertions plus one for the abort-only IP wrapper. Same-TU generators and formatters are not claimed as wrapped. An independent bounded byte oracle checks generated record order, owner/RDATA bytes, TTL, cache flush, host-count to network-count conversion and cleanup before free. The matrix covers all 16 valid-flag masks, three bounded names and two targets; inactive contexts leave unused hostname bytes poisoned. Two readonly contexts and actual inactive/capacity helper cases are separate. Each of the four completed original/candidate plain/sanitized runs reported 96 matrix, two readonly, four inactive-helper and 20 capacity cases: 122 scenarios. The active observer sequence occurred 98 times, with Create/Send/Delete/Free/SetLength counters 98, UDP 196 and records 400. The 400 records are 384 across the 96 matrix scenarios plus 16 from the two readonly scenarios. Counters cover intercepted cross-TU calls only: internal net_mem SetLength and common Create-to-Delete cleanup calls are unobserved. Byte comparisons, casts and sanitizer widths remain captured compiler/ABI observations, not portable provenance/effective-type theorems.

Capacity-helper fixtures use actual Create and actual formatters with controlled message.length and zero Answer count. They separately test first bounds rejection, name-written/header-not-written rejection and PTR header-prefix-written/RDATA-rejection. They are direct helper contexts, not fabricated reachable first-error target paths. The ordinary bounded-name target matrix is not forced into an error by mutating a provider. Native callback mutation is not introduced. Context lifetime violations, undersized storage and NULL paths after actual successful Create are negative controls outside the candidate's successful memory domain.

Plain child modes 100 and 101 impose an explicit 32 MiB address-space cap, retain actual allocated messages until actual Create fails, then call the respective target with NULL context and finally release retained resources. All four completed plain children retained 18,463 messages and then observed ERROR_OUT_OF_RESOURCES from the respective actual target with NULL context; no Send/Delete/free/SetLength/UDP was reached inside that failed target call. The exact constant is OUT_OF_RESOURCES, not a relabeled generic allocation error. Count and continued failure in this environment are finite observations, not resource guarantees. Native normal paths intentionally use actual unavailable source addresses: UDP errors are observed, not manufactured, while the public target returns actual SetLength success. The direct and reached IP exclusions abort and have separate controls. NetBufferAt creation failure has no asserted reachable native fixture and remains unresolved.

The fixed sequence executed once: original 15-second diagnostic baseline, original-fixture dependency/strict/zero-goal preparation, 96-command formal pilot, corrected-fixture dependency 84/strict 42, and 295-command native02. All 751-share/source/tool/current input captures closed stable. The original native01 program never executed. Formal retained that original fixture only in GCC syntax/header commands; it was not a WP/Eva translation unit. Native02 differs by exactly three observer substitutions: save allocation address as uintptr_t immediately after successful Create, and compare that saved integer with the pre-Free integer snapshot after cleanup. All live-pointer assertions and executable production/helper/driver bytes remain unchanged; no formal retry or contract refinement occurred.

Formal results remain incomplete. Both candidate independent targets exported 3/14 with 1/10 RTE; each selected no_records schedule 0/1 and selected result posts 0/2. Original targets each 3/12 with 1/10 RTE. Each false-post schedule 0/3 and each missing-valid-init selected schedule 0/1 with zero RTE. Fixture target callers 2/16 and actual Tick/SetHostname requirements 0/17 have zero RTE. The final fixture-helper stage failed rc1 with no scheduled goals or completed JSON: WP Undefined array-size(uint8[]), not a provider proof. In all, 25 nonempty rc0 WP exports, eight 90-second missing exports, one zero-schedule model failure, 28 rc0 Eva contexts and 34 preparation diagnostics are retained separately. Send, four formatters, mdnsEncodeName, duplicate checking and UDP timed out; no announced count replaces missing JSON. Each generator 6/12 (4/9 RTE) and dnsEncodeName 79/83 (37/37 RTE) still leave helper obligations open. There is no complete target, helper-chain, memory/frame, caller or public API certificate.

The sparse inactive Eva contexts preserve only reached address-state fields. The original IPv4 source selector's whole-entry initialization requirement is Invalid and prunes the subsequent path; netBufferAt/GetLength/SetLength and library/model dependencies also remain Unknown. Raw Valid result_set/no_formatter_error after that pruning does not establish a successful surviving target path. Both named false-post alarm rows are Invalid or unreachable with an explicit pending Unreachable target exit. The reader binds the exact negative_post property/source hash/line, retains those alarms and unresolved helper requirements, and classifies them as ineffective negative controls. Missing initialization selected schedules can be insensitive because the inactive assumptions or earlier helper/model failure masks the omitted requirement. No unused initialization was added to force closure.

All 22 native controls aborted with exact distinct categories. Mode 1 is a UBSan NULL MdnsResponderContext member access after actual Create; mode 3 is a NULL NetInterface member access in actual mdnsSendMessage at mdns_common.c583. Neither reports an access width. Mode 2 is an ASan READ 4 at offset 104, 103 bytes after a one-byte allocation; all four read bytes are outside that object. Mode 11 is an explicit off-lifetime ASan READ 4 at offset 104 of a freed 560-byte context. Both accesses are in actual GenerateIpv4AddrRecords at original line 1591/candidate line 1627; these annotation-only line shifts are recorded. Modes 4/5 reach/directly invoke the sole abort-only IP backend, while modes 6–10 are reached false assertions about ignored UDP errors, both TTL policies, mandatory allocation and direct-helper capacity rejection. These are finite captured compiler/ABI controls, not admitted-domain safety or ordinary caller reachability claims. No new production bug or network-delivery claim is inferred from invalid-storage/lifetime fixtures.

The unexecuted draft header prose syntax error, temporary unconsumed lineage-map expansion/restoration, read-only closed-map outer-wrapper schema error and unexecuted final-reader syntax typo are preserved with exact versions/diagnostics. They changed no consumed source/fixture/driver/model input; final readers are separately reviewed and captured. The literal seven-field TSV reader retains physical bytes, behavior continuations and duplicate multiplicity. Completed WP requires rc0/no timeout/exact nonempty schedule; failed or interrupted exports preserve raw bytes/parse diagnostics and do not enter proof counts. Every earlier seal remains immutable.

## Exact independent, selected, helper, caller and control WP schedules

| Stage | Passed / exported | RTE passed / exported | Process / announced |
|---|---:|---:|---|
| pilot/independent-mdnsResponderSendAnnouncement | 3/14 | 1/10 | rc 0; 14 |
| pilot/selected-no-records-mdnsResponderSendAnnouncement | 0/1 | 0/0 | rc 0; 1 |
| pilot/selected-result-mdnsResponderSendAnnouncement | 0/2 | 0/0 | rc 0; 2 |
| pilot/independent-mdnsResponderSendGoodbye | 3/14 | 1/10 | rc 0; 14 |
| pilot/selected-no-records-mdnsResponderSendGoodbye | 0/1 | 0/0 | rc 0; 1 |
| pilot/selected-result-mdnsResponderSendGoodbye | 0/2 | 0/0 | rc 0; 2 |
| pilot/helper-mdnsCreateMessage | 23/85 | 21/77 | rc 0; 85 |
| pilot/helper-mdnsDeleteMessage | 4/14 | 2/8 | rc 0; 14 |
| pilot/helper-mdnsSendMessage | No nonempty JSON | — | timeout 90s; 75 |
| pilot/helper-udpAllocBuffer | 4/7 | 2/5 | rc 0; 7 |
| pilot/helper-netBufferAlloc | 22/35 | 17/25 | rc 0; 35 |
| pilot/helper-netBufferSetLength | 110/127 | 62/73 | rc 0; 127 |
| pilot/helper-netBufferFree | 9/11 | 0/0 | rc 0; 11 |
| pilot/helper-mdnsResponderGenerateIpv4AddrRecords | 6/12 | 4/9 | rc 0; 12 |
| pilot/helper-mdnsResponderGenerateIpv4PtrRecords | 6/12 | 4/9 | rc 0; 12 |
| pilot/helper-mdnsResponderGenerateIpv6AddrRecords | 6/12 | 4/9 | rc 0; 12 |
| pilot/helper-mdnsResponderGenerateIpv6PtrRecords | 6/12 | 4/9 | rc 0; 12 |
| pilot/helper-mdnsResponderFormatIpv4AddrRecord | No nonempty JSON | — | timeout 90s; 50 |
| pilot/helper-mdnsResponderFormatIpv4PtrRecord | No nonempty JSON | — | timeout 90s; 50 |
| pilot/helper-mdnsResponderFormatIpv6AddrRecord | No nonempty JSON | — | timeout 90s; 50 |
| pilot/helper-mdnsResponderFormatIpv6PtrRecord | No nonempty JSON | — | timeout 90s; 50 |
| pilot/helper-mdnsEncodeName | No nonempty JSON | — | timeout 90s; 59 |
| pilot/helper-dnsEncodeName | 79/83 | 37/37 | rc 0; 83 |
| pilot/helper-mdnsCheckDuplicateRecord | No nonempty JSON | — | timeout 90s; 102 |
| pilot/helper-udpSendBuffer | No nonempty JSON | — | timeout 90s; 122 |
| pilot/false-announcement | 0/3 | 0/0 | rc 0; 3 |
| pilot/false-goodbye | 0/3 | 0/0 | rc 0; 3 |
| pilot/missing-valid-init-mdnsResponderSendAnnouncement | 0/1 | 0/0 | rc 0; 1 |
| pilot/general-mdnsResponderSendAnnouncement | 3/12 | 1/10 | rc 0; 12 |
| pilot/missing-valid-init-mdnsResponderSendGoodbye | 0/1 | 0/0 | rc 0; 1 |
| pilot/general-mdnsResponderSendGoodbye | 3/12 | 1/10 | rc 0; 12 |
| pilot/fixture-callers | 2/16 | 0/0 | rc 0; 16 |
| pilot/ordinary-caller-requirements | 0/17 | 0/0 | rc 0; 17 |
| pilot/fixture-helper-callers | No nonempty JSON | — | rc 1;  |

Completed means rc0/no timeout/exact nonempty schedule, unique goal/behavior plus function/property and strict boolean passed iff verdict valid. Seven-column TSV reconstructs original bytes exactly, preserving recognized continuation newlines and duplicate rows. Overlapping stages are not aggregated into a certificate. No missing report is replaced by console counts or historical evidence.

## Portable fresh replay

From an equivalent CycloneTCP cwd with the complete private assets. Use fresh outputs and each retained formal/native phase once. Formal retains the original native01 fixture only for GCC syntax/header diagnostics. The corrected native02 program fixture captures an integer address before cleanup, with its own later dependency/strict checks. Neither is a WP/Eva provider, and old native01 program was never executed. Creation failure, normal packet, direct capacity-helper and abort/resource controls remain separate. No helper/caller or prior-result transfer.

```sh
python3 ../tmp/mdns-announcement-goodbye/baseline-assets/verify_parallel_model_freeze_v3.py --out proof/frama-c/codebase/out-UNIQUE-baseline-all-models -- python3 ../tmp/mdns-announcement-goodbye/baseline-assets/run_baseline.py --out proof/frama-c/codebase/out-UNIQUE-baseline
python3 ../tmp/mdns-announcement-goodbye/final-tools01/prepare_views.py --assets ../tmp/mdns-announcement-goodbye/candidate01-assets --out ../tmp/mdns-announcement-goodbye/fresh-views
python3 ../tmp/mdns-announcement-goodbye/capture_native_headers.py --run proof/frama-c/codebase/out-UNIQUE-baseline --views ../tmp/mdns-announcement-goodbye/fresh-views --formal-assets ../tmp/mdns-announcement-goodbye/candidate01-assets --native-assets ../tmp/mdns-announcement-goodbye/native01-assets --native-driver ../tmp/mdns-announcement-goodbye/native01-driver --out proof/frama-c/codebase/out-UNIQUE-formal-native-headers
python3 ../tmp/mdns-announcement-goodbye/audit_native_syntax.py --headers proof/frama-c/codebase/out-UNIQUE-formal-native-headers --assets ../tmp/mdns-announcement-goodbye/native01-driver --out proof/frama-c/codebase/out-UNIQUE-formal-native-strict
python3 ../tmp/mdns-announcement-goodbye/candidate01-assets/replay.py --run proof/frama-c/codebase/out-UNIQUE-baseline --out proof/frama-c/codebase/out-UNIQUE-pilot --assets ../tmp/mdns-announcement-goodbye/candidate01-assets --native-assets ../tmp/mdns-announcement-goodbye/native01-assets --native-header-manifest proof/frama-c/codebase/out-UNIQUE-formal-native-headers/header-dependencies-before.json
python3 ../tmp/mdns-announcement-goodbye/capture_native_headers02.py --run proof/frama-c/codebase/out-UNIQUE-baseline --views proof/frama-c/codebase/out-UNIQUE-pilot/views --formal-assets ../tmp/mdns-announcement-goodbye/candidate01-assets --native-assets ../tmp/mdns-announcement-goodbye/native02-assets --native-driver ../tmp/mdns-announcement-goodbye/native02-driver --out proof/frama-c/codebase/out-UNIQUE-native-headers
python3 ../tmp/mdns-announcement-goodbye/audit_native_syntax.py --headers proof/frama-c/codebase/out-UNIQUE-native-headers --assets ../tmp/mdns-announcement-goodbye/native02-driver --out proof/frama-c/codebase/out-UNIQUE-native-strict
python3 ../tmp/mdns-announcement-goodbye/native02-driver/replay_native.py --run proof/frama-c/codebase/out-UNIQUE-baseline --formal proof/frama-c/codebase/out-UNIQUE-pilot --out proof/frama-c/codebase/out-UNIQUE-native --assets ../tmp/mdns-announcement-goodbye/native02-assets
python3 ../tmp/mdns-announcement-goodbye/final-tools01/launch_validation.py --baseline proof/frama-c/codebase/out-UNIQUE-baseline --phase pilot=proof/frama-c/codebase/out-UNIQUE-pilot --native proof/frama-c/codebase/out-UNIQUE-native --native-view-phase pilot --out proof/frama-c/codebase/out-UNIQUE-validation --capture-out proof/frama-c/codebase/out-UNIQUE-validation-freeze
```

Roots derive from cwd; actual baseline/phase/native/assets/output paths explicit, with formal --baseline-selection available. Formal keeps native01 fixture only in GCC syntax/header commands; native02 corrected fixture is separately discovered/checked before program execution. Neither native fixture is a WP/Eva unit. Old native01 program remains unexecuted. Read-only validator accepts genuine solver/export variance. Regenerating expectations for replay is prohibited; supplied frozen expectations bind identities. History/tests/sealing separate.

The final read-only validator retains actual fresh outcomes, export/status differences, all seven fields and every observed goal overlap. Source/config/model/header/provider/command identity is checked before any positive classification. History/test/seal writes are separate from fresh validation.

Result SHA256: `275cbd8f9ae3e7e8b4135ce4b8539e40bda85ebe9aaf263757e909e1ecf0fcf7`.
Patch SHA256: `202d8d7570d231460c97050d65cddf8eeef1a9f711f9b51a2cb53cbd2e813127`.
Validator SHA256: `3f4c8baa9215bf20e92b5e28f47b477a2e41a14829cf2565fab6a60105674c86`.
Assets 259; report artifacts 40; input manifests 12; raw files 2216.
Verified prior hashes 75017; current input hashes 9861.
Policy31/31 and feature15/15 passed with per-invocation contemporaneous captures for this batch. Older test noncapture qualifications and exact inherited historical-version binding remain unchanged.

Coordinator alone reviews, integrates or assigns another lease.
