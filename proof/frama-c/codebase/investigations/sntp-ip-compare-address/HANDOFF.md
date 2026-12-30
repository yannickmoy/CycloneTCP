# IP address comparator handoff

Guarded readonly first length, conditionally reached second length and matching-family payload. First invalid length leaves second pointer unused; both zero true, mismatches false, IPv4 scalar equality and IPv6 actual memcmp equality. Matched private C/H preserves readonly/self aliases. IPv6 functional equivalence and library call cuts remain open; selected and finite results do not establish complete general closure. Actual SNTP caller separately checked; no network or native ordinary-caller theorem.

Reviewed, accepted and certified are false. No substantive refinement; no production executable/model changes.

Result `/home/moy/framac_parallel_repaired_20261228_082231/worker-sntp/result-ip-compare-address.json` SHA256 `bd668a884ba113b704acc64d2a6d3bf95d3150d82d851db2f9b305d391c7451d`.
Annotation patch `/home/moy/framac_parallel_repaired_20261228_082231/worker-sntp/candidate-ip-compare-address.patch` SHA256 `9ecb22f704b8d852ce3612dc398573bcb409da9e94f72cee93a558f0d100cb4d`.

| Schedule | Completed | Valid / goals | RTE valid / goals |
|---|---:|---:|---:|
| pilot/wp-original | True | 31 / 35 | 19 / 19 |
| pilot/wp-scoped | True | 78 / 83 | 19 / 19 |
| pilot/wp-false | True | 78 / 84 | 19 / 19 |
| pilot/wp-missing_init | True | 77 / 83 | 18 / 19 |
| pilot/wp-missing_valid | True | 77 / 83 | 18 / 19 |
| pilot/wp-missing_second | True | 75 / 83 | 16 / 19 |
| pilot/wp-missing_v4 | True | 77 / 83 | 18 / 19 |
| pilot/wp-missing_v6 | True | 78 / 83 | 19 / 19 |
| pilot/wp-behavior-ipv4 | True | 11 / 11 | 0 / 0 |
| pilot/wp-behavior-ipv6 | True | 10 / 11 | 0 / 0 |
| pilot/wp-behavior-zero | True | 11 / 11 | 0 / 0 |
| pilot/wp-behavior-mismatch | True | 11 / 11 | 0 / 0 |
| pilot/wp-behavior-invalid | True | 11 / 11 | 0 / 0 |
| pilot/wp-posts | True | 5 / 6 | 0 / 0 |
| pilot/wp-frames | True | 50 / 50 | 0 / 0 |
| pilot/wp-rte | True | 19 / 19 | 19 / 19 |
| pilot/wp-fixture-invalidNullSecond | True | 24 / 24 | 0 / 0 |
| pilot/wp-fixture-zeroSparse | True | 26 / 26 | 0 / 0 |
| pilot/wp-fixture-ipv4Equal | True | 31 / 31 | 1 / 1 |
| pilot/wp-fixture-ipv6Equal | True | 16 / 35 | 5 / 6 |
| pilot/wp-caller-sntpClientCheckResponse | False | incomplete export; announced 56 | not reported |
| pilot/wp-caller-requirements-original-sntpClientCheckResponse | True | 3 / 11 | 0 / 0 |
| pilot/wp-caller-requirements-scoped-sntpClientCheckResponse | True | 11 / 23 | 0 / 0 |
| pilot/wp-helper-ipIsUnspecifiedAddr | True | 19 / 24 | 8 / 8 |
| pilot/wp-helper-ipIsMulticastAddr | True | 12 / 12 | 9 / 9 |
| pilot/wp-helper-ipIsBroadcastAddr | True | 7 / 7 | 5 / 5 |
| pilot/wp-helper-swapInt32 | True | 2 / 2 | 0 / 0 |
| pilot/wp-target-library-requirements | True | 0 / 4 | 0 / 0 |
| pilot/wp-caller-fixtures | True | 33 / 63 | 1 / 1 |
| combined/invalidNullSecond-target | True | 44 / 44 | 0 / 0 |
| combined/invalidNullSecond-caller | True | 7 / 7 | 0 / 0 |
| combined/zeroSparse-target | True | 44 / 44 | 0 / 0 |
| combined/zeroSparse-caller | True | 9 / 9 | 0 / 0 |
| combined/ipv4Equal-target | True | 44 / 44 | 0 / 0 |
| combined/ipv4Equal-caller | True | 13 / 13 | 0 / 0 |
| combined/ipv6Equal-target | True | 44 / 45 | 0 / 0 |
| combined/ipv6Equal-caller | True | 9 / 13 | 0 / 0 |
| combined/sntpUnicastMismatch-target | True | 44 / 44 | 0 / 0 |
| combined/sntpUnicastMismatch-caller | True | 8 / 12 | 0 / 0 |

Overlapping independent/selected/helper/caller/control/combined schedules are not an aggregate certificate. Inactive/dead/pruned From rows, missing/empty/failed reports and library/model cuts retain their exact qualifications.

Captured policy31/feature15 passed. Counts: {'assets': 1114, 'raw': 1267, 'input_manifests': 15, 'reports': 39, 'prior_verified': 63298}.

Portable replay and exact publication commands: `/home/moy/framac_parallel_repaired_20261228_082231/worker-sntp/tmp/ip-compare-address/PUBLICATION_PLAN01.json`. Supply fresh baseline/setup/phase/plan paths to the read-only validator, with explicit path mapping when historical plans are retained. Historical solver verdicts are never substituted.

## Scope and limitations

This is one fresh measured dual-IPv4/IPv6 candidate for `ipCompAddr`, with matched private C/H annotations and all executable tokens unchanged. Sixteen requirements distinguish first length, conditionally reached second length, matching IPv4 scalar fields, and matching IPv6 byte arrays. No separation or writability is required; readonly and self-aliasing are retained. The whole second object is unused when the first length is neither0,4nor16. Both-zero and length-mismatch paths leave payloads unused. Full16-byte readability/initialization is required for the actually reached memcmp call, even if a particular native implementation stops early. Object-pointer formation, field validity and byte initialization are separate requirements; no full-padding initialization bridge is introduced.

Five complete/disjoint behaviors state Boolean, IPv4 equality, IPv6 byte equality, zero equality, mismatch FALSE and unsupported-first-length FALSE. These are candidate claims, not all established theorems. Independent target WP exported78/83, including19/19 RTE. Its five open goals are exactly four memcmp validity/initialization preconditions and IPv6 equality. Original target31/35; selected frames50/50, posts5/6 and RTE19/19 overlap the full schedule. Selected non-IPv6 behaviors11/11each and IPv610/11 each have zero RTE. Those schedules do not establish complete universal memory/library closure. Separate native and finite Eva observations cannot fill unproved universal cuts.

Actual IPv6 source expands ipv6CompAddr to osMemcmp/memcmp over sizeof(Ipv6Addr). The captured libc specification remains an assumption. Eva's unsupported logic-function memcmp warning leaves equal/different/self/readonly IPv6 functional results Unknown despite Valid concrete-context library preconditions and non-bottom target result sets. In one original equality context console post wording is invalid while the final seven-field CSV status is Unknown; retain both without calling it an Invalid proof or a concrete output defect. Finite From must be counted only for source-bound active behavior rows and surviving contexts. Inactive Valid rows and pruned ordinary-caller paths are not extra positive branch validations.

Actual sntpClientCheckResponse is included with its unchanged C/H contracts: short length bypasses context; multicast/broadcast short-circuit comparison; mismatch precedes port; matching source/port subsequently reads context.message and packed/endian fields. The separate message argument does not provide that stored packet. General caller full schedule announced56goals then timed out90seconds without JSON. Original/scoped selected requirements3/11 versus11/23 are distinct source-contract obligations. The candidate does not prove ordinary caller storage, lifetime, packet parsing, connection or network delivery. ipIsUnspecifiedAddr19/24 is a related comparison-model diagnostic, not a callee of this target or SNTP caller; actual multicast12/12,broadcast7/7 and swapInt32 2/2 helpers have their own scopes. TCP remains enabled in the inherited profile but no TCP translation unit is selected. Actual generated interface/strategy omissions and unchanged remaining helper assumptions are recorded from argv/profile, not inferred closure.

The named false post is effective only when its exact source/hash/line and invalid alarm accompany the target's own non-bottom exit, all declared requirements at a reached actual callsite are Valid, and no earlier invalid/unknown helper cut masks it. Unreached short or broadcast-bypass controls remain ineffective. Removed requirement WP schedules and Eva memory alarms remain separate: missing-first-init77/83 RTE18/19, missing-first-valid77/83 RTE18/19, missing-second-init75/83 RTE16/19, missing-v4-init77/83 RTE18/19, missing-v6-init78/83 RTE19/19. The last selected WP control is insensitive; its actual Eva/library initialization alarm is retained. No accepted safety guarantee can be inferred from that insensitivity.

Ten fresh source-based Eva-then-WP schedules are separately labeled combined, not independent proof or a disjoint goal partition. They use no saved-state loading. Zero RTE, inactive behavior frames, default behavior, dead rows, actual unproved cuts and solver/export variance remain explicit. No synthetic aggregate certificate is formed. Every completed schedule requires successful exit/no timeout, a nonempty actual JSON export, exact announced cardinality and unique goal/behavior plus function/property identities, strict Boolean passed/Valid agreement, and literal seven-field TSV reconstruction with duplicate multiplicity.

Native scope is four actual original/scoped plain/sanitized comparator builds with an independent unsigned-byte oracle. It covers finite IPv4 pairs, each IPv6 byte position, family-length combinations, sparse early branches, readonly and self aliases. Full initialized-object byte frame observations are separate from sparse result-only checks; sparse observers never copy indeterminate padding. No native ordinary caller, wrapper, successful provider or backend substitute is used. Compiler lowering of memcmp and symbol references are not exhaustive libc/runtime identity. NULL/undersized/freed first or reached second operands are invalid-memory controls, not valid-input production defects. Volatile uintptr_t reconstruction after free and incompatible undersized casts are captured compiler/ABI observations, not portable provenance theorems. False assertions on valid inputs are separate controls. Exact first fault source lines, access widths and allocation offsets come from each raw sanitizer log.

Full project/sibling/task/config/model and actual consumed-header capture includes all751 installed share files and eight resolved executables before/after, with current path/content re-enumeration. Actual-M native/header scope is not an exhaustive SDK, Python-library or runtime environment capture. Measured IPv4/IPv6/TCP/SNTP enabled and noRTOS; absent SNTP/NTP trace macros are not explicit-zero definitions. No profile change, helper-contract removal, executable/model rewrite, init bridge or limit increase occurred. Baseline Typed15second timeout and its own freshly saved-state12-goal combined diagnostic are not substantive certificates; historical other-predicate Bytes baseline qualifications remain immutable.

No substantive refinement is justified by the observed memcmp/Typed obstruction; this batch uses one candidate and retains unresolved general obligations. Preparation-only unexecuted producer syntax/path corrections and their exact versions/lineages are preserved. The first assets producer compile error was tool-visible without a contemporaneous shell error log; later archiving does not manufacture such provenance. Previous Broadcast publication-reader failure and corrected continuation remain in its sealed history. Reviewed, accepted and certified remain false; coordinator integration is separate. No new valid-input production defect is claimed.

## Closed batch observations

Formal103 commands (74Eva,28completed nonempty independent WP plus actualSNTP56announced90s/noJSON); caller fixtures33/63with1/1RTE and selected library requirements0/4. All outcomes retain their own exact goal identities and source scopes.

Native94 commands completed with four processes each observing73728matrix/25length/8sparse/4readonly/5self cases, and22negative processes. Twelve actual-M sets and six preprocessing pairs agree before/after. Modes1/2 give first/second NULL-member UBSan diagnostics; modes3/4 read8bytes startingat0 of1-byte allocations (the region message points to the boundary1byte after start); modes5/6 read8bytesat0 of24-byte freedobjects. Original target lines392/416 and private scoped420/444 differ only through inserted annotations. Modes7–11 are intended assertion failures. No native ordinarycaller or valid-input defect is inferred.

Separate combined schedules (allzeroRTE): invalidNullSecond-target 44/44, invalidNullSecond-caller 7/7, zeroSparse-target 44/44, zeroSparse-caller 9/9, ipv4Equal-target 44/44, ipv4Equal-caller 13/13, ipv6Equal-target 44/45, ipv6Equal-caller 9/13, sntpUnicastMismatch-target 44/44, sntpUnicastMismatch-caller 8/12. Inactive behavior frames remain included in these counts; none is a full independent certificate.

Closed input counts: pilot 8800, native 8448, combined 9868, outer 8038; all751share files stable. No retry, substantive refinement or source/model/config change. Final captured reader and test outcomes are recorded separately by their actual invocations.
