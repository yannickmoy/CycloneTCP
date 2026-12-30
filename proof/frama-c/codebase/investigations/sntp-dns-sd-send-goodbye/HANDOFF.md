# DNS-SD SendGoodbye — bounded functional investigation

Target: `dns_sd/dns_sd_responder_misc.c:dnsSdResponderSendGoodbye:1`. Worker self-review only; reviewed/accepted/certified=false. General memory, functional and call-contract closure remains unresolved. There is no network-delivery, authenticity or cryptographic claim.

## Source and candidate scope

Original production executable source is unchanged, with the five previously integrated formatter repairs: target translation-unit SHA256 `9cd13d3b05d34504ab5f3eb811453ac27e7028798cc2b5497ae69605b979e1ae`. The immutable SendProbe snapshot supplies C/H/config sources only; no saved analysis state or previous target proof status is reused. Fresh Goodbye baseline/native/preparation/analysis outputs are separate.

The body reads `service->context` and `context->interface` before actual `mdnsCreateMessage(TRUE)`. The candidate requires readability and initialization of those two pointer-value fields. It intentionally permits a NULL interface value and preserves allocation-failure cases with unused names, metadata and interface pointee. These necessary prefix requirements are insufficient for all allocation-success paths. No full-object initialization, allocator success, lifetime or alias-preservation bridge is assumed.

After creation succeeds, actual enumeration PTR, PTR, SRV and TXT formatters run in that order. All four RR TTLs are zero; SRV/TXT set cache-flush. The first formatter error skips later fields/formatters/send, then actual Delete cleans up. Actual Send returns SetLength status and ignores UDP errors. Candidate return-set postcondition is open. No bounded target assigns/From guarantee or general termination/exit guarantee is supplied; `terminates false` and `exits true` are permissive clauses.

Only the selected C/H function interface is stripped in a disposable original-body view and replaced by an ACSL Importer sidecar. Retained body/loop annotations and original libc/model paths are unchanged. Inline reference and imported effective interfaces match for all759 interfaces/21 units; bare view differs only by target omission. Canonical source/template/site resolution covers20 target/helper/caller identities before analysis. All3372 source inputs and15 helper effective interfaces match the separately sealed Announcement source closure. Its seven incomplete helper attempts are historical references only, not new goals, accepted providers or current target closure. `HELPER_REFERENCES01.json` is a source-preparation comparison, hash-bound before this formal run; it is not an independently captured proof phase.

Private candidate publication records RegisterService and UnregisterService as affected consumers. Root owns central catalog publication/invalidation. The metadata was originally published before the formal run; a later portable publication utility reproduced its bytes under a separate read-only capture, without rewriting that chronology. `REPLAY.md` provides explicit-path recipes and the source package contains a read-only validator for fresh outputs.

## Formal final snapshot results

One fixed15-stage sequence: zero-goal parse, seven finite actual-body Eva/From contexts, three Eva→WP contexts, fresh independent target, two actual callers, and false-return wrapper. Limits are90s wall,1s prover and one prover job. Typed is retained, with existing union/packed/pointer and library/model warnings explicitly open. No substantive refinement or retry was performed: residues concern unresolved upstream interfaces, initialization/pointer obligations and models; narrowing inputs or adding provider assumptions would not establish the requested general function.

Independent Goodbye:12/22, RTE10/19. The result-set postcondition, two pointer-value checks and seven initialization checks time out. UnregisterService:8/31, RTE5/23; the Goodbye service-context-readable call requirement is Valid, but its other three prefix requirements, lock/unlock requirements and remaining memory obligations stay open. These partial rows do not discharge the caller. RegisterService announces103 goals, reaches90s and has no JSON export: incomplete, with no inferred count/status inventory. The false wrapper is2/8, zero RTE; its false assertion and other call obligations remain unproved.

Each combined context is2/2 with zero RTE, consisting only of the permissive termination/exit clauses. This adds no general safety or return-value proof. The six overlapping completed-WP goal-key pairs are retained, never summed. Strict validation checks exact schedules, successful/non-timeout nonempty exports, unique goal/behavior plus function/property identities, passed/Valid consistency and13 literal seven-column CSV exports containing71,570 rows, preserving duplicate multiplicity and recognized physical continuations.

Eva contexts all complete, with selected Goodbye rows:

| Context | Valid | Dead | Invalid or unreachable | Qualification |
|---|---:|---:|---:|---|
| ordinary |26|0|0|Surviving return NO_ERROR or OUT_OF_RESOURCES; helper pointer pruning remains|
| invalidService |19|7|0|Malformed first service name preserves unused later fields; INVALID_NAME or OUT_OF_RESOURCES survives|
| nullInterface |17|9|0|Names intentionally uninitialized; initialization failure precedes interface use; only allocation failure survives|
| initializedNullInterface |21|5|0|Reached SRV invalid access; only allocation failure survives|
| missingContext |3|22|1|Target prefix initialization requirement rejects the context|
| nullService |3|22|1|Target prefix readability requirement rejects the context|
| falseReturn |26|0|0|Exact named assertion alarm below; not a positive functional assertion|

The original local-no-non-escaping string model is an explicit assumption: its non_escaping clauses are removed, strncmp has a length case split and memset declares byte-range initialization. No model edit occurs here and byte initialization is not a Typed pointer-initialization bridge. Unsupported memchr/memcmp/length-sum logic, strncasecmp specification use and Unknown netBufferAt/encoder annotations persist. The ordinary and initialized-NULL contexts reach `mdnsCompareName`'s `domain += n` pointer-creation alarm at mdns_common.c:891. Surviving target returns do not establish all paths. The selected model/profile includes both IP families and actual no-RTOS bodies; absent trace macros are not claimed as explicit zero definitions.

Finite From rows remain separate: ordinary/falseReturn each7Valid+4Unknown, malformed5Valid+4Unknown, sparse NULL2Valid+3Unknown, initialized NULL5Valid+3Unknown. These are helper rows under the recorded surviving/pruned contexts; there is no universal target From theorem. The exact negative_post at contexts.c:48 produces a direct invalid alarm with non-bottom target returns, but also a pending-unreachable report and earlier/parallel helper pruning. The reader records the qualified surviving-model alarm and explicitly sets unqualified effective_invalid=false. Missing-prefix controls and sparse/initialized negative contexts retain their actual rejection order.

## Native scope and controls

Fresh original/candidate plain/sanitized builds each complete62 cases:48 packet matrices plus14 actual error cases,192 decoded resource records. Packet matrices cover three instance-name forms, four service-name forms, two metadata lengths and two hostname lengths. The independent byte decoder checks four record order, owner/RDATA bytes, RR TTL zero, class/cache-flush, SRV values, TXT bytes, header counters and total length. Maximum tested packet length555bytes is a finite fixture bound, not a universal capacity theorem. IP hop limit remains255, distinct from RR TTL zero.

Malformed service/instance/hostname cases stop with partial answer counts0/1/2; oversized metadata stops at3. Actual Delete/Free and original service bytes are checked. Poisoned native storage is not Eva-uninitialized storage. Resource children use real libc under32MiB address-space limits: each retains18,463 messages before actual OUT_OF_RESOURCES; valid pointer prefix with NULL unused interface/names returns before formatting. This is environment-specific allocation-failure evidence, not a resource or allocator theorem.

The278-command native run includes80 actual GCC-M before/after sets and four linked-binary ldd sets verified against the contemporaneous before manifest before execution. Native preparation separately records332 commands,40 root-spelling-only preprocessed equalities,12 unsuppressed original sign-compare failures and their exact narrow allowed counterparts in socket_misc/ipv4_multicast/ipv6_multicast. No additional compiler diagnostic is accepted. Six exact-type checked cross-TU observers delegate to actual Create/Send/Delete/Free/SetLength/UDP bodies;13 compile-time type assertions and distinct real/wrap symbols are checked. Same-TU formatters are actual bodies. IP datagram sending is the sole abort-only excluded boundary, with direct and reached IPv4 controls. Both ordinary IPv4/IPv6 source-selection errors execute; no successful network provider or IPv6 transmission completion is fabricated.

Twenty negative controls: six UBSan NULL-member faults, two heap overflows, two use-after-free faults, four reached/direct IP aborts, and six deliberately false functional assertions. Both source views attribute the one-byte service read to Goodbye line402:READ8 at offset8,7bytes past the allocation. Freed context read is Goodbye line404:READ8 at offset8 inside56bytes. NULL service/context faults are at402/404; NULL-interface allocation-success fault is actual SRV line1306. Exact first frames, source hashes and logs are in native-audit01. NULL interface satisfies the candidate's necessary prefix requirements and exposes its unresolved success-path domain. Other invalid prefix/lifetime fixtures violate those requirements. These are captured compiler/ABI/local observations, not portable provenance theorems or network reachability. No arbitrary alias, readonly-input or ordinary Register/Unregister native theorem is claimed. Integer snapshots avoid post-lifetime pointer-value reads in cleanup observations.

## Integrity, limits and disposition

Baseline internal return1/15s timeout is diagnostic only. Its49,765-input outer capture closed unchanged. Preparation49,805, canonical13,345, native preparation56,567, formal57,569 and substantive native57,570 input captures closed unchanged. Read-only validation and native audit are separately captured. Expanded runtime capture includes Frama-C/Importer/Why3/Qed, all751 share files, Opam, measured GCC children/startfiles, Python and existing stdlib bytecode/extensions, resolved ELF libraries and consumed source/system headers. Actual linked-binary libraries are independently checked; unreported dynamically loaded objects are not inferred. No historical narrower capture is upgraded.

The companion publication records contemporaneously captured31 policy/15 feature tests, exact immutable source/evidence manifests, final hashes and replay commands. No new confirmed production defect or source/model fix arises from this bounded package. General target/helper/caller closure remains unresolved; all raw failures, timeouts, dead/pruned paths and model assumptions stay visible. Next deduplicated source-only targets are DNS-SD Init/Deinit, preserving settings/service/context aliases and live loop-field rereads; no analysis result is transferred.


| Schedule | Passed/total | RTE passed/total | Completed nonempty export |
|---|---:|---:|---|
| combined-ordinary | 2/2 | 0/0 | True |
| combined-invalidService | 2/2 | 0/0 | True |
| combined-nullInterface | 2/2 | 0/0 | True |
| wp-target | 12/22 | 10/19 | True |
| wp-register-caller | None/None | None/None | False |
| wp-unregister-caller | 8/31 | 5/23 | True |
| wp-false-return | 2/8 | 0/0 | True |

These scopes overlap and are not summed. Detailed source-bound rows, warnings, controls and exact commands are in the external validation/native reports.

Evidence: /home/moy/framac-proof-evidence/dns-sd-lifecycle-20261230/send-goodbye
Result SHA256: 4cd977bc010d98259cb2511e690174d267cfda726aadbd1d60bbb72b2d8dd1c1
Assets: 29; raw files: 8894. Captured 31 policy and 15 feature tests passed. Worker self-review only; reviewed/accepted/certified=false.
