# mDNS IPv4/IPv6 address-record investigation

Bounded empty/short-scan formatting candidates; no general API, active duplicate or public-caller certificate. reviewed=false; accepted=false; certified=false.

|Schedule|Valid/total|RTE valid/total|
|---|---:|---:|
|primary/dnsEncodeName|188/191|51/51|
|primary/dnsParseName|93/106|24/30|
|primary/swapInt16|2/2|0/0|
|primary/swapInt32|2/2|0/0|
|evidence/false-mdnsCheckDuplicateRecord|18/21|0/0|
|evidence/false-mdnsEncodeName|180/189|0/0|
|evidence/false-mdnsResponderFormatIpv4AddrRecord|1/5|0/0|
|evidence/false-mdnsResponderFormatIpv6AddrRecord|1/5|0/0|
|evidence/modular-proofLate|37/52|7/12|
|evidence/modular-proofSuccess|33/50|7/10|
|evidence/modular-proofZeroEncoding|23/34|7/12|
|evidence/ordinary-false-separation|0/1|0/0|
|evidence/ordinary-mdnsResponderGenerateIpv4AddrRecords|8/31|6/11|
|evidence/ordinary-mdnsResponderGenerateIpv6AddrRecords|8/31|6/11|

Missing schedules, not certificates:
- primary/mdnsCheckDuplicateRecord: exit=wall_timeout, announced=2094, JSON=False
- primary/mdnsCompareName: exit=wall_timeout, announced=306, JSON=False
- primary/mdnsEncodeName: exit=wall_timeout, announced=4107, JSON=False
- primary/mdnsResponderFormatIpv4AddrRecord: exit=wall_timeout, announced=277, JSON=False
- primary/mdnsResponderFormatIpv6AddrRecord: exit=wall_timeout, announced=277, JSON=False
- evidence/combined-early: exit=wall_timeout, announced=100, JSON=False
- evidence/modular-proofDuplicateUnused: exit=1, announced=None, JSON=False
- evidence/modular-proofEarly: exit=1, announced=None, JSON=False

Domains and limitations:

This is a bounded candidate, not a general formatter, duplicate-scanner, encoder or public-network certificate. Missing JSON, interrupted schedules, partial textual verdicts, selected posts and inventories are never counted as closure. No primary rerun, theorem refinement, model repair or increased budget is used.

Primary scan domain: initialized readable descriptor dnsHeader/length and reached header counters; length at least12; either length exactly12 or all four counts zero. The helper separately admits every length<=12 and arbitrary qdcount, with RR counters required only when qdcount==0. Its instance/service/domain/rdata/rdlength may be unused. Actual duplicates in parseable populated messages are excluded from the primary theorem, including useful NULL-address duplicate returns.

The actual duplicate scanner traverses questions and the sum of answer, authority and additional counters, despite comments referring only to answers. It masks cache-flush before comparing class/type, then compares the actual name; NULL rdata accepts that match without data/length equality. NonNULL data additionally requires equal rdlength and memcmp equality. Malformed-prefix breaks can skip later records. None of these general active scanning paths is certified by the restricted no-active-scan helper contract.

The hostname is a terminated initialized string of at most32 characters in the captured33-byte embedded array. The encoder helper requires the actual empty service and exact .local bytes, optional padded destination, and separation from its three inputs. Actual general dnsEncodeName and dnsParseName contracts, loops/assertions and open obligations remain; helper postconditions are not assumed as independently closed providers. No result or output-initialization bridge is introduced.

Unsigned offset arithmetic is conservatively restricted by offset<=SIZE_MAX-strlen-8-recordSize. Active append offsets require writable padding through offset+strlen+7+recordSize, which can exceed logical capacity1232 even when the real call rejects. This is stronger than ordinary exact-capacity allocations. Length<12 appends, wrap cases, populated active scans and some defined aliases remain excluded explicitly.

Both targets first call the actual duplicate helper, then measure the actual hostname/local encoder, test offset+n, perform a second real encoding, and only then test fixed14/26-byte record capacity. Zero encoding is not treated as an error. On the second failure, name bytes may already have changed while message.length remains unchanged. A zero measurement can allow partial label writes beyond the configured logical capacity before later failure; initialized1400-byte native backing makes those local observations defined, not evidence of out-of-allocation failure or public caller reachability.

Success writes type/class/TTL/rdlength and actual4/16-byte address, optionally sets cache-flush, increments host-order uint16 ancount, then updates length. The address post uses the prestate; source/counter alias is not automatically prohibited because copying precedes the counter write. Explicit writable-tail/input/metadata separation preserves later rereads. Typed packed fields, byte frames, guarded range/base validity and partial initialization remain actual model obligations.

Independent primary/helpers, modular callers, finite actual-body Eva/From and combined saved-context schedules are distinct. Loaded-context results do not replace independent proofs or discharge helper cuts. Dead, Unknown and conditional properties and literal From clauses remain visible. Intended negative-control efficacy requires exit0 plus the named rejected property; candidate-precondition rejection can reflect a stronger domain rather than an actual required-storage defect.

The captured profile enables the actual mDNS responder and both IP families, noRTOS, message1232, hostname32, IPv4 address-list1 and IPv6 list3. The formatter bodies themselves have no per-family disabled branch; family guards occur in Generate callers. No logging or successful backend replacement is introduced; selected actual functions call real libc memory/string operations. Alternative configurations and full public caller chains are unproved.

Initial setup1 failed before analysis because mdns_common.h saw the helper bound before MDNS_RESPONDER_MAX_HOSTNAME_LEN was defined. Candidate2 changes only that helper identifier to literal32, retaining a profile assertion that the real macro equals32. Exact original/C/H/false-view/loop diffs, failed setup and all subsequent diagnostic argv are preserved.

The approved initial ordinary fixtures incorrectly indexed ipv4AddrList[1] under the captured one-slot profile. This was discovered before evidence/native execution. The initial candidate/setup and primary schedule are preserved; the separately reviewed fixture correction uses IPv6 two valid slots in the formal ordinary challenge and native IPv4 one slot plus IPv6 two slots. Three nested primary calls replace the historical planned four, with every used driver/fixture version recorded in the source audit. No positive native evidence is inferred from the rejected fixture plan.

Native data are finite captured GCC little-endian packed-ABI observations with UBSan only, not a protocol-valid membership/response or network-reachability theorem. Early false witnesses do not establish consistency of every active Typed/precondition combination. Active duplicates across all sections and subsequent generator appends are outside the bounded primary domain. Selected definition counts are linkage/selection, not universal execution. Actual declarations/globals and verbatim definitions remain grouped by original TU, with raw preprocessing hashes/diffs and independent string/comment-aware token comparisons. Strict whole-TU statuses remain separate; selected definitions allow only unused-parameter warnings, while fixture syntax also allows unused variables and unused-but-set variables. No format-warning suppression. No portable effective-type/provenance or whole-network theorem follows.

Every substantive phase freezes all751 installed share files, native compiler/system header roots, six resolved executables, source/config/argv and private assets. This is not a full OS/runtime-image freeze. All skipped checks, model warnings and raw failures are retained; Typed only, no Bytes acceptance, assumed initialized/allocated values, successful provider or executable production fix. Checks are functional formatting/memory/dependencies only, with no cryptographic analysis.

|Finite context|Selected property statuses|From statuses|
|---|---|---|
|evidence/eva-proofDuplicateUnused|{'Dead': 651, 'Valid': 98}|{'Valid': 2}|
|evidence/eva-proofEarly|{'Valid': 253, 'Unknown': 4, 'Dead': 524}|{'Valid': 2, 'Unknown': 3}|
|evidence/eva-proofLate|{'Valid': 336, 'Unknown': 4, 'Dead': 453}|{'Valid': 4, 'Unknown': 3}|
|evidence/eva-proofSuccess|{'Valid': 400, 'Unknown': 6, 'Dead': 393}|{'Valid': 6, 'Unknown': 3}|
|evidence/eva-proofZeroEncoding|{'Valid': 253, 'Unknown': 3, 'Dead': 528}|{'Valid': 6, 'Unknown': 2}|
|evidence/ordinary-proofOrdinaryGenerate|{'Valid': 289, 'Unknown': 25, 'Dead': 465}|{'Valid': 3, 'Unknown': 6}|

9 effective intended precondition controls; 2 ineffective/missing controls. Named false-post WP, exit0 Eva and native aborts are classified separately. Actual complete reports have strict passed iff Valid booleans and unique two/four-field identities; all seven CSV fields, continuations, statuses and multiplicities are retained. Genuine solver/status/missing-report variance remains explicit.

The previous LLMNR Init/Query seal is rehashed unchanged.31 policy and15 feature tests passed, with recorded command plan, exit codes and logs. No contemporaneous test-input before/after manifest was captured; the later source audit does not establish such a freeze retroactively. No test rerun or further lease started. Replay uses explicit fresh baseline and phase paths through run_frozen.py. The independent driver is candidate-2/replay.py; the corrected later drivers are fixture-1/evidence.py and fixture-1/native_replay.py. Exact consumed drivers and fixtures are in the execution maps and source audit. replay_validator.py --baseline BASE --primary PRIMARY --evidence EVIDENCE --native NATIVE --reference TASK/replay-expectations.json is read-only and has no central-queue/history/test dependency. The exact three-line generated config relocation is bound to the included source config; other headers stay exact.
