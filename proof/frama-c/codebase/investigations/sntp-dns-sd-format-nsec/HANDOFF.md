# DNS-SD NSEC formatter handoff

Private NSEC formatter implementation repair adds missing bitmap capacity and propagates zero encoding as INVALID_NAME after existing capacity precedence; duplicate path unchanged. Checked bitmap-loop annotations are the second refinement. Matched post-only C/H candidate has three return codes and no new entry/helper requirements. Original, repaired original-contract and scoped obligations stay separate; memory/frame/dependency/termination/helper/caller closure remains unresolved.

Reviewed, accepted and certified are false.
Result `/home/moy/framac_parallel_repaired_20261228_082231/worker-sntp/result-dns-sd-format-nsec.json` SHA256 `b82f0a552271f3266c2e6604d728f5339906ca914dffbd50b5b32fa103523166`.
Implementation and annotation candidate patch SHA256 `954cac69704078d381b07f921790aa1c14f9a5d47de95484eeda6ca949f92e09`.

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
| independent/target-original | False | incomplete/empty; announced 81 | not established |
| independent/target-repaired | False | incomplete/empty; announced 85 | not established |
| independent/target-full | False | incomplete/empty; announced 95 | not established |
| independent/target-posts | True | 1/1 | 0/0 |
| independent/target-frames | True | 1/1 | 0/0 |
| independent/target-rte | False | incomplete/empty; announced 79 | not established |
| independent/target-calls | True | 0/4 | 0/0 |
| independent/target-false | True | 0/1 | 0/0 |
| independent/target-loop-flow | True | 6/8 | 0/0 |
| independent/helper-missingnameinit | True | 38/38 | 37/37 |
| independent/helper-missingseparation | True | 38/38 | 37/37 |
| independent/caller-question-original | False | incomplete/empty; announced 108 | not established |
| independent/caller-question-scoped | False | incomplete/empty; announced 108 | not established |
| independent/caller-question-requires | False | incomplete/empty; announced  | not established |
| independent/fixture-fmtNsecOwnerReject | True | 4/17 | 4/13 |
| independent/fixture-fmtNsecDuplicate | True | 5/15 | 5/11 |
| independent/fixture-callerQuestionNsec | False | incomplete/empty; announced  | not established |
| combined/combined-scoped-swapSmall | True | 2/2 | 0/0 |
| combined/combined-scoped-dnsMeasure | True | 18/18 | 0/0 |
| combined/combined-scoped-encodeEmpty | True | 21/22 | 0/0 |
| combined/combined-scoped-encodeMeasure | True | 19/20 | 0/0 |
| combined/combined-scoped-encodeRejected | True | 19/20 | 0/0 |
| combined/combined-scoped-parserDepth | True | 6/6 | 0/0 |
| combined/combined-scoped-nameNull | True | 3/4 | 0/0 |
| combined/combined-scoped-duplicateZero | False | incomplete/empty; announced  | not established |
| combined/combined-scoped-fmtNsecOwnerReject | True | 96/102 | 0/0 |
| combined/combined-scoped-fmtNsecHeaderReject | True | 89/95 | 0/0 |
| combined/combined-scoped-fmtNsecPayloadReject | True | 87/93 | 0/0 |
| combined/combined-scoped-fmtNsecLogicalOverflow | True | 87/93 | 0/0 |
| combined/combined-scoped-fmtNsecSuccess | True | 85/91 | 0/0 |
| combined/combined-scoped-fmtNsecExactPhysicalFit | True | 85/91 | 0/0 |
| combined/combined-scoped-fmtNsecDuplicate | True | 30/33 | 0/0 |
| combined/combined-scoped-fmtNsecInvalidOwner | True | 96/102 | 0/0 |
| combined/combined-scoped-fmtNsecInvalidOwnerCapacity | True | 96/102 | 0/0 |
| combined/combined-scoped-callerQuestionNull | True | 2/4 | 0/0 |
| combined/combined-scoped-callerQuestionNsec | False | incomplete/empty; announced  | not established |

Finite From statuses below use each context’s Eva export once; helper requirements, inactive behavior and nonterminating/pruned outcomes qualify them.

- independent-Eva/eva-scoped-swapSmall: `{'swapInt16': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 0; nonterminating text False.
- independent-Eva/eva-scoped-dnsMeasure: `{'dnsEncodeName': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 0; nonterminating text False.
- independent-Eva/eva-scoped-encodeEmpty: `{}`; nonvalid/inactive preconditions (including Dead unused calls) 30; nonterminating text False.
- independent-Eva/eva-scoped-encodeMeasure: `{'dnsEncodeName': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 12; nonterminating text False.
- independent-Eva/eva-scoped-encodeRejected: `{'dnsEncodeName': {'Valid': 2}}`; nonvalid/inactive preconditions (including Dead unused calls) 18; nonterminating text False.
- independent-Eva/eva-scoped-parserDepth: `{'dnsParseName': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 2; nonterminating text False.
- independent-Eva/eva-scoped-nameNull: `{}`; nonvalid/inactive preconditions (including Dead unused calls) 8; nonterminating text False.
- independent-Eva/eva-scoped-duplicateZero: `{}`; nonvalid/inactive preconditions (including Dead unused calls) 18; nonterminating text False.
- independent-Eva/eva-scoped-fmtNsecSuccess: `{'dnsEncodeName': {'Valid': 3}, 'swapInt16': {'Valid': 1}, 'swapInt32': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 18; nonterminating text False.
- independent-Eva/eva-scoped-fmtNsecOwnerReject: `{'dnsEncodeName': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 33; nonterminating text False.
- independent-Eva/eva-scoped-fmtNsecHeaderReject: `{'dnsEncodeName': {'Valid': 3}}`; nonvalid/inactive preconditions (including Dead unused calls) 21; nonterminating text False.
- independent-Eva/eva-scoped-fmtNsecPayloadReject: `{'dnsEncodeName': {'Valid': 3}, 'swapInt32': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 21; nonterminating text False.
- independent-Eva/eva-scoped-fmtNsecLogicalOverflow: `{'dnsEncodeName': {'Valid': 3}, 'swapInt32': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 21; nonterminating text False.
- independent-Eva/eva-scoped-fmtNsecExactPhysicalFit: `{'dnsEncodeName': {'Valid': 3}, 'swapInt16': {'Valid': 1}, 'swapInt32': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 18; nonterminating text False.
- independent-Eva/eva-scoped-fmtNsecDuplicate: `{'dnsEncodeName': {'Valid': 3}, 'dnsParseName': {'Valid': 1}, 'swapInt16': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 25; nonterminating text True.
- independent-Eva/eva-scoped-fmtNsecMissingName: `{}`; nonvalid/inactive preconditions (including Dead unused calls) 51; nonterminating text True.
- independent-Eva/eva-scoped-callerQuestionNull: `{}`; nonvalid/inactive preconditions (including Dead unused calls) 0; nonterminating text False.
- independent-Eva/eva-scoped-callerQuestionNsec: `{'dnsEncodeName': {'Valid': 3}, 'swapInt16': {'Valid': 1}, 'swapInt32': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 10; nonterminating text False.
- independent-Eva/eva-scoped-dnsMissingInit: `{'dnsEncodeName': {'Dead': 3}}`; nonvalid/inactive preconditions (including Dead unused calls) 2; nonterminating text True.
- independent-Eva/eva-scoped-dnsOverlap: `{'dnsEncodeName': {'Dead': 3}}`; nonvalid/inactive preconditions (including Dead unused calls) 2; nonterminating text True.
- independent-Eva/eva-scoped-fmtNsecInvalidOwner: `{'dnsEncodeName': {'Unknown': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 45; nonterminating text False.
- independent-Eva/eva-scoped-fmtNsecInvalidOwnerCapacity: `{'dnsEncodeName': {'Unknown': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 45; nonterminating text False.
- independent-Eva/eva-false-fmtNsecOwnerReject: `{'dnsEncodeName': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 33; nonterminating text True.
- independent-Eva/eva-false-fmtNsecSuccess: `{'dnsEncodeName': {'Valid': 3}, 'swapInt16': {'Valid': 1}, 'swapInt32': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 18; nonterminating text True.
- independent-Eva/eva-false-fmtNsecDuplicate: `{'dnsEncodeName': {'Valid': 3}, 'dnsParseName': {'Valid': 1}, 'swapInt16': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 25; nonterminating text True.
- independent-Eva/eva-false-fmtNsecLogicalOverflow: `{'dnsEncodeName': {'Valid': 3}, 'swapInt32': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 21; nonterminating text True.
- independent-Eva/eva-false-fmtNsecInvalidOwner: `{'dnsEncodeName': {'Unknown': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 45; nonterminating text True.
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
- combined-Eva/combined-scoped-fmtNsecOwnerReject: `{'dnsEncodeName': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 33; nonterminating text False.
- combined-Eva/combined-scoped-fmtNsecHeaderReject: `{'dnsEncodeName': {'Valid': 3}}`; nonvalid/inactive preconditions (including Dead unused calls) 21; nonterminating text False.
- combined-Eva/combined-scoped-fmtNsecPayloadReject: `{'dnsEncodeName': {'Valid': 3}, 'swapInt32': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 21; nonterminating text False.
- combined-Eva/combined-scoped-fmtNsecLogicalOverflow: `{'dnsEncodeName': {'Valid': 3}, 'swapInt32': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 21; nonterminating text False.
- combined-Eva/combined-scoped-fmtNsecSuccess: `{'dnsEncodeName': {'Valid': 3}, 'swapInt16': {'Valid': 1}, 'swapInt32': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 18; nonterminating text False.
- combined-Eva/combined-scoped-fmtNsecExactPhysicalFit: `{'dnsEncodeName': {'Valid': 3}, 'swapInt16': {'Valid': 1}, 'swapInt32': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 18; nonterminating text False.
- combined-Eva/combined-scoped-fmtNsecDuplicate: `{'dnsEncodeName': {'Valid': 3}, 'dnsParseName': {'Valid': 1}, 'swapInt16': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 25; nonterminating text True.
- combined-Eva/combined-scoped-fmtNsecInvalidOwner: `{'dnsEncodeName': {'Unknown': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 45; nonterminating text False.
- combined-Eva/combined-scoped-fmtNsecInvalidOwnerCapacity: `{'dnsEncodeName': {'Unknown': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 45; nonterminating text False.
- combined-Eva/combined-scoped-callerQuestionNull: `{}`; nonvalid/inactive preconditions (including Dead unused calls) 0; nonterminating text False.
- combined-Eva/combined-scoped-callerQuestionNsec: `{'dnsEncodeName': {'Valid': 3}, 'swapInt16': {'Valid': 1}, 'swapInt32': {'Valid': 1}}`; nonvalid/inactive preconditions (including Dead unused calls) 10; nonterminating text False.

Completed combined goals are split by function and behavior in the audit. Overlap is recorded, never summed into a certificate.
Observed native positive runs: `{'positive/original-plain/main': {'category': 'positive-main', 'stdout': 'LAYOUT header=12 record=10 service=248 instance=16 serviceName=49 message=64\nMATRIX1080 NULL_INTERFACE1080 INDEPENDENT_SERIALIZER1080\nREADONLY_SHORT_DUPLICATE1\nACTUAL_QUESTION_CALLERS2 UNUSED_NULL_CALLER1\n', 'sha256': 'be5b880a5a618a9f76e82ce7f12bbadbe6de175162871842d9eab2ee757af4eb'}, 'positive/original-plain/capacity-0': {'category': 'positive-capacity', 'stdout': 'CAPACITY fixed=0 mode=0 allocation=1240 prefix=1196 result=0 length=1237 count=9\n', 'sha256': '28f8c48af1c3af29d9b861b19654c31ce7a2d22c33cec8bf308e3d4aced9fb7e'}, 'positive/original-sanitized/main': {'category': 'positive-main', 'stdout': 'LAYOUT header=12 record=10 service=248 instance=16 serviceName=49 message=64\nMATRIX1080 NULL_INTERFACE1080 INDEPENDENT_SERIALIZER1080\nREADONLY_SHORT_DUPLICATE1\nACTUAL_QUESTION_CALLERS2 UNUSED_NULL_CALLER1\n', 'sha256': 'be5b880a5a618a9f76e82ce7f12bbadbe6de175162871842d9eab2ee757af4eb'}, 'positive/original-sanitized/capacity-0': {'category': 'positive-capacity', 'stdout': 'CAPACITY fixed=0 mode=0 allocation=1240 prefix=1196 result=0 length=1237 count=9\n', 'sha256': '28f8c48af1c3af29d9b861b19654c31ce7a2d22c33cec8bf308e3d4aced9fb7e'}, 'positive/repaired-plain/main': {'category': 'positive-main', 'stdout': 'LAYOUT header=12 record=10 service=248 instance=16 serviceName=49 message=64\nMATRIX1080 NULL_INTERFACE1080 INDEPENDENT_SERIALIZER1080\nREADONLY_SHORT_DUPLICATE1\nACTUAL_QUESTION_CALLERS2 UNUSED_NULL_CALLER1\n', 'sha256': 'be5b880a5a618a9f76e82ce7f12bbadbe6de175162871842d9eab2ee757af4eb'}, 'positive/repaired-plain/capacity-0': {'category': 'positive-capacity', 'stdout': 'CAPACITY fixed=1 mode=0 allocation=1240 prefix=1196 result=262 length=1196 count=8\n', 'sha256': 'dd7da7de87f91d6b110e1f33f575415394280800f2e70deaf4a1fc8090d9d772'}, 'positive/repaired-plain/capacity-1': {'category': 'positive-capacity', 'stdout': 'CAPACITY fixed=1 mode=1 allocation=1232 prefix=1196 result=262 length=1196 count=8\n', 'sha256': 'da31afeb4e939e432bff8c43164d514e2ba1f00540146d0bc915b29d59b1f0b8'}, 'positive/repaired-sanitized/main': {'category': 'positive-main', 'stdout': 'LAYOUT header=12 record=10 service=248 instance=16 serviceName=49 message=64\nMATRIX1080 NULL_INTERFACE1080 INDEPENDENT_SERIALIZER1080\nREADONLY_SHORT_DUPLICATE1\nACTUAL_QUESTION_CALLERS2 UNUSED_NULL_CALLER1\n', 'sha256': 'be5b880a5a618a9f76e82ce7f12bbadbe6de175162871842d9eab2ee757af4eb'}, 'positive/repaired-sanitized/capacity-0': {'category': 'positive-capacity', 'stdout': 'CAPACITY fixed=1 mode=0 allocation=1240 prefix=1196 result=262 length=1196 count=8\n', 'sha256': 'dd7da7de87f91d6b110e1f33f575415394280800f2e70deaf4a1fc8090d9d772'}, 'positive/repaired-sanitized/capacity-1': {'category': 'positive-capacity', 'stdout': 'CAPACITY fixed=1 mode=1 allocation=1232 prefix=1196 result=262 length=1196 count=8\n', 'sha256': 'da31afeb4e939e432bff8c43164d514e2ba1f00540146d0bc915b29d59b1f0b8'}, 'positive/scoped-plain/main': {'category': 'positive-main', 'stdout': 'LAYOUT header=12 record=10 service=248 instance=16 serviceName=49 message=64\nMATRIX1080 NULL_INTERFACE1080 INDEPENDENT_SERIALIZER1080\nREADONLY_SHORT_DUPLICATE1\nACTUAL_QUESTION_CALLERS2 UNUSED_NULL_CALLER1\n', 'sha256': 'be5b880a5a618a9f76e82ce7f12bbadbe6de175162871842d9eab2ee757af4eb'}, 'positive/scoped-plain/capacity-0': {'category': 'positive-capacity', 'stdout': 'CAPACITY fixed=1 mode=0 allocation=1240 prefix=1196 result=262 length=1196 count=8\n', 'sha256': 'dd7da7de87f91d6b110e1f33f575415394280800f2e70deaf4a1fc8090d9d772'}, 'positive/scoped-plain/capacity-1': {'category': 'positive-capacity', 'stdout': 'CAPACITY fixed=1 mode=1 allocation=1232 prefix=1196 result=262 length=1196 count=8\n', 'sha256': 'da31afeb4e939e432bff8c43164d514e2ba1f00540146d0bc915b29d59b1f0b8'}, 'positive/scoped-sanitized/main': {'category': 'positive-main', 'stdout': 'LAYOUT header=12 record=10 service=248 instance=16 serviceName=49 message=64\nMATRIX1080 NULL_INTERFACE1080 INDEPENDENT_SERIALIZER1080\nREADONLY_SHORT_DUPLICATE1\nACTUAL_QUESTION_CALLERS2 UNUSED_NULL_CALLER1\n', 'sha256': 'be5b880a5a618a9f76e82ce7f12bbadbe6de175162871842d9eab2ee757af4eb'}, 'positive/scoped-sanitized/capacity-0': {'category': 'positive-capacity', 'stdout': 'CAPACITY fixed=1 mode=0 allocation=1240 prefix=1196 result=262 length=1196 count=8\n', 'sha256': 'dd7da7de87f91d6b110e1f33f575415394280800f2e70deaf4a1fc8090d9d772'}, 'positive/scoped-sanitized/capacity-1': {'category': 'positive-capacity', 'stdout': 'CAPACITY fixed=1 mode=1 allocation=1232 prefix=1196 result=262 length=1196 count=8\n', 'sha256': 'da31afeb4e939e432bff8c43164d514e2ba1f00540146d0bc915b29d59b1f0b8'}}`;37 controls. Source-bound fault categories/geometry are in the native audit.
Policy31 and feature15 tests passed with separate contemporaneous captures. Counts: `{'assets': 10015, 'raw': 9644, 'input_manifests': 40, 'closed_manifests': 40, 'reports': 51, 'prior_verified': 168273}`.

# DNS-SD NSEC formatter: source-bound bounded investigation

The only primary is `dns_sd/dns_sd_responder_misc.c:dnsSdResponderFormatNsecRecord:1`. Endian, name encoder/parser/comparison and duplicate scanner are support dependencies. The only direct actual caller is `dnsSdResponderParseQuestion`; ordinary caller memory, initialization, callback and alias closure remains open. `Create/Send/Delete` definitions and allocator/network declarations retained in the translation-unit boundary audit are not NSEC callees. No prior TXT/SRV formatter or initialization proof is transferred.

The original function ignores interface, checks duplicates first, constructs an eight-byte bitmap then trims it to five bytes, and writes owner/header/payload in stages. A duplicate NSEC record with admitted zero rdlength returns without writes; the native readonly duplicate tests that early path. Capacity errors can leave owner/header writes while length/count remain unchanged. Actual counters are internal host-representation builder fields until later sending. No global memory/initialization/separation entry domain is imposed by the candidate.

Two substantive refinements exhaust this target's budget. The private implementation repair includes the five bitmap bytes in the last capacity test and propagates three zero encoder results as INVALID_NAME, retaining existing first-capacity precedence. A second annotation adds checked bitmap-loop bounds, initialized-byte values, loop frame and variant. Establishment/preservation/frame/variant/RTE obligations remain actual obligations. Neither an invariant nor a bodyless memset contract is an initialized-pointer bridge or a function-termination proof. The public C/H post-only candidate adds INVALID_NAME to the two earlier return codes; it supplies no precise assigns/From, bounded memory domain or termination guarantee. Original, repaired with original contract, and repaired scoped obligations remain distinct. All helper requirements/contracts are unchanged except isolated false and removed-initialization/separation controls.

The correction stores the actual owner encoder result in `n`, replacing its earlier measured value for subsequent payload indexing/capacity. These lengths agree for stable disjoint names. Cross-component source/output aliases can mutate later components, and their behavior is not proved preserved. The third encoder's nonzero length is still not compared with `n`. No assumption or provider is introduced to close those gaps. No further refinement was attempted.

Original capacity evidence independently decodes a manually serialized internal prefix of eight distinct-owner TXT records: 12 + 8×148 = 1196 bytes. In larger1240 storage the old body returns NO_ERROR,length1237,count9. In an exact1232 allocation the actual bitmap copy writes five bytes beginning at1232; the ASan raw source/width/region is preserved. The old guard accounts for only36bytes and admits1196+36=1232 although41bytes are written. The prefix is not generated by actual TXT formatter calls, and actual Create/allocator/network reception is unexecuted. Repaired finite regression checks rejection with unchanged count/length/prefix and the exact permitted partial owner/header writes. This is a local capacity/format finding, not a network reachability claim or allocator theorem.

Separate actual RegisterService admission accepts `a.`/`_x` and `a`/`.`. They are semantically malformed names; the actual encoder returns0. Old NSEC then returns NO_ERROR with malformed length29/root owner, while repaired finite cases return INVALID_NAME,length12 with packet unchanged. This harness uses real RegisterService/StartProbing/noRTOS/helper bodies with one exact-typed abort-only Goodbye cross-TU link exclusion. Direct/reached controls validate that exclusion; positives avoid it. It does not prove production Goodbye identity, general registration/lifecycle/ownership or network behavior.

Final native main fixtures use larger1240 storage for1080 independent byte-oracle cases per build, including capacity boundaries, empty components, TTL0/40/UINT32_MAX and cache-flush0/1/-1. Arbitrary initial offsets with zero counts are body contexts, not all valid populated messages. Two actual ParseQuestion calls select A→NSEC under legacy/nonlegacy ports; a NULL DNS-SD-context case returns without reaching the target. Native unused bytes are poisoned but initialized, unlike sparse Eva inputs. There is no final NSEC native source/output overlap case. Packed/bytearray casts, mmap protections and freed-address integer roundtrips are captured compiler/ABI observations, not portable effective-type/provenance/lifetime theorems. Memory controls are not excluded by an unconditional candidate precondition (none exists).

Actual helpers are available to Eva/From; WP remains modular with existing contracts. Libc memset/memcpy/strlen/memchr/memcmp/strncasecmp specifications remain assumptions. Recursive name comparison fallback, unsupported Typed packed/flexible-array/alignment/union checks, helper call cuts and non-bottom target exits must be inspected per context. A successful selected post or finite From clause does not close helper/frame/RTE/memory/caller obligations. Dead, Unknown, Invalid-or-unreachable and inactive behavior rows remain nonpositive. False-post efficacy requires its own named source/alarm and reachable non-bottom target exit with no prior invalid helper pruning. The absence of that evidence is reported explicitly.

Final fresh combined and independent modes use identical frozen inputs,90s wall/1s prover/par1, no saved states, no Bytes, no provider/inlining substitutions. Completed rc0/no-timeout nonempty JSON schedules alone supply goal counts; empty/failed/missing/partial exports retain bytes and diagnostics. Four-field identity plus unique goal/behavior and strict boolean Valid consistency are checked; exact seven-column TSV bytes, continuations and duplicates are preserved. Selected schedules overlap and cannot be summed as a certificate. Both validated whole-function sets remain empty unless full dependency closure is independently established; this batch does not establish it.

Canonical source/header resolution, candidate revision and affected consumers are recorded. Current/stale two-code/dropped header-only consumers check two constructed callers each; exact effective merged declarations/definitions are audited. This is private reusable materialization, not central catalog publication. The missing central status/publication adapter and coordinator integration remain explicit. Installed inputs include all751 share files and resolved provider/executable hashes; native actual-M sets capture consumed system headers, not an exhaustive SDK or runtime library identity.

Preparation history is immutable: source-only `else1240` and inline `else49` syntax errors have tool-transcript-only historical provenance; an unexecuted wrong-fix-path producer was corrected separately. Native02 readiness stopped after21commands on MAP_ANONYMOUS under C11. Native03 adds only fixture `_GNU_SOURCE`, then captures12new fixture-M sets plus36reused unchanged nonfixture sets, and126fresh checks plus18reused successful nonfixture checks. Historical failed fixture checks remain. Final native builds and all48before/after-M sets are fresh. No completed substantive run was repeated. Root/shared sources, installed models and prior seals are unchanged.

The initial native-source01 replay_native.py was created after its readiness capture closed, then independently pinned before native execution. Readiness did not retroactively capture that later driver. General unsigned offset/length arithmetic including SIZE_MAX is unresolved; near1232 native cases do not establish a global message-length invariant. Historical fixture comments describe preparation chronology; current execution status comes from actual closed logs.

The observed target-frames export is exactly one loop_assigns goal; the function itself has no bounded assigns. Its1/1 outcome is loop-frame evidence only. The selected return-set post also has zero RTE goals. Neither fills the full target95-goal announced/90s missing export.

The observed loop-flow schedule has6/8Valid: bounds establishment/preservation, initialized-byte and byte-value preservation, variant positivity/decrease pass; initialization and byte-value establishment time out. Preservation is conditional on the invariant and does not establish those missing facts. The separate target-call schedule has0/4Valid: memset valid_s and memcpy valid_dest/valid_src/separation remain open. No libc/helper initialization or separation bridge is inferred.

Both actual ParseQuestion full schedules announce108goals and time out without JSON; the selected caller-requires schedule exports zero goals. The absence of declared requirements at these weak interfaces does not establish ordinary caller validity, memory initialization or allocation/lifetime guarantees.

Closed final native03 has281commands/48actual-Msets/16positiveinvocations/37controls and9436stable inputs. Six1080-scenario matrices, six readonly short-duplicate cases, twelve reached ParseQuestion calls and six unused NULL-context calls are finite observations. Repaired capacity results are ERROR_MESSAGE_TOO_LONG262,length1196,count8 in1240and1232allocations; original exact1232 control is WRITE5 at1232. Main control geometry: READ2offset4 from1byte; WRITE1offset13 from12bytes; readonly SEGV with no printed width; UAF READ1offset16 in248-byte service and READ2offset4 in1240-byte packet. Two NULL-member controls per sanitized source version have no machine width inferred. False-oracle aborts are separate.


# Portable source-bound replay

Run from the intended CycloneTCP root with matching sibling Common/CycloneCRYPTO/CycloneSSL. Use a fresh target-only diagnostic baseline/config; no saved-state import. All drivers derive project/sibling roots from cwd. Bundled source snapshots must match the current15C/H baselines or replay must stop and a successor revision must be prepared. Historical absolute paths in raw manifests identify historical evidence, not required fresh-output locations.

1. `materialize.py --assets ASSETS --expected-views SEALED_VIEWS --out FRESH_VIEWS` regenerates original/repaired/scoped/control C/H and checks exact hashes/token bases. These views contain only the NSEC implementation repair; prior private TXT/SRV fixes are not installed.
2. `setup_portable.py --tools TOOLS --baseline BASE --assets ASSETS --views FRESH_VIEWS --materialization FRESH_VIEWS/MATERIALIZED.json --phase discover --out DISCOVERY`; then `--phase headers --headers DISCOVERY --out HEADERS`; then `--phase preflight --headers HEADERS --out PREFLIGHT`. These are49M/49M/106zero-goal/strict/preprocessing checks, not proofs.
3. `reuse_materialize.py --assets ASSETS --views FRESH_VIEWS --stale-contract stale-target-contract.txt --out REUSE`, followed by `reuse_portable.py` discover/check with explicit tools/baseline/reuse/preflight/headers and fresh outputs. Current imports must match; previous two-code target post, reduced helper and dropped imports must be rejected. This is not central publication or accepted helper closure.
4. `resource_portable.py --tools TOOLS --assets ASSETS --views FRESH_VIEWS --preflight PREFLIGHT --reuse REUSE_CHECK --out RESOURCE_AUDIT` records unchanged retained resource bodies/declarations. They are not NSEC callees.
5. The final source02 `native.py` supports fresh `--phase discover` (48Msets), then `--phase check` (144checks), with `--tools TOOLS --baseline BASE --assets NATIVE03_ASSETS --views FRESH_VIEWS --old-headers HEADERS --out OUTPUT`, adding `--headers NATIVE_DISCOVERY` for check. Corrected fixture defines _GNU_SOURCE locally. A fresh replay may execute all48/144; the historical12+36 and126+18 prefix-reuse chronology is preserved only as history.
6. Final source02 `replay.py` takes `--tools --baseline --assets --views --headers --preflight --consumption REUSE_CHECK/CONSUMPTION.json --native-assets --native-headers NATIVE_CHECK --resource-boundaries RESOURCE_AUDIT --decision DECISION --phase combined|independent --out FRESH_PHASE`. Run19combined then31independentWP+31Eva with90s/1s/par1, all actual helper bodies available. No -load/-save/Bytes/inlining. Both final modes must capture identical inputs; keep driver/config/assets fixed.
7. After both close, `native.py --phase native` with the same explicit tools/baseline/assets/views/old-headers, `--headers NATIVE_DISCOVERY --preflight NATIVE_CHECK --formal INDEPENDENT --out NATIVE` executes281commands, with actual48before/after-Msets and original/repaired/scoped builds. No network or allocator provider is supplied. Native output/control counts are checked from actual logs.
8. `validate.py` is read-only apart from its fresh output. Pass explicit `--tools --baseline --assets --native-assets --native-headers NATIVE_CHECK --native-driver FINAL_SOURCE02 --resource-boundaries --views --headers --preflight --consumption --decision --independent --combined --native --expected SEALED_EXPECTED --driver-dir FINAL_SOURCE02 --check-wp check_wp.py --out FRESH_VALIDATION`. The native emitter uses identical GCC/program argv independent of discovery/check metadata directory names. Exact source/config/provider identities and independent goal inventories must match when both exports complete; genuine solver/export-presence variance is reported, not overwritten with historical results. Failed exports never enter strict goal/source parsing.

The separate malformed-source02 driver supports discover/check/native with `--kinds original,repaired,scoped --fixed-kinds repaired,scoped`, explicit assets/views/baseline/old-headers/assessment and fresh outputs. It exercises actual RegisterService admission with a typed abort-only Goodbye exclusion; its results are not merged with the general target proof denominator.

The concrete local publication map binds expectation generation, synthetic parser self-check, fresh zero-goal portable consumption, validation, separate malformed/history audits, contemporaneously captured31policy+15feature tests, seal and postseal. Synthetic parser inputs are labeled and are never analyzer evidence. Current source/loop/helper/model/entry changes require a successor revision and affected final-mode reruns; do not reuse historical outcomes across them. Reviewed/accepted/certified remainfalse; coordinator publication/integration is separate.

