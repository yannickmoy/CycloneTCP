# DNS-SD TXT formatter handoff

Private TXT formatter implementation repair propagates zero encoding as INVALID_NAME after existing capacity precedence; duplicate path unchanged. Matched post-only C/H candidate has three return codes and no new entry/helper requirements. Original, repaired original-contract and scoped obligations stay separate; memory/frame/dependency/termination/helper/caller closure remains unresolved.

Reviewed, accepted and certified are false.
Result `/home/moy/framac_parallel_repaired_20261228_082231/worker-sntp/result-dns-sd-format-txt.json` SHA256 `5252aeef723d0c84d7df321ac8709cd7839aa3c6f18dd86b3432f0f1562e6b7a`.
Implementation and annotation candidate patch SHA256 `3ed7aca92f3186d12e9008e2ffda44737256c70814a5a686ba24e49b692f7067`.

| Final phase / schedule | Completed | Valid / goals | RTE valid / goals |
|---|---:|---:|---:|
| independent/helper-swapInt16 | True | 2/2 | 0/0 |
| independent/helper-swapInt32 | True | 2/2 | 0/0 |
| independent/helper-dnsEncodeName | True | 80/83 | 37/37 |
| independent/helper-mdnsEncodeName | False | incomplete/empty; announced 59 | not established |
| independent/helper-dnsParseName | True | 60/72 | 24/30 |
| independent/helper-mdnsCompareName | False | incomplete/empty; announced 131 | not established |
| independent/helper-mdnsCheckDuplicateRecord | False | incomplete/empty; announced 102 | not established |
| independent/helper-rte-dnsEncodeName | True | 38/38 | 37/37 |
| independent/helper-frames-dnsEncodeName | True | 17/17 | 0/0 |
| independent/helper-rte-mdnsEncodeName | True | 14/27 | 14/27 |
| independent/helper-frames-mdnsEncodeName | False | incomplete/empty; announced  | not established |
| independent/helper-rte-mdnsCheckDuplicateRecord | False | incomplete/empty; announced 92 | not established |
| independent/helper-frames-mdnsCheckDuplicateRecord | False | incomplete/empty; announced  | not established |
| independent/helper-false | True | 0/1 | 0/0 |
| independent/target-original | False | incomplete/empty; announced 62 | not established |
| independent/target-repaired | False | incomplete/empty; announced 65 | not established |
| independent/target-full | False | incomplete/empty; announced 66 | not established |
| independent/target-posts | True | 1/1 | 0/0 |
| independent/target-frames | False | incomplete/empty; announced  | not established |
| independent/target-rte | False | incomplete/empty; announced 60 | not established |
| independent/target-calls | True | 0/3 | 0/0 |
| independent/target-false | True | 0/1 | 0/0 |
| independent/helper-missingnameinit | True | 38/38 | 37/37 |
| independent/helper-missingseparation | True | 38/38 | 37/37 |
| independent/caller-additional-original | False | incomplete/empty; announced 123 | not established |
| independent/caller-additional-scoped | False | incomplete/empty; announced 123 | not established |
| independent/caller-additional-requires | True | 0/2 | 0/0 |
| independent/caller-announcement | True | 8/21 | 6/19 |
| independent/caller-announcement-requires | False | incomplete/empty; announced  | not established |
| independent/fixture-fmtTxtOwnerReject | True | 4/17 | 4/13 |
| independent/fixture-fmtTxtDuplicate | True | 5/15 | 5/11 |
| independent/fixture-callerAdditionalSrv | True | 5/14 | 5/10 |
| combined/combined-scoped-swapSmall | True | 2/2 | 0/0 |
| combined/combined-scoped-dnsMeasure | True | 18/18 | 0/0 |
| combined/combined-scoped-encodeEmpty | True | 3/4 | 0/0 |
| combined/combined-scoped-encodeMeasure | True | 19/20 | 0/0 |
| combined/combined-scoped-encodeRejected | True | 19/20 | 0/0 |
| combined/combined-scoped-parserDepth | True | 6/6 | 0/0 |
| combined/combined-scoped-nameNull | True | 3/4 | 0/0 |
| combined/combined-scoped-duplicateZero | False | incomplete/empty; announced  | not established |
| combined/combined-scoped-fmtTxtOwnerReject | True | 22/24 | 0/0 |
| combined/combined-scoped-fmtTxtHeaderReject | True | 15/17 | 0/0 |
| combined/combined-scoped-fmtTxtDataReject | True | 15/17 | 0/0 |
| combined/combined-scoped-fmtTxtZeroMetadata | True | 15/17 | 0/0 |
| combined/combined-scoped-fmtTxtSuccess | True | 15/17 | 0/0 |
| combined/combined-scoped-fmtTxtExactFit | True | 15/17 | 0/0 |
| combined/combined-scoped-fmtTxtDuplicate | True | 14/16 | 0/0 |
| combined/combined-scoped-fmtTxtInvalidName | True | 22/24 | 0/0 |
| combined/combined-scoped-fmtTxtInvalidCapacity | True | 22/24 | 0/0 |
| combined/combined-scoped-callerAdditionalNull | True | 2/4 | 0/0 |
| combined/combined-scoped-callerAdditionalSrv | True | 27/31 | 0/0 |

Finite From statuses below use each context’s Eva export once; helper requirements, inactive behavior and nonterminating/pruned outcomes qualify them.

- independent-Eva/eva-scoped-swapSmall: `{'swapInt16': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 0; nonterminating text False.
- independent-Eva/eva-scoped-dnsMeasure: `{'dnsEncodeName': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 0; nonterminating text False.
- independent-Eva/eva-scoped-encodeEmpty: `{}`; nonvalid/inactive preconditions (including Dead unused calls) 30; nonterminating text False.
- independent-Eva/eva-scoped-encodeMeasure: `{'dnsEncodeName': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 12; nonterminating text False.
- independent-Eva/eva-scoped-encodeRejected: `{'dnsEncodeName': {'Valid': 2}}`; nonvalid/inactive preconditions (including Dead unused calls) 18; nonterminating text False.
- independent-Eva/eva-scoped-parserDepth: `{'dnsParseName': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 2; nonterminating text False.
- independent-Eva/eva-scoped-nameNull: `{}`; nonvalid/inactive preconditions (including Dead unused calls) 8; nonterminating text False.
- independent-Eva/eva-scoped-duplicateZero: `{}`; nonvalid/inactive preconditions (including Dead unused calls) 8; nonterminating text False.
- independent-Eva/eva-scoped-fmtTxtSuccess: `{'dnsEncodeName': {'Valid': 3}, 'swapInt16': {'Valid': 1}, 'swapInt32': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 8; nonterminating text False.
- independent-Eva/eva-scoped-fmtTxtZeroMetadata: `{'dnsEncodeName': {'Valid': 3}, 'swapInt16': {'Valid': 1}, 'swapInt32': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 8; nonterminating text False.
- independent-Eva/eva-scoped-fmtTxtOwnerReject: `{'dnsEncodeName': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 23; nonterminating text False.
- independent-Eva/eva-scoped-fmtTxtHeaderReject: `{'dnsEncodeName': {'Valid': 3}}`; nonvalid/inactive preconditions (including Dead unused calls) 11; nonterminating text False.
- independent-Eva/eva-scoped-fmtTxtDataReject: `{'dnsEncodeName': {'Valid': 3}, 'swapInt16': {'Valid': 1}, 'swapInt32': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 11; nonterminating text False.
- independent-Eva/eva-scoped-fmtTxtExactFit: `{'dnsEncodeName': {'Valid': 3}, 'swapInt16': {'Valid': 1}, 'swapInt32': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 8; nonterminating text False.
- independent-Eva/eva-scoped-fmtTxtDuplicate: `{'dnsParseName': {'Valid': 1}, 'swapInt16': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 11; nonterminating text True.
- independent-Eva/eva-scoped-fmtTxtMissingName: `{}`; nonvalid/inactive preconditions (including Dead unused calls) 41; nonterminating text True.
- independent-Eva/eva-scoped-dnsMissingInit: `{'dnsEncodeName': {'Dead': 3}}`; nonvalid/inactive preconditions (including Dead unused calls) 2; nonterminating text True.
- independent-Eva/eva-scoped-dnsOverlap: `{'dnsEncodeName': {'Dead': 3}}`; nonvalid/inactive preconditions (including Dead unused calls) 2; nonterminating text True.
- independent-Eva/eva-scoped-callerAdditionalNull: `{}`; nonvalid/inactive preconditions (including Dead unused calls) 2; nonterminating text False.
- independent-Eva/eva-scoped-callerAdditionalSrv: `{'dnsEncodeName': {'Valid': 3}, 'dnsParseName': {'Valid': 1}, 'swapInt16': {'Valid': 1}, 'swapInt32': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 8; nonterminating text False.
- independent-Eva/eva-scoped-fmtTxtInvalidName: `{'dnsEncodeName': {'Unknown': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 35; nonterminating text False.
- independent-Eva/eva-scoped-fmtTxtInvalidCapacity: `{'dnsEncodeName': {'Unknown': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 35; nonterminating text False.
- independent-Eva/eva-false-fmtTxtOwnerReject: `{'dnsEncodeName': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 23; nonterminating text True.
- independent-Eva/eva-false-fmtTxtSuccess: `{'dnsEncodeName': {'Valid': 3}, 'swapInt16': {'Valid': 1}, 'swapInt32': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 8; nonterminating text True.
- independent-Eva/eva-false-fmtTxtDuplicate: `{'dnsParseName': {'Valid': 1}, 'swapInt16': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 11; nonterminating text True.
- independent-Eva/eva-helperfalse-encodeEmpty: `{}`; nonvalid/inactive preconditions (including Dead unused calls) 30; nonterminating text True.
- independent-Eva/eva-helperfalse-encodeMeasure: `{'dnsEncodeName': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 12; nonterminating text True.
- independent-Eva/eva-missingnameinit-dnsMissingInit: `{'dnsEncodeName': {'Dead': 3}}`; nonvalid/inactive preconditions (including Dead unused calls) 2; nonterminating text True.
- independent-Eva/eva-missingseparation-dnsOverlap: `{'dnsEncodeName': {'Dead': 2}}`; nonvalid/inactive preconditions (including Dead unused calls) 0; nonterminating text True.
- combined-Eva/combined-scoped-swapSmall: `{'swapInt16': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 0; nonterminating text False.
- combined-Eva/combined-scoped-dnsMeasure: `{'dnsEncodeName': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 0; nonterminating text False.
- combined-Eva/combined-scoped-encodeEmpty: `{}`; nonvalid/inactive preconditions (including Dead unused calls) 30; nonterminating text False.
- combined-Eva/combined-scoped-encodeMeasure: `{'dnsEncodeName': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 12; nonterminating text False.
- combined-Eva/combined-scoped-encodeRejected: `{'dnsEncodeName': {'Valid': 2}}`; nonvalid/inactive preconditions (including Dead unused calls) 18; nonterminating text False.
- combined-Eva/combined-scoped-parserDepth: `{'dnsParseName': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 2; nonterminating text False.
- combined-Eva/combined-scoped-nameNull: `{}`; nonvalid/inactive preconditions (including Dead unused calls) 8; nonterminating text False.
- combined-Eva/combined-scoped-duplicateZero: `{}`; nonvalid/inactive preconditions (including Dead unused calls) 8; nonterminating text False.
- combined-Eva/combined-scoped-fmtTxtOwnerReject: `{'dnsEncodeName': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 23; nonterminating text False.
- combined-Eva/combined-scoped-fmtTxtHeaderReject: `{'dnsEncodeName': {'Valid': 3}}`; nonvalid/inactive preconditions (including Dead unused calls) 11; nonterminating text False.
- combined-Eva/combined-scoped-fmtTxtDataReject: `{'dnsEncodeName': {'Valid': 3}, 'swapInt16': {'Valid': 1}, 'swapInt32': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 11; nonterminating text False.
- combined-Eva/combined-scoped-fmtTxtZeroMetadata: `{'dnsEncodeName': {'Valid': 3}, 'swapInt16': {'Valid': 1}, 'swapInt32': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 8; nonterminating text False.
- combined-Eva/combined-scoped-fmtTxtSuccess: `{'dnsEncodeName': {'Valid': 3}, 'swapInt16': {'Valid': 1}, 'swapInt32': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 8; nonterminating text False.
- combined-Eva/combined-scoped-fmtTxtExactFit: `{'dnsEncodeName': {'Valid': 3}, 'swapInt16': {'Valid': 1}, 'swapInt32': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 8; nonterminating text False.
- combined-Eva/combined-scoped-fmtTxtDuplicate: `{'dnsParseName': {'Valid': 1}, 'swapInt16': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 11; nonterminating text True.
- combined-Eva/combined-scoped-fmtTxtInvalidName: `{'dnsEncodeName': {'Unknown': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 35; nonterminating text False.
- combined-Eva/combined-scoped-fmtTxtInvalidCapacity: `{'dnsEncodeName': {'Unknown': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 35; nonterminating text False.
- combined-Eva/combined-scoped-callerAdditionalNull: `{}`; nonvalid/inactive preconditions (including Dead unused calls) 2; nonterminating text False.
- combined-Eva/combined-scoped-callerAdditionalSrv: `{'dnsEncodeName': {'Valid': 3}, 'dnsParseName': {'Valid': 1}, 'swapInt16': {'Valid': 1}, 'swapInt32': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 8; nonterminating text False.

Completed combined goals are split by function and behavior in the audit. Overlap is recorded, never summed into a certificate.
Observed native positive runs: `{'positive/original-plain': {'stdout': 'MATRIX1008 READONLY_DUPLICATE1 CALLERS2 CALLER_UNUSED1\nGEOMETRY record10 header12 service248 metadata88 metadataLen216 instance16 interface7736 message64 additional1\n', 'sha256': 'dc9e9f3a8f61cd82d294844d64401d00c64ec6cf623827f29df18b92e1fed0af'}, 'positive/original-sanitized': {'stdout': 'MATRIX1008 READONLY_DUPLICATE1 CALLERS2 CALLER_UNUSED1\nGEOMETRY record10 header12 service248 metadata88 metadataLen216 instance16 interface7736 message64 additional1\n', 'sha256': 'dc9e9f3a8f61cd82d294844d64401d00c64ec6cf623827f29df18b92e1fed0af'}, 'positive/repaired-plain': {'stdout': 'MATRIX1008 READONLY_DUPLICATE1 CALLERS2 CALLER_UNUSED1\nGEOMETRY record10 header12 service248 metadata88 metadataLen216 instance16 interface7736 message64 additional1\n', 'sha256': 'dc9e9f3a8f61cd82d294844d64401d00c64ec6cf623827f29df18b92e1fed0af'}, 'positive/repaired-sanitized': {'stdout': 'MATRIX1008 READONLY_DUPLICATE1 CALLERS2 CALLER_UNUSED1\nGEOMETRY record10 header12 service248 metadata88 metadataLen216 instance16 interface7736 message64 additional1\n', 'sha256': 'dc9e9f3a8f61cd82d294844d64401d00c64ec6cf623827f29df18b92e1fed0af'}, 'positive/scoped-plain': {'stdout': 'MATRIX1008 READONLY_DUPLICATE1 CALLERS2 CALLER_UNUSED1\nGEOMETRY record10 header12 service248 metadata88 metadataLen216 instance16 interface7736 message64 additional1\n', 'sha256': 'dc9e9f3a8f61cd82d294844d64401d00c64ec6cf623827f29df18b92e1fed0af'}, 'positive/scoped-sanitized': {'stdout': 'MATRIX1008 READONLY_DUPLICATE1 CALLERS2 CALLER_UNUSED1\nGEOMETRY record10 header12 service248 metadata88 metadataLen216 instance16 interface7736 message64 additional1\n', 'sha256': 'dc9e9f3a8f61cd82d294844d64401d00c64ec6cf623827f29df18b92e1fed0af'}}`;39 controls. Source-bound fault categories/geometry are in the native audit.
Policy31 and feature15 tests passed with separate contemporaneous captures. Counts: `{'assets': 9442, 'raw': 8926, 'input_manifests': 38, 'closed_manifests': 38, 'reports': 54, 'prior_verified': 148698}`.

# DNS-SD TXT formatter: repaired private candidate

The primary is `dns_sd/dns_sd_responder_misc.c:dnsSdResponderFormatTxtRecord:1`. This is functional return, serialization, memory, frame/dependency and call-contract work. No authenticity, cryptographic or network-delivery property is claimed. Final result flags remain reviewed/accepted/certified=false.

The original formatter calls the actual duplicate scanner before owner sizing. On the nonduplicate path it measures the owner with actual `mdnsEncodeName`, checks owner capacity, encodes the owner, checks the fixed resource header, writes type/class/TTL/rdlength, checks metadata capacity, copies metadata and updates message length and answer count. Partial owner/header writes before later size failures are intentional observed behavior, not an unchanged-packet guarantee. Service, message and header fields are reread; arbitrary overlap/preservation is not assumed.

The confirmed finding is narrower than general safety: actual `dnsSdResponderRegisterService` admits (`a.`,`_x`) and (`a`,`.`), while actual `mdnsEncodeName` returns zero for those owner components. The old formatter then emits a header without an encoded owner and returns NO_ERROR. The separate diagnostic uses actual registration, metadata encoding, StartProbing, no-RTOS locks, formatter, encoders and parser. Its sole excluded Goodbye symbol is rebound to an exact-typed abort-only wrapper; positive registration starts from an empty slot and avoids it, with direct and actual reached abort controls. This is a finite API-admission/formatting observation, not a full lifecycle or network reachability theorem.

One private implementation refinement checks zero after the measured-owner capacity check, and checks the second encoding pass before advancing the write index. It returns ERROR_INVALID_NAME, preserving duplicate return and existing capacity-error precedence. No source/helper requirements or models were strengthened. This fixes the observed malformed-success cases; it does not prove arbitrary alias safety, first/second encoding-length equality, modular sum safety, object lifetime, or general helper closure. Main/ROOT production source remains unchanged; a dedicated fixes record and exact patch request serialized coordinator integration.

Seven views distinguish original body/original contract, repaired body/original contract, repaired matched C/H post, and four deliberate negative-control variants. The new post allows NO_ERROR, ERROR_MESSAGE_TOO_LONG and ERROR_INVALID_NAME. It adds no entry requirements, bounded assigns, precise From or termination guarantee. Original-to-repaired executable changes are recorded explicitly; repaired-to-scoped executable tokens and native preprocessing are identical. Old two-code target post and old-body results are historical; they are not current repair certificates.

Actual six C units are the DNS-SD miscellaneous source, mDNS common, DNS common, endian, no-RTOS OS port and debug. The baseline's three generated strategy units are explicitly omitted from actual argv; no generated callee-contract unit was present. No inlining, successful providers or fabricated initialization bridges are used. Existing encoder C/H/loop clauses, duplicate/name/parser domains and libc declarations are retained. The name parser/comparator recursive component remains open; actual Eva may use specification fallback. Independent modular WP is separate from fresh final actual-body Eva-to-WP. General failures/timeouts/empty exports remain incomplete. Selected property schedules overlap and cannot be summed into a certificate.

The source-bound initial Eva-to-WP assessment, fresh final independent mode, and fresh final combined mode are distinct. Initial broad selectors could select uncalled helpers; final context selectors follow the actual source path while full helpers are audited independently. Sparse error contexts deliberately do not initialize unused metadata. Negative tests remove only the existing dnsEncodeName initialized-name or separation clause, or add named false posts. Retained loop invariants and other call requirements can mask controls; effective rejection requires the exact source/property, own non-bottom return and absence of earlier invalid pruning. Unknown/Dead/inactive and nonterminating states remain explicit.

Main native tests use an independent owner/header/partial-write oracle, valid generated owners, metadata lengths0/1/3/128, flush0/1/2, TTL0/40/UINT32_MAX and seven capacity offsets.1008 denotes scenario invocations per build, including repeated numeric cases. Readonly duplicate storage uses an unused SIZE_MAX metadata length; it is not a general metadata-domain assertion. Two actual AdditionalRecords invocations use a structurally admitted SRV record with rdlength0; this is a defined short-input path, not well-formed full SRV payload coverage. NULL-context caller evidence returns before the target. Native poisoning differs from Eva uninitialized storage.

Original/repaired/scoped plain and sanitized builds are separate. Main native has no wrappers/providers; the malformed-name regression's abort-only wrapper is separately scoped. Invalid-memory controls do not establish enforced target entry exclusions: the target has no such global precondition. Native overlap/freed-address casts remain captured compiler/ABI observations, not portable effective-type/provenance theorems. Exact first fault frames, raw diagnostics, widths and numerical regions govern attribution. Metadata's128-byte member boundary can precede a later whole-service allocation boundary.

All project/sibling inputs, task/config/registry inputs,751 installed share files and eight resolved executables are frozen around each phase. Actual GCC-M consumed system headers are frozen, not an exhaustive SDK or runtime identity claim. Baseline generated states are never reused. Old native readiness's unistd/sleep macro and MAP_ANONYMOUS failure, its header-order-only continuation, and a new preparation-only missing-whitespace Python syntax failure are preserved. No completed substantive attempt is silently retried.

Canonical source/header clauses are resolved before materialization. Exact parsed definition/declaration contracts and two constructed header-only consumers check current versus stale/dropped imports. The repaired current post rejects the previous two-code target import. This private mechanism is not shared publication: the harness has no central catalog/status adapter. Candidate revision and affected SendProbe/Announcement/Goodbye/ParseQuestion/AdditionalRecords consumers are sent for coordinator publication/invalidation. Prior task proofs remain bound to their own sources.

Both final modes and the main native matrix have closed with stable inputs. Numeric outcomes below are source-bound; the captured final audit remains the authoritative property/control interpretation.


Additional publication qualifications prepared before closure:

- Policy31 and feature15 tests, when run successfully, test the worker harness/current snapshot policies under their own contemporaneous input captures. They do not execute every private candidate view or establish the implementation repair's semantics; the independent native regression and formal phases supply their own narrower evidence.
- The correction propagates the actual encoder's existing zero/error convention. It does not impose a new global registration naming policy: strings accepted by registration can still fail downstream formatting, now with the corresponding error. Empty instance/service components that successfully encode `.local` remain in the broad native matrix.
- The main native matrix and malformed registration regression use different fixtures and source closures. The latter adds real responder/net units and an abort-only Goodbye wrapper; its counts, exclusions, source identity and header sets must never be merged into the main six-unit/no-wrapper claim.
- Existing capacity checks use unsigned sums. This repair does not close arbitrary offset/length overflow, source/destination overlap or caller lifetime requirements. General target RTE/call/frame obligations remain as actually exported, even if the return-set post succeeds.


General Announcement schedules are caller diagnostics, not resource/network closure. The selected six translation units include the actual Announcement body, same-TU record formatters, and mdnsCreateMessage/mdnsSendMessage/mdnsDeleteMessage bodies from mdns_common.c. Modular WP still consumes their existing contracts; no independent resource theorem is imported. Deeper udpAllocBuffer, netBufferAt/SetLength/Free, and udpSendBuffer implementation units are outside this source set, so their captured declarations/specifications remain explicit unresolved boundaries. The measured parsed source has no dnsDumpMessage declaration/call; source-level logging is preprocessor-elided in this profile. DNS/MDNS/DNS-SD trace macros are absent in the macro dump (not explicit zero definitions). Do not manufacture an active dump-provider requirement. Prior investigated allocator/send/delete records are historical support, not accepted callees.

The main native matrix's reached ordinary caller is AdditionalRecords, which invokes the actual formatters and encoding/duplicate/name/parser helpers without allocation/network operations on these fixtures. It does not execute Announcement. The separate malformed-name registration regression links additional actual responder/net units, and its sole Goodbye wrapper always aborts. These source closures must be reported separately.

The three exported target call-requirement goals are specifically memcpy valid-destination, valid-source and separation requirements. They are not an inventory of every semantic requirement for every helper: mdnsEncodeName/duplicate weak interfaces leave additional actual-body memory/frame/termination obligations unresolved. General helper obligations and unsupported model checks remain separate.


Main matrix inputs are memory-valid direct formatter fixtures with valid generated owner encodings and arbitrary binary metadata bytes of bounded lengths0/1/3/128. The metadata byte pattern is a raw serialization oracle, not a claim that every pattern is well-formed TXT-string syntax or produced by RegisterService. Empty instance/service components and the unused SIZE_MAX metadata length in the readonly duplicate case are direct-function boundary cases, not evidence that every ordinary caller supplies them.

The separate malformed-name regression does call actual RegisterService with metadata `xy`; the actual stored bytes are the well-formed three-byte sequence {2,'x','y'}. Its names are semantically invalid encoder components admitted by that API. This distinction supports the concrete ignored-error finding without promoting the broader raw matrix to API reachability or network conformance.


Final closed phases: independent32WP =18nonempty,4empty,10timeouts/noJSON, plus29Eva; combined19 =18nonempty and1Typed flexible-array model failure/noJSON. Both modes use exactly the same9462-file manifest, with751 installed share files. Main native231commands,42before/after actual-M sets, six1008-scenario builds and39aborts closed on9771inputs. Separate malformed regression249commands/54Msets/sixbuilds/ninecontrols closed on9784inputs.

General original62/repaired65/scoped66 target schedules and selected60RTE schedule each reached90seconds with no JSON. Return-set post1/1zeroRTE, frame selection empty, memcpy requirements0/3, false target post0/1. These do not establish target memory/frame/callee closure. AdditionalRecords original/scoped123 each timed out, selected requirements0/2. Announcement8/21 with6/19RTE is conditional on its existing helper/resource declarations; selected caller requirements empty.

Independent dnsEncodeName80/83 with37/37RTE retains three open invariant preservations for current source and emitted destination initialization. Selected RTE38/38 and frames17/17 may use those unproved cuts. Removing either initialized-name or separation requirement still yields38/38 selected RTE: insensitive controls, not removed-domain safety. mdnsEncodeName59/name131/duplicate102 full schedules and duplicateRTE92 timed out; selected mdnsEncodeRTE14/27, empty frame schedules remain nonpositive.

The sparse repaired InvalidName/InvalidCapacity contexts have own non-bottom ERROR_INVALID_NAME/ERROR_MESSAGE_TOO_LONG exits and Valid status/length assertions, with unused metadata/message fields left uninitialized. Combined results22/24 each have zero exportedRTE and open entry/helper termination obligations. Initial broad selectors and old-body post results remain historical.

Main native control attribution: NULL message first faults in actual duplicate scanner; NULL service faults in target argument-member formation. One-byte header READ2 atoffset4; twelve-byte packet WRITE1 atoffset13 in dnsEncodeName character copy (owner destination base12). Metadata control reports stack-buffer-overflow READ161 at first poisoned service offset248, while actual source copy range is[88,249), crossing128-byte metadata member end216 and whole service end248 by1. The raw neighbor-marked partial-underflow text is preserved, not reinterpreted as the source object. Readonly mapping produces SEGV/WRITE without sized access or raw region. Freed service READ1 offset16/248, freed packet READ2 offset4/1232. Memcpy overlap intervals are16bytes at packet194 and192 with14bytes overlap; source effective-type/provenance remains captured-ABI qualified. Twelve false result/partial-frame/length assertions abort.

The validated-function-set arrays describe the primary general target only and remain empty. Exact endian/helper subgoals and finite contexts are separately reported; no claim that unrelated warnings negate every pure helper subgoal, and no finite context is promoted to a universal helper theorem.

The preparation-only source03 Python syntax failure was observed in session tool output, without a separate contemporaneous command.log/input freeze. Exact failed/corrected source files and a retrospective provenance supplement are preserved; no generated driver/GCC/Frama/native execution occurred in that failed producer. This is not reconstructed captured raw evidence.


# Portable replay

Use a fresh isolated checkout with source/header hashes matching the bundled captured baseline, sibling Common/CycloneCRYPTO/CycloneSSL, the recorded installed inputs, and a fresh local diagnostic profile for `dns_sd/dns_sd_responder_misc.c:dnsSdResponderFormatTxtRecord:1`. All entrypoints derive project root from cwd. Do not copy saved analyzer states or substitute historical exports. If the coordinator already applied the implementation repair, stage the captured baseline for the original control privately and explicitly reconcile the exact repaired-body hash; do not pretend old baseline hashes still match a changed shared tree.

1. `materialize.py --assets ASSETS --expected-views BUNDLED_VIEWS --out FRESH_VIEWS` reconstructs original/repaired/scoped/control views from captured C/H and the exact `contracts.py`/`repair.py`. Original-to-repaired is an implementation change; all later annotation identities use the repaired basis.
2. `setup_portable.py` accepts explicit `--tools`, `--baseline`, `--assets`, `--views`, `--materialization`, `--phase discover|headers|preflight`, `--headers` and fresh `--out`. Reproduce actual-M headers before parsing/strict/preprocessing; keep each capture and exact argv. The historical producer's setup plan is checked against this portable adapter, not rerun under historical paths.
3. `reuse_materialize.py` and `reuse_portable.py` reconstruct current/previous-two-code/dropped target and helper declarations; two constructed callers each compare normalized header imports with actual definition contracts. This checks consumption, not shared publication or callee validity.
4. Native readiness and malformed-name regression use explicit source assets/views/baseline/out. The malformed regression adds actual responder/net units and an exact-typed abort-only Goodbye wrapper; preserve direct/reached controls. Its baseline old-body fixture and repaired regression are separate histories.
5. The final `replay.py` accepts `--tools --baseline --assets --views --headers --preflight --consumption --native-assets --native-headers --decision --phase independent|combined --out`. Use one analyzer/prover,90-second wall/1-second solver/par1, Typed model and actual helpers. Final independent and final Eva-to-WP are separate fresh phases. Export-presence and solver-result differences remain fresh evidence, never replaced by historical reports.
6. `native.py` accepts explicit final phase, source, fixture, header and dependency paths. Six original/repaired/scoped plain/sanitized builds use actual bodies without providers. Fresh actual-M sets before/after, strict diagnostics, symbol evidence, independent byte oracle and controls are retained. The generic read-only validator uses actual status/goal identities and permits solver verdict/export variance while enforcing source/profile equality and exact successful independent inventory where available.
7. `expect.py`, `validate.py`, `malformed_audit.py`, `history.py`, `portable_selfcheck.py` and `selfcheck.py` are read-only apart from their fresh output artifacts. Synthetic reader tests are explicitly synthetic and separate from analyzer evidence. Captured policy/feature tests and sealing follow successful closed validation. Current snapshots remain reviewed/accepted/certified=false.

The final publication map pins exact concrete validation/test/seal invocations. Substantive FINAL_MAP.json and the native regression MAP.json preserve their own exact argv/source/fixture versions. All source-bound final phases are closed; publication and shared acceptance remain separate.

