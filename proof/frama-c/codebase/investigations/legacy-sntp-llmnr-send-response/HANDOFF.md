# LLMNR SendResponse handoff

**Investigated; reviewed=false, accepted=false, certified=false.**

Target: `llmnr/llmnr_responder.c:llmnrSendResponse:1`. One approved fixed annotation/formal sequence; no annotation refinement or repeated proof invocation. Native01 stopped before execution; a separate compile-only audit and exact-warning-only native02 driver correction are preserved.

## Final source-bound scope

# Final SendResponse scope

Investigated only: reviewed=false, accepted=false, certified=false. Functional formatting, return, memory, frame/dependency and call-contract evidence; no delivery, authenticity or cryptographic claim. One root-approved fixed candidate01 formal sequence. No annotation refinement or repeated proof stage. Native01 stopped at a strict build gate; a separate approved compile-only diagnostic and mapped exact-warning-only native02 driver correction are preserved. No production executable/model/config change, helper-contract synchronization or imported formatter postcondition.

## Candidate and actual source ordering

Matched C/H annotations add only a normal-return set for qtype outside A/AAAA/ANY: NO_ERROR or ERROR_OUT_OF_MEMORY. Address-question behavior adds no post. No requires, assigns/From, initialization, separation, ownership or allocation-success bridge is added. Original terminates-false/exits-true remain; their proved rows do not establish unconditional termination or no exit. This is a partial functional attempt, not a complete safe public API.

Actual512-byte UDP allocation precedes every interface/destination access. Real OOM leaves those inputs unused. On success, zero-length netBufferAt is dereferenced without NULL checking; its clauses alone do not establish writable header extent/ownership. Raw id is copied without conversion. The hostname encoder's0 return is unchecked; question type/class are converted. ipIsLinkLocalAddr always reads destination, even for unsupported qtype. IPv4 A/ANY and IPv6 AAAA/ANY each scan twice by destination scope, read state before eligible address bytes, and reread hostname for each actual formatter. Formatter errors and partial writes are not rolled back; errors are ignored. Two scope toggles restore the initial scope between families. Answer count gates conversion, ignored SetLength result, actual dump and UDP. UDP rereads destination and interface context. Actual free follows UDP; actual UDP error is returned. No answers returns NO_ERROR after free. qclass affects the question; answer classes are IN. Actual ProcessQuery filters IN/ANY classes.

Source arithmetic under ordinary terminated hostname<=24, stable inputs and one eligible visit/address gives12+26+4+40+3*52=238 within512 requested payload. This is not a public caller/resource/ownership proof or a formatter-error-path proof. Arbitrary destination/interface/cache/buffer aliases, lifetime and helper mutation effects remain open. No restriction was introduced to suppress them.

## Formal results and boundaries

Pilot01 completed72 invocations:15 zero-goal diagnostics,29 Eva contexts and28 WP stages. Twenty-one stages have rc0/exact nonempty JSON; seven90-second timeouts have no JSON: candidate127announced, original124, IPv4/IPv6 formatter47each, UDP122, IPv6 source179, independent target/helper group610. Announced counts are not inventories, and partial console successes are not substituted for missing reports. The group is independent multi-function WP, not saved-Eva proof. Actual goal overlaps are preserved, never summed as a certificate.

Selected no-address post is0/1 with verdict failed: all three configured external prover attempts report Why3 Invalid_argument("unbound variable in of_term"). False-post WP is0/2 with the same model/export error on legitimate and false clauses. It is masked, not an effective WP negative control or a counterexample. JSON prover metadata and console diagnostics remain separately preserved. No speculative alias/domain strengthening was used to evade the model failure.

Original encoder79/83 has RTE37/37, but invariant7/10/11 preservation and variant decrease remain open. IP link-scope17/17 (RTE11/11) checks its original guarded storage/initialization/pure frame, not an added functional range theorem. IPv4 source selection165/165 (RTE115/115) uses its existing stronger domain and scope/prefix-helper contracts, without a functional selection post; it does not discharge the target UDP call. Fresh SetLength110/127 (RTE62/73) is this batch's result, distinct from previous SendQuery's127-announced timeout. Other original allocator/access/free, name parse/compare, UDP/source and formatter gaps remain independently reported. All original C/H/loop clauses and libc/model/callee assumptions stay in force.

Finite fixture WP3/7 has zeroRTE: both return-set assertions and one partial termination row pass; four termination/exit rows remain open. Actual ProcessQuery requirements2/12 (zeroRTE) proves only netBufferAt chunk-count readability and initialization requirements. They are conditional on the earlier netBufferGetLength call requirements, which remain open; the whole-message accessor call passes length, not zero. Metadata/range/payload/parser requirements remain open. No target requires clause was added, so absence of SendResponse call-requirement rows is not caller closure. Actual full ProcessQuery33/77 has RTE29/63; its other four passing goals are the same two accessor clauses plus original trivial termination/exit clauses. General caller parsing/storage/initialization remains unresolved.

## Finite Eva, dependencies and controls

All29 Eva invocations exited0 and exported seven-column properties. Original sparse/readonly/empty/malformed no-address fixtures have Valid return-set assertions; inactive-family state-only fixtures also preserve their intended unused address/context fields. Actual NULLinterface pointer formation &(interface->hostname[0]) is Invalid or unreachable, not merely a later dereference. NULLdestination readability, missing hostname string validity, missing destination-length initialization and missing eligible list-state initialization are Invalid or unreachable. Unknown guard/model/helper rows and pruned/Dead paths remain nonpositive. Native poison-filled fixtures do not establish uninitialized-byte safety; sparse Eva and real OOM observations are separate.

Candidate no-address posts are Valid in intended finite unsupported-type contexts and ordinary no-address dispatch, subject to helper/library paths. Candidate inactiveAny/activeAny also export Valid raw post rows, but qtypeANY makes the behavior guard FALSE: these are inactive/vacuous, not positive return-set validation. Rejected-class ordinary fixture never reaches SendResponse and exports no target post. Actual ordinary A/AAAA/no-address fixtures retain13Unknown rows each; rejected class retains6. Finite active address assertions permit actual NO_ADDRESS or OOM and do not close general network/caller contracts.

Finite false-post Eva makes the false clause Invalid or unreachable while the legitimate return set is Valid; the later fixture assertion is Dead. This reached rejection is separate from masked WP and native wrong-return assertion. No requirement was introduced, so no artificial requirement-removal control is claimed. There is no target assigns/From guarantee to count. Actual helper dependency/frame rows retain Unknowns, notably allocation/access/SetLength/free and encoder preservation; finite surviving-path From rows are listed with all nonvalid/Dead/library qualifications, never treated as complete helper closure.

## Native observations

Native01 stopped before linking or fixture execution. The original socket_misc sign-compare exception was reached, then strict ipv4_multicast compilation rejected ipv4FindSrcAddr:1153:17 (int_t i versus uint_t list->numSources). The socket-only gate stopped without suppressing it. All44 dependency sets were reenumerated and8,032 inputs stayed stable;165commands, no native cases/resource/control observations. A separately approved24-command remaining strict diagnostic closed with8,087 stable inputs:20rc0 and four rc1, identifying only the same candidate socket/IPv4 warning and original/candidate IPv6 ipv6FindSrcAddr:1072:17. Both fixture strict checks passed.

Root approved an exact driver-only native02 correction after reviewing full old/new diff and297 planned commands. It uses unchanged native01 fixture/assets and the same actual-M fixture path as formal/preflight; no formal replay. Strict failures remain unsuppressed and must match full original logs exactly in socket_misc:668, ipv4_multicast:1153 and ipv6_multicast:1072. Builds retain exact converted warning logs; any additional diagnostic is rejected. Final297commands completed with8,034 stable inputs,44actual-M sets before/after,44original/candidate preprocessing comparisons and four symbol maps. Six strict rc1 logs are preserved; all88 object builds passed with only the exact twelve retained sign warnings. No format exception.

Four original/candidate plain/sanitized runs each passed374 finite cases: MATRIX360,UNSUPPORTED5,READONLY2,SPARSE2,CALLER4,CACHE_DEST1. CALLER4 includes three actual A/AAAA/TXT dispatches and one class-rejected no-send case. Per run: ALLOC373,FREE373,ENCODE1237,ENCODE_DEST805,SET185,SCOPE373,UDP185,NOANSWER188,MALFORMED182. These are finite observations, not1496 proof obligations. The independent bounded byte oracle checks raw id, header/response/question/class, eligible record order/address/type/IN-class/TTL and logical length. Malformed encoder0 and ordinary238-byte bound are preserved; spare-tail preservation is not claimed.

Six wrappers delegate actual allocation/free/encoder/length/link-scope/UDP arguments, writes and returns. Actual source-selection errors or invalid-family UDP failure are returned; no successful network provider. The free observer checks the finite initialized logical packet before real free. Same-TU formatter and ProcessQuery→SendResponse calls are not assumed intercepted. Sole excluded ipSendDatagram is abort-only and absent as a real linked symbol. A direct abort control and real IPv4/IPv6 response/UDP paths reach it; no successful return, normal cleanup on abort, checksum theorem or delivery claim.

Each original/candidate view has nine observed aborts: NULLinterface UBSan member formation; NULLdestination UBSan length read; unterminated hostname encoder heap WRITE1 at the first byte past1536-byte real UDP chunk; direct encoder separation-violating stack WRITE1; reached normal return0 followed by deliberately wrong ERROR_INVALID_PARAMETER assertion; direct excluded IP backend; real IPv4 and IPv6 IP-boundary aborts; one-byte destination IpAddr READ8 starting at allocation base and straddling its end by7bytes. The last report's allocation-end address identifies the first inaccessible byte, not the read start. Exact access/region bounds are rederived from raw logs. The unterminated hostname already crosses its25-byte source member before the destination-write witness; it is not a portable defined-prefix/ordinary caller/network-reachability theorem. Direct overlap bypasses the target and violates helper separation. The native wrong-return assertion is separate from literal ACSL false post and masked WP.

Both32MiB child limits retained19,682 actual UDP allocations before four NULL-input qtype OOM observations and one actual ProcessQuery OOM. Counts are environment-specific and may vary on replay; no resource theorem. Native sparse fixtures poison unused bytes and cannot replace Eva uninitialized-field evidence. Read-only interface/destination and a destination in an actual context DNS cache IpAddr are finite cases; packed fixtures/compiler ABI and stable inputs do not establish arbitrary effective-type/provenance/lifetime or alias preservation.

## Exact source, configuration and provenance

The fresh15-second baseline is diagnostic, not a certificate. Original generated callee-contracts.c plus two strategy units are omitted by the actual argv; actual source includes the multicast join bodies/declarations too, preserving contracts referenced by unselected ResponderInit. No inline path, silent helper removal or successful substitute provider. All29 normalized declaration/definition boundaries,42direct C/H dependencies, six annotation-only views, executable token/native preprocessing identities and consumed header differences remain explicit. Historical private SNTP/NTP header annotations stay source-bound and are not accepted as general closure.

Measured IPv4/IPv6, responder/client and DNS/mDNS/NBNS client features remain enabled; actual no-RTOS bodies and allocator backend are captured. Absent trace macros are not explicit zero definitions; actual macro/preprocessing audit eliminates logging in this measured profile. No debug/RTOS/unmeasured feature closure. Typed packed/IpAddr-union, libc/string/locale, allocation/free and backend assumptions remain.

Every phase captures all751 installed share files, resolved executables, project/dependency/config/task/generated sources and path re-enumeration. Native coverage is actual GCC-M consumed headers before/after, not exhaustive SDK/loaded libraries/plugins/compiler subprograms. The preserved first replay.py draft was never executed. replay_headers.py adds only a mandatory native-header manifest and actual-fixture membership/hash validation before formal/native-syntax execution; exact header-only driver delta is retained. Active preflight/formal captures include every discovered native-M file, unlike the older SendQuery preparation defect.

The separate immutable SendQuery provenance supplement documents its old fixture-discovery attribution and28 genuinely absent preparation system headers. All28 were independently captured by that older substantive native run. This task neither rewrites those seals nor retroactively repairs that chronology. Its six supplement anchors and inherited earlier failed-audit old-producer snapshot binding are preserved explicitly. Current-task captures remain current-path stable.

Portable read-only validation pins exact argv, full goal identities, seven-field CSV continuations/duplicates, source/header/config/provider/model identities and actual native control categories, while allowing genuine solver/export variance. It never substitutes historical results. Only complete generated-header include-path and Why3 provider-path lines are narrowly normalized; other bytes/raw/provider hashes remain exact. Tests/history/sealing are separate from fresh proof validation.

Auxiliary initial-formal/native-failure/native-final audits rehashed closed inputs but were not wrapped in separate contemporaneous full captures. The strict-audit summary used inline read-only Python. Their exact producer/output hashes and recorded invocations are qualified in auxiliary-reader-provenance.json, written afterward; no retrospective capture is claimed. Final read-only validation captures its own reader/expectations/assets/raw inputs and independently reconstructs297native argv/44actual-M memberships, six delegates/sole abort symbol binding, warning logs and sanitizer address/width calculations.

## Exact independent, helper and caller WP schedules

| Stage | Passed / exported | RTE passed / exported | Process / announced |
|---|---:|---:|---|
| pilot/independent-send | No nonempty JSON | — | timeout 90 s; 127 |
| pilot/selected-no-address-question | 0/1 | 0/0 | rc 0; 1 |
| pilot/helper-dnsEncodeName | 79/83 | 37/37 | rc 0; 83 |
| pilot/helper-llmnrFormatIpv4AddrRecord | No nonempty JSON | — | timeout 90 s; 47 |
| pilot/helper-llmnrFormatIpv6AddrRecord | No nonempty JSON | — | timeout 90 s; 47 |
| pilot/helper-ipIsLinkLocalAddr | 17/17 | 11/11 | rc 0; 17 |
| pilot/helper-udpAllocBuffer | 4/7 | 2/5 | rc 0; 7 |
| pilot/helper-ipAllocBuffer | 6/9 | 4/7 | rc 0; 9 |
| pilot/helper-netBufferAlloc | 22/35 | 17/25 | rc 0; 35 |
| pilot/helper-memPoolAlloc | 4/6 | 1/2 | rc 0; 6 |
| pilot/helper-memPoolFree | 3/4 | 0/0 | rc 0; 4 |
| pilot/helper-netBufferSetLength | 110/127 | 62/73 | rc 0; 127 |
| pilot/helper-netBufferFree | 9/11 | 0/0 | rc 0; 11 |
| pilot/helper-netBufferGetLength | 24/24 | 9/9 | rc 0; 24 |
| pilot/helper-netBufferAt | 25/39 | 13/19 | rc 0; 39 |
| pilot/helper-udpSendBuffer | No nonempty JSON | — | timeout 90 s; 122 |
| pilot/helper-ipv4SelectSourceAddr | 165/165 | 115/115 | rc 0; 165 |
| pilot/helper-ipv6SelectSourceAddr | No nonempty JSON | — | timeout 90 s; 179 |
| pilot/helper-dnsParseName | 59/72 | 24/30 | rc 0; 72 |
| pilot/helper-dnsCompareName | 55/78 | 26/41 | rc 0; 78 |
| pilot/helper-swapInt16 | 2/2 | 0/0 | rc 0; 2 |
| pilot/helper-swapInt32 | 2/2 | 0/0 | rc 0; 2 |
| pilot/false-post | 0/2 | 0/0 | rc 0; 2 |
| pilot/fixture-callers | 3/7 | 0/0 | rc 0; 7 |
| pilot/general-send | No nonempty JSON | — | timeout 90 s; 124 |
| pilot/affected-caller-requirements | 2/12 | 0/0 | rc 0; 12 |
| pilot/ordinary-caller | 33/77 | 29/63 | rc 0; 77 |
| pilot/target-helper-independent | No nonempty JSON | — | timeout 90 s; 610 |

Completed means rc0/no timeout/exact nonempty schedule, unique goal/behavior plus function/property and strict boolean passed iff verdict valid. Seven-column CSV preserves literal recognized continuation newlines and duplicate rows. Overlapping goals and independent selected scopes are not summed into a certificate. Announced goals without JSON are not inventories. The combined group is independent multi-function WP, not saved-Eva proof.

## Finite candidate dependency/frame observations

| Context | Valid target From | Valid helper From | Valid target frame | Nonvalid / Dead rows |
|---|---:|---:|---:|---:|
| pilot/eva-post-noAddressSparse | 0 | 11 | 0 | 11 / 806 |
| pilot/eva-post-noAddressReadonly | 0 | 11 | 0 | 11 / 806 |
| pilot/eva-post-emptyName | 0 | 11 | 0 | 10 / 833 |
| pilot/eva-post-malformedName | 0 | 11 | 0 | 11 / 828 |
| pilot/eva-post-inactiveAny | 0 | 11 | 0 | 11 / 783 |
| pilot/eva-post-activeAny | 0 | 13 | 0 | 13 / 591 |
| pilot/eva-post-ordinaryNoAddress | 0 | 13 | 0 | 13 / 665 |
| pilot/eva-post-ordinaryRejectedClass | 0 | 3 | 0 | 6 / 909 |

No target assigns/From guarantee was added. These finite helper rows are subject to surviving-path, libc/model/helper assumptions, Unknown/Invalid/Dead rows and inactive/unreached behavior qualifications in the complete reader output.

## Portable replay

From an equivalent CycloneTCP root, preserve the complete private assets and prepared annotation views. Use fresh output directories and execute each retained phase once. The required header manifest pins the actual fixture and every discovered dependency before formal preprocessing.

```sh
python3 ../tmp/llmnr-send-response/baseline-assets/verify_parallel_model_freeze_v3.py --out proof/frama-c/codebase/out-UNIQUE-baseline-all-models -- python3 ../tmp/llmnr-send-response/baseline-assets/run_baseline.py --out proof/frama-c/codebase/out-UNIQUE-baseline
python3 ../tmp/llmnr-send-response/capture_native_headers.py --run proof/frama-c/codebase/out-UNIQUE-baseline --views ../tmp/llmnr-send-response/preparation-views --out proof/frama-c/codebase/out-UNIQUE-native-headers
python3 ../tmp/llmnr-send-response/candidate01-assets/replay_headers.py --run proof/frama-c/codebase/out-UNIQUE-baseline --out proof/frama-c/codebase/out-UNIQUE-pilot --assets ../tmp/llmnr-send-response/candidate01-assets --native-assets ../tmp/llmnr-send-response/native01-assets --native-header-manifest proof/frama-c/codebase/out-UNIQUE-native-headers/header-dependencies-before.json
python3 ../tmp/llmnr-send-response/native02-driver/replay_native.py --run proof/frama-c/codebase/out-UNIQUE-baseline --formal proof/frama-c/codebase/out-UNIQUE-pilot --out proof/frama-c/codebase/out-UNIQUE-native --assets ../tmp/llmnr-send-response/native01-assets
python3 ../tmp/llmnr-send-response/launch_validation.py --baseline proof/frama-c/codebase/out-UNIQUE-baseline --phase pilot=proof/frama-c/codebase/out-UNIQUE-pilot --native proof/frama-c/codebase/out-UNIQUE-native --native-view-phase pilot --out proof/frama-c/codebase/out-UNIQUE-validation --capture-out proof/frama-c/codebase/out-UNIQUE-validation-freeze
```

An alternate selection can be supplied through the formal driver `--baseline-selection`. Read-only fresh validation permits genuine solver/export variance while checking exact source/config/provider/model/header/argv and exported goal identities. History verification, policy tests and sealing remain separate.

Result SHA256: `149a962a2b2e9b27e53c20c67753d047d1de86fd96fd8d23c68b0babafe9c9c6`.
Patch SHA256: `0765bae9ef734cce0ff4bfbb1be0def9be1e088588f348c625a624d4e5e59163`.
Validator SHA256: `89625b8f6c197b8d2e2110cda6b31fb954bba518efc606fff5cdd5c6390eb3af`.
Assets: 97; reports: 23; input manifests: 9; raw files: 2318.
Verified 62838 prior hashes and 9807 current inputs, with exact inherited historical-version binding and separate SendQuery preparation-header supplement. Policy31/31 and feature15/15 passed after substantive captures closed.

Coordinator alone reviews, integrates or assigns another lease.
