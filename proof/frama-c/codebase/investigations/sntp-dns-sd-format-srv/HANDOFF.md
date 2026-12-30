# DNS-SD SRV formatter handoff

Private SRV formatter implementation repair propagates zero encoding as INVALID_NAME after existing capacity precedence; duplicate path unchanged. Matched post-only C/H candidate has three return codes and no new entry/helper requirements. Original, repaired original-contract and scoped obligations stay separate; memory/frame/dependency/termination/helper/caller closure remains unresolved.

Reviewed, accepted and certified are false.
Result `/home/moy/framac_parallel_repaired_20261228_082231/worker-sntp/result-dns-sd-format-srv.json` SHA256 `590143fde054a3947b6a00c792a2b3ae98c4eb3780ade46c2c667a123c262530`.
Implementation and annotation candidate patch SHA256 `bc754ff0d3db0f88037fa28169410045c213d154f6ed528f0060464b2a8d0661`.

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
| independent/target-original | False | incomplete/empty; announced 72 | not established |
| independent/target-repaired | False | incomplete/empty; announced 77 | not established |
| independent/target-full | False | incomplete/empty; announced 78 | not established |
| independent/target-posts | True | 1/1 | 0/0 |
| independent/target-frames | False | incomplete/empty; announced  | not established |
| independent/target-rte | False | incomplete/empty; announced 75 | not established |
| independent/target-calls | False | incomplete/empty; announced  | not established |
| independent/target-false | True | 0/1 | 0/0 |
| independent/helper-missingnameinit | True | 38/38 | 37/37 |
| independent/helper-missingseparation | True | 38/38 | 37/37 |
| independent/caller-additional-original | False | incomplete/empty; announced 123 | not established |
| independent/caller-additional-scoped | False | incomplete/empty; announced 123 | not established |
| independent/caller-additional-requires | True | 0/2 | 0/0 |
| independent/caller-announcement | True | 8/21 | 6/19 |
| independent/caller-announcement-requires | False | incomplete/empty; announced  | not established |
| independent/fixture-fmtSrvOwnerReject | True | 4/17 | 4/13 |
| independent/fixture-fmtSrvDuplicate | True | 5/15 | 5/11 |
| independent/fixture-callerAdditionalPtr | True | 5/14 | 5/10 |
| combined/combined-scoped-swapSmall | True | 2/2 | 0/0 |
| combined/combined-scoped-dnsMeasure | True | 18/18 | 0/0 |
| combined/combined-scoped-encodeEmpty | True | 21/22 | 0/0 |
| combined/combined-scoped-encodeMeasure | True | 19/20 | 0/0 |
| combined/combined-scoped-encodeRejected | True | 19/20 | 0/0 |
| combined/combined-scoped-parserDepth | True | 6/6 | 0/0 |
| combined/combined-scoped-nameNull | True | 3/4 | 0/0 |
| combined/combined-scoped-duplicateZero | False | incomplete/empty; announced  | not established |
| combined/combined-scoped-fmtSrvOwnerReject | True | 93/99 | 0/0 |
| combined/combined-scoped-fmtSrvHeaderReject | True | 86/92 | 0/0 |
| combined/combined-scoped-fmtSrvTargetReject | True | 82/88 | 0/0 |
| combined/combined-scoped-fmtSrvEmptyHostname | True | 82/88 | 0/0 |
| combined/combined-scoped-fmtSrvSuccess | True | 82/88 | 0/0 |
| combined/combined-scoped-fmtSrvExactFit | True | 82/88 | 0/0 |
| combined/combined-scoped-fmtSrvDuplicate | True | 27/30 | 0/0 |
| combined/combined-scoped-fmtSrvInvalidOwner | True | 93/99 | 0/0 |
| combined/combined-scoped-fmtSrvInvalidOwnerCapacity | True | 93/99 | 0/0 |
| combined/combined-scoped-fmtSrvInvalidTarget | True | 82/88 | 0/0 |
| combined/combined-scoped-callerAdditionalNull | True | 2/4 | 0/0 |
| combined/combined-scoped-callerAdditionalQuestion | False | incomplete/empty; announced  | not established |
| combined/combined-scoped-callerAdditionalPtr | True | 29/33 | 0/0 |

Finite From statuses below use each context’s Eva export once; helper requirements, inactive behavior and nonterminating/pruned outcomes qualify them.

- independent-Eva/eva-scoped-swapSmall: `{'swapInt16': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 0; nonterminating text False.
- independent-Eva/eva-scoped-dnsMeasure: `{'dnsEncodeName': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 0; nonterminating text False.
- independent-Eva/eva-scoped-encodeEmpty: `{}`; nonvalid/inactive preconditions (including Dead unused calls) 30; nonterminating text False.
- independent-Eva/eva-scoped-encodeMeasure: `{'dnsEncodeName': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 12; nonterminating text False.
- independent-Eva/eva-scoped-encodeRejected: `{'dnsEncodeName': {'Valid': 2}}`; nonvalid/inactive preconditions (including Dead unused calls) 18; nonterminating text False.
- independent-Eva/eva-scoped-parserDepth: `{'dnsParseName': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 2; nonterminating text False.
- independent-Eva/eva-scoped-nameNull: `{}`; nonvalid/inactive preconditions (including Dead unused calls) 8; nonterminating text False.
- independent-Eva/eva-scoped-duplicateZero: `{}`; nonvalid/inactive preconditions (including Dead unused calls) 18; nonterminating text False.
- independent-Eva/eva-scoped-fmtSrvSuccess: `{'dnsEncodeName': {'Valid': 3}, 'swapInt16': {'Valid': 1}, 'swapInt32': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 18; nonterminating text False.
- independent-Eva/eva-scoped-fmtSrvEmptyHostname: `{'dnsEncodeName': {'Valid': 3}, 'swapInt16': {'Valid': 1}, 'swapInt32': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 18; nonterminating text False.
- independent-Eva/eva-scoped-fmtSrvOwnerReject: `{'dnsEncodeName': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 30; nonterminating text False.
- independent-Eva/eva-scoped-fmtSrvHeaderReject: `{'dnsEncodeName': {'Valid': 3}}`; nonvalid/inactive preconditions (including Dead unused calls) 18; nonterminating text False.
- independent-Eva/eva-scoped-fmtSrvTargetReject: `{'dnsEncodeName': {'Valid': 3}, 'swapInt16': {'Valid': 1}, 'swapInt32': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 18; nonterminating text False.
- independent-Eva/eva-scoped-fmtSrvExactFit: `{'dnsEncodeName': {'Valid': 3}, 'swapInt16': {'Valid': 1}, 'swapInt32': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 18; nonterminating text False.
- independent-Eva/eva-scoped-fmtSrvDuplicate: `{'dnsEncodeName': {'Valid': 3}, 'dnsParseName': {'Valid': 1}, 'swapInt16': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 22; nonterminating text True.
- independent-Eva/eva-scoped-fmtSrvMissingInterfaceField: `{}`; nonvalid/inactive preconditions (including Dead unused calls) 48; nonterminating text True.
- independent-Eva/eva-scoped-fmtSrvMissingName: `{}`; nonvalid/inactive preconditions (including Dead unused calls) 48; nonterminating text True.
- independent-Eva/eva-scoped-fmtSrvMissingHostname: `{'dnsEncodeName': {'Valid': 3}, 'swapInt16': {'Valid': 1}, 'swapInt32': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 18; nonterminating text True.
- independent-Eva/eva-scoped-dnsMissingInit: `{'dnsEncodeName': {'Dead': 3}}`; nonvalid/inactive preconditions (including Dead unused calls) 2; nonterminating text True.
- independent-Eva/eva-scoped-dnsOverlap: `{'dnsEncodeName': {'Dead': 3}}`; nonvalid/inactive preconditions (including Dead unused calls) 2; nonterminating text True.
- independent-Eva/eva-scoped-callerAdditionalNull: `{}`; nonvalid/inactive preconditions (including Dead unused calls) 2; nonterminating text False.
- independent-Eva/eva-scoped-callerAdditionalQuestion: `{}`; nonvalid/inactive preconditions (including Dead unused calls) 2; nonterminating text False.
- independent-Eva/eva-scoped-callerAdditionalPtr: `{'dnsEncodeName': {'Valid': 3}, 'dnsParseName': {'Valid': 1}, 'swapInt16': {'Valid': 1}, 'swapInt32': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 10; nonterminating text False.
- independent-Eva/eva-scoped-fmtSrvInvalidOwner: `{'dnsEncodeName': {'Unknown': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 42; nonterminating text False.
- independent-Eva/eva-scoped-fmtSrvInvalidOwnerCapacity: `{'dnsEncodeName': {'Unknown': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 42; nonterminating text False.
- independent-Eva/eva-scoped-fmtSrvInvalidTarget: `{'dnsEncodeName': {'Valid': 3}, 'swapInt16': {'Valid': 1}, 'swapInt32': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 18; nonterminating text False.
- independent-Eva/eva-false-fmtSrvOwnerReject: `{'dnsEncodeName': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 30; nonterminating text True.
- independent-Eva/eva-false-fmtSrvSuccess: `{'dnsEncodeName': {'Valid': 3}, 'swapInt16': {'Valid': 1}, 'swapInt32': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 18; nonterminating text True.
- independent-Eva/eva-false-fmtSrvDuplicate: `{'dnsEncodeName': {'Valid': 3}, 'dnsParseName': {'Valid': 1}, 'swapInt16': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 22; nonterminating text True.
- independent-Eva/eva-false-fmtSrvInvalidOwner: `{'dnsEncodeName': {'Unknown': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 42; nonterminating text True.
- independent-Eva/eva-false-fmtSrvInvalidTarget: `{'dnsEncodeName': {'Valid': 3}, 'swapInt16': {'Valid': 1}, 'swapInt32': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 18; nonterminating text True.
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
- combined-Eva/combined-scoped-duplicateZero: `{}`; nonvalid/inactive preconditions (including Dead unused calls) 18; nonterminating text False.
- combined-Eva/combined-scoped-fmtSrvOwnerReject: `{'dnsEncodeName': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 30; nonterminating text False.
- combined-Eva/combined-scoped-fmtSrvHeaderReject: `{'dnsEncodeName': {'Valid': 3}}`; nonvalid/inactive preconditions (including Dead unused calls) 18; nonterminating text False.
- combined-Eva/combined-scoped-fmtSrvTargetReject: `{'dnsEncodeName': {'Valid': 3}, 'swapInt16': {'Valid': 1}, 'swapInt32': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 18; nonterminating text False.
- combined-Eva/combined-scoped-fmtSrvEmptyHostname: `{'dnsEncodeName': {'Valid': 3}, 'swapInt16': {'Valid': 1}, 'swapInt32': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 18; nonterminating text False.
- combined-Eva/combined-scoped-fmtSrvSuccess: `{'dnsEncodeName': {'Valid': 3}, 'swapInt16': {'Valid': 1}, 'swapInt32': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 18; nonterminating text False.
- combined-Eva/combined-scoped-fmtSrvExactFit: `{'dnsEncodeName': {'Valid': 3}, 'swapInt16': {'Valid': 1}, 'swapInt32': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 18; nonterminating text False.
- combined-Eva/combined-scoped-fmtSrvDuplicate: `{'dnsEncodeName': {'Valid': 3}, 'dnsParseName': {'Valid': 1}, 'swapInt16': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 22; nonterminating text True.
- combined-Eva/combined-scoped-fmtSrvInvalidOwner: `{'dnsEncodeName': {'Unknown': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 42; nonterminating text False.
- combined-Eva/combined-scoped-fmtSrvInvalidOwnerCapacity: `{'dnsEncodeName': {'Unknown': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 42; nonterminating text False.
- combined-Eva/combined-scoped-fmtSrvInvalidTarget: `{'dnsEncodeName': {'Valid': 3}, 'swapInt16': {'Valid': 1}, 'swapInt32': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 18; nonterminating text False.
- combined-Eva/combined-scoped-callerAdditionalNull: `{}`; nonvalid/inactive preconditions (including Dead unused calls) 2; nonterminating text False.
- combined-Eva/combined-scoped-callerAdditionalQuestion: `{}`; nonvalid/inactive preconditions (including Dead unused calls) 2; nonterminating text False.
- combined-Eva/combined-scoped-callerAdditionalPtr: `{'dnsEncodeName': {'Valid': 3}, 'dnsParseName': {'Valid': 1}, 'swapInt16': {'Valid': 1}, 'swapInt32': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 10; nonterminating text False.

Completed combined goals are split by function and behavior in the audit. Overlap is recorded, never summed into a certificate.
Observed native positive runs: `{'positive/original-plain': {'stdout': 'MATRIX4032 READONLY_DUPLICATE1 CALLERS2 CALLER_UNUSED1\nGEOMETRY record10 srv16 header12 service248 priority82 weight84 port86 instance16 interface7736 cache7720 responder560 hostname60 message64 additional1\n', 'sha256': '03f033591451f3fd68750e0e854fec003bca19606a08f5bbb584c52eddf5dfa1'}, 'positive/original-sanitized': {'stdout': 'MATRIX4032 READONLY_DUPLICATE1 CALLERS2 CALLER_UNUSED1\nGEOMETRY record10 srv16 header12 service248 priority82 weight84 port86 instance16 interface7736 cache7720 responder560 hostname60 message64 additional1\n', 'sha256': '03f033591451f3fd68750e0e854fec003bca19606a08f5bbb584c52eddf5dfa1'}, 'positive/repaired-plain': {'stdout': 'MATRIX4032 READONLY_DUPLICATE1 CALLERS2 CALLER_UNUSED1\nGEOMETRY record10 srv16 header12 service248 priority82 weight84 port86 instance16 interface7736 cache7720 responder560 hostname60 message64 additional1\n', 'sha256': '03f033591451f3fd68750e0e854fec003bca19606a08f5bbb584c52eddf5dfa1'}, 'positive/repaired-sanitized': {'stdout': 'MATRIX4032 READONLY_DUPLICATE1 CALLERS2 CALLER_UNUSED1\nGEOMETRY record10 srv16 header12 service248 priority82 weight84 port86 instance16 interface7736 cache7720 responder560 hostname60 message64 additional1\n', 'sha256': '03f033591451f3fd68750e0e854fec003bca19606a08f5bbb584c52eddf5dfa1'}, 'positive/scoped-plain': {'stdout': 'MATRIX4032 READONLY_DUPLICATE1 CALLERS2 CALLER_UNUSED1\nGEOMETRY record10 srv16 header12 service248 priority82 weight84 port86 instance16 interface7736 cache7720 responder560 hostname60 message64 additional1\n', 'sha256': '03f033591451f3fd68750e0e854fec003bca19606a08f5bbb584c52eddf5dfa1'}, 'positive/scoped-sanitized': {'stdout': 'MATRIX4032 READONLY_DUPLICATE1 CALLERS2 CALLER_UNUSED1\nGEOMETRY record10 srv16 header12 service248 priority82 weight84 port86 instance16 interface7736 cache7720 responder560 hostname60 message64 additional1\n', 'sha256': '03f033591451f3fd68750e0e854fec003bca19606a08f5bbb584c52eddf5dfa1'}}`;45 controls. Source-bound fault categories/geometry are in the native audit.
Policy31 and feature15 tests passed with separate contemporaneous captures. Counts: `{'assets': 9978, 'raw': 9548, 'input_manifests': 39, 'closed_manifests': 39, 'reports': 56, 'prior_verified': 158211}`.

# SRV formatter bounded investigation

Primary dns_sd/dns_sd_responder_misc.c:dnsSdResponderFormatSrvRecord:1. One private implementation refinement; no ROOT/shared source or installed model change. Reviewed, accepted and certified remain false. Both fresh final formal modes and the main native matrix have closed with stable inputs. Initial assessment remains historical, not a substitute for either final mode.

The body caches interface->mdnsResponderContext before duplicate scanning. A duplicate avoids hostname and priority/weight/port/output accesses, but not the interface cache read. Nonduplicate processing measures and writes the owner, checks the fixed16-byte SRV header, writes type/class/TTL/priority/weight/port, measures and writes target, then updates rdlength/count/length. Later failures preserve earlier bytes. Arbitrary aliases can change subsequent rereads; no preservation/lifetime bridge is assumed.

The initial matched C/H post stated NOERROR or MSGTOLONG. The repaired matched post adds INVALID_NAME, with no global memory/separation/initialization requirement, bounded assigns, precise From or termination claim. Both retain existing terminates-false/exits-true clauses. Thus NULL, undersized, freed or overlapping native controls are not claimed to be excluded by an unconditional target requirement. Actual helper domains and per-access C validity remain distinct.

Own initial actual RegisterService admission accepts a./_x and a/., whose encoding measure is0. The original formatter nevertheless returns0 with length40 and a root-owner byte; independent native output records preserve that malformed success. Direct cached hostname '.' also yields a missing target with rdlength6; this fixture does not execute SetHostname. One private repair checks zero after each owner and target pass, keeping existing capacity-error precedence. Owner errors leave the packet unchanged; target errors preserve the partial owner/header, with rdlength/count/length not advanced. Sparse Eva contexts omit unused priority/hostname/metadata fields, including a NULL cached responder on owner errors. Native poison is initialized storage and is not an uninitialized-value proof.

The repair adds four checks only in the SRV body plus the matched return-set post. Original, repaired with original contract, and repaired/scoped/control views have exact separate hashes. Helper clauses/loops and public dependencies remain unchanged. The earlier private TXT repair is not present in this snapshot; native full-PTR AdditionalRecords cases append the unchanged TXT body. No previous formatter or allocation theorem is transferred.

Actual main units are dns_sd_responder_misc.c, mdns_common.c, dns_common.c, cpu_endian.c, os_port_none.c and debug.c. Callee-first/SCC schedules retain actual encoder/parser/name/duplicate bodies; libc string/memory specifications remain assumptions. Actual Create/Delete/Send bodies are present for Announcement diagnostics, but udpAllocBuffer/netBufferAt/netBufferSetLength/netBufferFree/udpSendBuffer are declaration-only. Their exact merged contracts are captured, not proved ownership/network providers. The three generated strategy units are explicitly omitted from actual argv; no absent callee-contracts.c is invented as a removed provider.

Current/stale/dropped header-only consumers check both target and helper declarations against actual merged definitions. The stale target is the earlier private two-code post, not a proved public guarantee. Private matched C/H files and an affected-consumer request are not shared publication; central status/publication automation is unavailable and coordinator integration remains separate. Current guidance f444477… is pinned with references. Final independent WP and fresh actual-body Eva-to-WP use the same frozen input set; no saved analyzer states, inlining, Bytes workaround or successful substitute provider.

General target/caller safety, frame, dependency, termination, alias and helper closure remain unresolved where their reports are missing/open. Completed selected schedules overlap and cannot be summed into a certificate. An empty schedule, Dead/inactive property or pruned path is nonpositive. Finite From rows retain per-function statuses and actual reached-helper requirements. Named false controls require their own non-bottom target return, exact source/property/alarm and no preceding invalid diagnostic; wrapped messages are inspected explicitly. Unknown helper conditions remain limitations even when a finite false post is effective.

Main native uses actual six units with no delegating wrappers or excluded backends. Its independent byte serializer covers valid owner/host/priority/weight/port/TTL/cacheflush and capacity/partial-write cases. Readonly duplicate has admitted short SRV rdlength0 and unused NULL cached responder. Two actual AdditionalRecords callers start from full44-byte PTR payloads and end at109bytes, anc1/ar2; a NULL DNS-SD-context case does not reach the target. Native counts represent scenario invocations, not necessarily distinct input values or universal paths.

Separate malformed-name regression adds actual responder registration and core/net noRTOS bodies, with one exact-typed abort-only Goodbye cross-TU exclusion. Direct and actually reached controls check that boundary. No production Goodbye identity, successful provider or general Init/lifecycle/network claim. Real libc linking/symbols and actual-M headers are finite captured ABI/runtime evidence, not exhaustive SDK or portable effective-type/provenance theorems.

Memory controls preserve exact first source frame/hash/line and printed sized access/region arithmetic. NULL diagnostics do not imply a machine access width; readonly SEGV/WRITE prints no sized region. Freed service/context and owner-source/output overlays are captured ABI/effective-type-qualified invalid-memory/helper-domain observations, not demonstrated valid ordinary-caller paths. No network reachability/exploit claim.

Historical preparation failures: an inline metadata producer had a Python whitespace SyntaxError before executing statements. A later corrected-regression metadata producer referenced absent READINESS.json instead of actual IDENTITY.json, then the shell attempted an absent-map runner. Those failures have tool-transcript-only provenance and preserved source/metadata; no standalone contemporaneous capture is reconstructed. No GCC/Frama/native program ran in them, and no successful substantive schedule was repeated to correct metadata.


Closed phase summary (selected schedules overlap; no aggregate proof total):

- combined: 21 commands, 9576 captured inputs; 19 completed nonempty WP exports, 0 successful empty exports, 2 failed/timeout exports.
- independent: 67 commands, 9576 captured inputs; 17 completed nonempty WP exports, 5 successful empty exports, 10 failed/timeout exports.
- native: 237 commands, 9838 captured inputs; 0 completed nonempty WP exports, 0 successful empty exports, 0 failed/timeout exports.

The full per-schedule source-bound statuses, keys, RTE counts, helper/caller requirements, false controls, finite From rows and export differences are in the captured validation. Native main237commands/42actualM sets/six4032-scenario runs/45aborts and separate regression252commands/54Msets/sixbuilds/12aborts are independently audited against raw logs. The primary validated-function-set arrays remain empty; endian and other helper subgoals remain separate exact scopes. Policy31/feature15 results may be claimed only after the separately captured test step succeeds.


# Portable replay

Use a fresh isolated checkout with source/header hashes matching the bundled captured baseline, sibling Common/CycloneCRYPTO/CycloneSSL, the recorded installed inputs, and a fresh local diagnostic profile for `dns_sd/dns_sd_responder_misc.c:dnsSdResponderFormatSrvRecord:1`. All entrypoints derive project root from cwd. Do not copy saved analyzer states or substitute historical exports. If the coordinator already applied the implementation repair, stage the captured baseline for the original control privately and explicitly reconcile the exact repaired-body hash; do not pretend old baseline hashes still match a changed shared tree.

1. `materialize.py --assets ASSETS --expected-views BUNDLED_VIEWS --out FRESH_VIEWS` reconstructs original/repaired/scoped/control views from captured C/H and the exact `contracts.py`/`repair.py`. Original-to-repaired is an implementation change; all later annotation identities use the repaired basis.
2. `setup_portable.py` accepts explicit `--tools`, `--baseline`, `--assets`, `--views`, `--materialization`, `--phase discover|headers|preflight`, `--headers` and fresh `--out`. Reproduce actual-M headers before parsing/strict/preprocessing; keep each capture and exact argv. The historical producer's setup plan is checked against this portable adapter, not rerun under historical paths.
3. `reuse_materialize.py` and `reuse_portable.py` reconstruct current/previous-two-code/dropped target and helper declarations; two constructed callers each compare normalized header imports with actual definition contracts. This checks consumption, not shared publication or callee validity.
4. Native readiness and malformed-name regression use explicit source assets/views/baseline/out. The malformed regression adds actual responder/net units and an exact-typed abort-only Goodbye wrapper; preserve direct/reached controls. Its baseline old-body fixture and repaired regression are separate histories.
5. The final `replay.py` accepts `--tools --baseline --assets --views --headers --preflight --consumption --native-assets --native-headers --resource-boundaries --decision --phase independent|combined --out`. Use one analyzer/prover,90-second wall/1-second solver/par1, Typed model and actual helpers. Final independent and final Eva-to-WP are separate fresh phases. Export-presence and solver-result differences remain fresh evidence, never replaced by historical reports.
6. `native.py` accepts explicit final phase, source, fixture, header and dependency paths. Six original/repaired/scoped plain/sanitized builds use actual bodies without providers. Fresh actual-M sets before/after, strict diagnostics, symbol evidence, independent byte oracle and controls are retained. The generic read-only validator uses actual status/goal identities and permits solver verdict/export variance while enforcing source/profile equality and exact successful independent inventory where available.
7. `expect.py`, `validate.py`, `malformed_audit.py`, `history.py`, `portable_selfcheck.py` and `selfcheck.py` are read-only apart from their fresh output artifacts. Synthetic reader tests are explicitly synthetic and separate from analyzer evidence. Captured policy/feature tests and sealing follow successful closed validation. Current snapshots remain reviewed/accepted/certified=false.

The final publication map pins exact concrete validation/test/seal invocations after raw closure. Substantive FINAL_MAP.json and the native regression MAP.json preserve their exact argv/source/fixture versions; publication and shared acceptance remain separate.

The extra `resource_portable.py --tools --assets --views --preflight --reuse --out` audits the actual parsed Create/Delete/Send definitions and the deeper UDP/NetBuffer declaration-only interfaces. Feed that fresh directory to formal replay, expectation and validation using `--resource-boundaries`. This does not prove resource ownership or networking. The old historical audit accepts a task-layout path; this explicit adapter avoids relying on that historical layout.

`capture_expect.py` exposes all explicit `expect.py` paths plus `--capture`; `validate.py` also needs `--expected --check-wp --out`. The checked-in expected file is source/profile-bound historical inventory only; fresh outcomes and exports are always inspected and reported. `malformed_audit.py` uses `--assets` pointing to the exact malformed-source03 fixture/driver, not the main native matrix assets. Historical preparation-source04 only bound the correct paths after an unexecuted metadata failure.

