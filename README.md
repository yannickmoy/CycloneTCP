Latest investigation: [Parallel IGMP debug report and group](proof/frama-c/codebase/PARALLEL_IGMP_DEBUG_REPORT_GROUP.md).
Installed-input provenance: [parallel capture qualification](proof/frama-c/codebase/PARALLEL_MODEL_COVERAGE.md).
Proof-model limitations: installed Bytes [aggregate-copy](proof/frama-c/codebase/COPY_MODEL_REVIEW.md) and [128-bit codec](proof/frama-c/codebase/BYTES_CODEC_REVIEW.md) discrepancies.

# CycloneTCP
Dual IPv4/IPv6 Stack

## State of the Frama-C verification

This branch explores proving **absence of runtime errors (RTE)** with ACSL
contracts, Frama-C Eva and WP. The inventory contains **6,613 production function
definitions in 479 C files**. The cumulative records contain **369 independent
WP proofs** and **201 additional Eva+WP successes in generated entry contexts**.
Verification remains incomplete.

The latest [packet-handler investigation](proof/frama-c/codebase/PACKET_NEXT.md)
repairs descriptor initialization requirements, closes the destination-cache
clearer's ordinary WP goals under an explicit local `memset` guarantee, and
validates two bounded NDP dependency contexts. It also expands the packet
calling contexts and records the remaining checksum, callee and union-model
obligations. These targeted results are separate from the historical totals.

A new [complete-codebase Eva-first campaign](proof/frama-c/codebase/EVA_FIRST_CAMPAIGN.md)
has completed its 6,613-function screen. It recorded 244 independent WP success
candidates and 352 additional Eva+WP candidates; scope and callee review is still
required. Follow-up review has so far checked 116 functions with both independent
WP and scoped Eva+WP success: [core/parity/accessor helpers](proof/frama-c/codebase/REVIEW_WAVE1.md),
[no-RTOS lock callers](proof/frama-c/codebase/REVIEW_LOCKS.md), and
[nine CRC helpers](proof/frama-c/codebase/REVIEW_CRC.md),
[28 SDK-backed CRC helpers](proof/frama-c/codebase/REVIEW_SDK_CRC.md), and
[nine IPv4/IPv6 candidates](proof/frama-c/codebase/REVIEW_IP_ACCESSORS.md), and
[four CoAP client helpers](proof/frama-c/codebase/REVIEW_COAP_ACCESSORS.md), and
[three further CoAP helpers](proof/frama-c/codebase/REVIEW_COAP_REMAINING.md), and
[the blocked-case investigation](proof/frama-c/codebase/BLOCKED_INVESTIGATION.md).
The CoAP review also records nine ordinary context-only successes, including
complete caller/callee checks in the saved Eva contexts. These source-bound records
overlap the historical results and are not added to the totals below. Further
individual investigations remain open; LEANin includes the latest reviewed techniques. The campaign also
records its range repair, runner corrections and
[four STM32MP13 leaf proofs](proof/frama-c/codebase/EVA_FIRST_MP13.md).

The first blocked-case investigation reviewed 20 of the original 595 functions.
The [shared-blocker follow-up](proof/frama-c/codebase/SHARED_BLOCKERS_R2.md) now
retries all remaining 575 and accepts **152 more from that original set**, leaving
**423 unresolved**. It also verifies one supporting PHY reader outside the set.
The 153 new context results comprise **three ordinary contexts** (`socketBind`
and the MAC/EUI-64 parsers) and **150 conditional contexts** for interrupt/SPI
callbacks and MMIO-backed PHY bodies. No new independent WP proof is accepted.
The `socketBind` candidate is applied to production. The follow-up also repairs
23 signed-shift expressions in 20 drivers and records a new Frama-C reproducer.

The follow-up queue contains **309 reviewed functions**: 116 ordinary
independent/context, 13 ordinary context-only, 11 conditional independent/context,
and 169 conditional context-only. The bounded 575-function screen is diagnostic;
its raw outcomes are not automatically accepted. The report includes assumptions,
remaining clusters, the incremental patch and CLI/GUI replay commands.

The [register-filter follow-up](proof/frama-c/codebase/DRIVER_FILTER_CONTRACTS.md)
adds eleven **conditional** independent WP and Eva+WP successes: 151/151 independent
goals per function and all 98 combined target-body properties Valid. Explicit
peripheral mappings remain platform assumptions. These results are separate from
the ordinary follow-up successes and the historical cumulative totals.

Four [STM32 filter functions](proof/frama-c/codebase/STM32_FILTERS.md) additionally
pass Eva+WP under explicit register mappings: 169/169 WP goals and all 126 body
properties per function. Independent WP remains incomplete on initialization
obligations. Each SDK, both trace settings, and the dependency clauses were checked.

[Thirteen additional register filters](proof/frama-c/codebase/FILTER_REGISTER_FAMILY.md)
now pass the same conditional Eva+WP review. This completes the 28-function CRC-caller
cluster: eleven have independent and context proofs, seventeen have context proofs
only. Independent initialization obligations remain unresolved for the latter group.

The newer [IPv4/IPv6 proof-pattern replay](proof/frama-c/codebase/IP_LESSONS_RETRY.md)
adds **nine independent WP successes** (including two feature-disabled fallback
bodies) and **23 additional Eva+WP context successes** among 164 previously
unresolved entries. **132 remain unresolved: 45 IPv4 and 87 IPv6.** The report
includes the incremental annotation patch, context/callee limits and GUI commands.
Executable production C is unchanged by this pass. These source-bound results
are reported separately from the historical cumulative index and tables below.

<!-- completion-pass-current -->
The [broad retry](proof/frama-c/codebase/BROAD_RETRY_RESULTS.md) completed all
**6,250 selected attempts**, with final input and artifact checks passing.
Review adds **178 context-only successes and no new independent proofs**.
Of those new contexts, 160 exercise empty callbacks or constant-return bodies;
the other 18 cover arithmetic helpers and field accessors/setters. These are
proofs for the recorded configurations and entry contexts, not full driver or
protocol verification. The earlier [completion refinements](proof/frama-c/codebase/COMPLETION_PASS.md)
added three independent proofs and 17 context-only successes.
<!-- /completion-pass-current -->

The [propagated-precondition follow-up](proof/frama-c/codebase/IPV4_PROPAGATED_PRECONDITIONS.md)
proves `autoIpStop` (22/22 WP goals) and `ipv4TrapIgmpPacket` (24/24), with
Eva+WP confirmation. It preserves the null-context path, specifies the fields
actually accessed, and checks the real lock/endian helper bodies. At that stage IPv4 had
51 functions without either accepted proof. Executable C is unchanged.

The [recursive parent-chain follow-up](proof/frama-c/codebase/NIC_PARENT_PREDICATE.md)
proves `nicGetPhysicalInterface` (63/63 independent WP obligations; 41/41 target
properties Valid with Eva+WP). Its contract keeps reachable parents in the original
interface pool and requires null-or-object pointers. Cyclic chains remain allowed
because the loop is bounded by the interface count. Executable C is unchanged.

The initial all-function expansion gave all 6,613 definitions an existing or newly added candidate contract:
380 existing contracts were preserved, 483 new candidates have empty write
frames, 230 have parameter write frames, and 5,520 explicitly leave effects
unresolved. These are unconditional annotations, not new proof certificates.
See the [all-function contract report](proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md)
for the inference limits, validation and replay commands.

The [targeted contract refinement](proof/frama-c/codebase/CONTRACT_REFINEMENT.md)
adds parameter validity/initialization requirements, initialized-output guarantees,
bounded write frames and loop annotations to 36 functions. Among 37 replayed
functions, 18 close their own independent WP goals; 14 also have their selected
callee dependencies proved, including 13 new accepted successes. Four caller
results remain conditional. `coapGetType` adds a generated-context Eva+WP success.
Executable C is unchanged by this refinement. The earlier
[targeted retry](proof/frama-c/codebase/TARGETED_CONTRACT_RETRY.md) is retained
as historical evidence.

A [buffer-predicate follow-up](proof/frama-c/codebase/BUFFER_PREDICATES.md)
factors shared chunk properties into five predicates. `netBufferAt` still proves
all 43 selected obligations. A subsequent [assertion diagnostic](proof/frama-c/codebase/IPV4_HOLE_ASSERTIONS.md)
proved 17/18 obligations for `ipv4FindHole`. The latest [initialized Eva context](proof/frama-c/codebase/IPV4_HOLE_EVA_CONTEXT.md)
constructs the fragment and chunk storage and lets Eva analyze the real
`netBufferAt` body. Eva proves both initialization assertions, and Eva+WP
validates all 23 target properties. Independent WP remains at 21/23 for
`ipv4FindHole`; `netBufferAt` reproves 43/43. This adds one context-only success.
The analogous [IPv6 context](proof/frama-c/codebase/IPV6_HOLE_EVA_CONTEXT.md)
validates all 14 target properties for `ipv6FindHole` with Eva+WP; independent
WP remains at 14/15. Neither context changes production C or contracts.
The [explicit dependency follow-up](proof/frama-c/codebase/EXPLICIT_FROM.md)
adds `\from` clauses to two LLDP/Modbus helper contracts. Their independent
proofs remain complete, and `modbusClientParseExceptionResp` gains an Eva+WP
context success. The [LLDP context investigation](proof/frama-c/codebase/LLDP_FIELD_INITIALIZATION.md)
then replaces whole-structure initialization requirements with initialization
of the field read. Eva now reaches both paths; independent WP improves to
17/18. That historical combined run required unestablished separation hypotheses.
The completion pass adds the separation precondition and records an accepted
Eva+WP context proof for the LLDP MIB caller.

This summary covers records through commit `11cf0deb`, the subsequent socket-contract
regressions, the targeted retry, contract refinement, buffer predicates and the IPv4/IPv6 hole initialized-context replays and explicit dependency follow-up, followed by the completed completion-pass cohorts and the reviewed broad retry. It combines source-bound
results from successive, sometimes differently configured runs; it is **not a
fresh verification of the entire checkout or a composed whole-stack theorem**.
The broad retry updates failure diagnostics; earlier source-bound successes are retained when a bounded replay is inconclusive, with their original evidence identified.
The [complete function index](proof/frama-c/PROVED_FUNCTIONS.md) identifies every
recorded success and its evidence. The [machine-readable summary](proof/frama-c/proof-status.json)
records provenance, counts and the annotation census.

| Scope | Inventoried functions | Independent WP | Additional Eva+WP only | Neither independent WP nor combined proof |
|---|---:|---:|---:|---:|
| `core` | 395 | 137 | 0 | 258 |
| `ipv4` | 110 | 57 | 2 | 51 |
| `ipv6` | 172 | 52 | 4 | 116 |
| Other directories | 5,936 | 123 | 195 | 5,618 |
| **Total** | **6,613** | **369** | **201** | **6,043** |

**Independent WP** means a fresh WP process proves the function under its
contracts without importing Eva's results. Qed, Alt-Ergo, Z3 and CVC5 are used;
“WP alone” does not mean Qed alone. Eva may have run beforehand for diagnostics.
Examples include socket option accessors, `macAddrToEui64`, `ipv4CompPrefix`,
`ipv4CheckDestAddr`, `ipv6GetCommonPrefixLength`, `ipv6CompPrefix`,
`ipv6FindSrcAddr`, `ndpAddOption`, `mibTestAndIncSpinLock` and `snmpDecodeInt32`.
The 123 successes outside core/IP comprise 35 MIB, 12 HTTP, 12 MQTT-SN,
10 NTS, 10 Modbus, nine MQTT, seven CoAP, five FTP, seven SNMP, five WebSocket,
four SMTP, two each IGMP/MLD/LLDP and one driver function. These include small
accessors and selected disabled-trace bodies, not complete implementations of
those protocols.

**Additional Eva+WP successes** now comprise 201 functions, including 149 driver
helpers/callbacks, 13 MQTT-SN, eight CoAP, eight MIB and six IPv4/IPv6 functions.
The [function index](proof/frama-c/PROVED_FUNCTIONS.md) lists all identities and
records. WP loads the saved Eva state and closes the remaining function
obligations. These results cover the recorded entry contexts, which restrict
storage layouts, pointer graphs and aliasing; independent full-contract proofs
remain unresolved. Feature-disabled bodies and empty hardware hooks do not
establish correctness of enabled implementations or hardware behavior.
Function entry requirements and generated wrapper-call obligations are reported
separately. Context success is not a proof that every caller satisfies the contract.

Three further functions—`tcpGetOption`, `tcpAddOption` and
`tcpUpdateSackBlocks`—have **Eva-only RTE results in specialized TCP harnesses**.
Those checks exclude frame and termination obligations. They remain in the
258 core functions without an independent or combined proof and are not added
to either success column. See the [scope distinctions](proof/frama-c/codebase/EVA_LOCAL_REPLAY.md).

### Remaining proof work

**6,244 functions lack an independent WP proof**, including the 201 context-only
successes. The completed broad retry, two-function precondition follow-up and
recursive parent-chain proof give the following independent-proof outcomes after dependency review:

| Category | Functions | What prevents an accepted proof |
|---|---:|---|
| Callee/model blockers (`blocked`) | 2,637 | Missing callee contracts or effects, unknown callbacks, or model hypotheses requiring justification |
| Compilation prerequisites still missing | 1,302 | Vendor SDK files, device definitions, interrupt/compiler settings or other target-environment requirements |
| Wall-clock timeout | 1,716 | The attempt exhausted its budget; this does not establish that the obligations are false |
| Incomplete/invalid proof report | 516 | 407 lack required function/RTE coverage; 109 lack a unique WP schedule |
| Completed attempt with unproved goals or warnings | 24 | Obligations or frame/model warnings remain |
| Excluded by the selected configuration | 9 | The function was not present in the compiled profile |
| Tool error | 33 | Analysis did not complete successfully; open-ended frames are among the causes |
| Conditional modular caller proof | 7 | All local WP goals close, but selected callee contracts remain unproved |
| **Total without independent proof** | **6,244** | |

All 792 functions in the 55 previously prepared SDK profiles were included in
the retry. They are no longer classified as awaiting a first proof attempt.
See the [completed retry report](proof/frama-c/codebase/BROAD_RETRY_RESULTS.md)
for raw counts, acceptance decisions and remaining work.

These are analysis outcomes, **not counts of bugs**. Historical blockers have not
all been rerun under the latest warning policy. In particular, a “not yet
implemented” warning alone no longer rejects a run; goal status, coverage and
other substantive diagnostics still matter. The 792 SDK functions previously
belonged to the compilation-error category; parsing them does not establish RTE
safety. See the [SDK report](proof/frama-c/codebase/SDK_DEPENDENCIES.md).

The [Auto-IP state-change attempt](proof/frama-c/codebase/AUTO_IP_CHANGE_STATE.md)
adds conditional lock/context requirements and a no-callback effect contract;
the application callback remains unspecified. The [Bytes+raw multicast retry](proof/frama-c/codebase/IPV4_DROP_BYTES_RAW_RETRY.md)
completes 17/26 independent goals but leaves the parent-chain call requirement
Unknown with Eva+WP. Neither result adds a complete proof.

The main specification work clusters around:

- **Packet buffers, caches and fragment lists:** allocation/lifetime, initialized
  regions, linked-list structure, ownership and deallocation effects. Cyclic lists
  need a real structural restriction before a terminating loop variant is justified.
- **Socket/protocol state machines and multicast updates:** contracts for callees,
  callbacks and state changes; effects that preserve loop invariants and establish
  decreasing iteration measures.
- **Byte-oriented library operations and formatting:** initialization across union
  views, separation/provenance, formatter output bounds and initialized strings.
  `httpClientSetContentLength` remains here despite its buffer fix.
- **Hardware and platform interfaces:** correct machine descriptions and models
  for registers, interrupts, DMA, RTOS behavior and concurrency.

The latest [IPv4/IPv6 timeout replay](proof/frama-c/codebase/IP_WALL_TIMEOUT_REPLAY.md)
proved 24 of 41 selected functions independently, including 20 new successes.
Its 17 remaining independent failures are individually explained there: cache
flushing, fragment-hole operations, multicast membership/state derivation,
IPv6 address removal, string conversion and the two context-only successes.
Across all IP records, **175 of 282** still lack independent proofs; the
[IP GUI index](proof/frama-c/codebase/GUI_UNRESOLVED_IP.md) is the earlier
177-function snapshot. `ipv6GetAddrScope` and `ipv6GetMulticastAddrScope` have
since been proved by the contract refinement.

### Executable fixes made during verification

The eleven earlier function repairs below are joined by
[MAC-byte packing](proof/frama-c/codebase/MAC_BYTE_SHIFT_REPAIR.md) and
[MAC-word packing](proof/frama-c/codebase/MAC_WORD_SHIFT_REPAIR.md) repairs in
234 driver functions: 436 explicit unsigned casts across 143 files. A subsequent
[SPI-byte shift repair](proof/frama-c/codebase/SPI_BYTE_SHIFT_FIX.md) adds 23 casts
in 20 drivers, preventing the same promotion error on callback results. Other production
changes are ACSL annotations and annotation guards, apart from the added POSIX
filesystem configuration headers. Contracts were widened where fixes removed
the need for numeric input restrictions; pointer and storage requirements remain.

| Function(s) | Applied fix | Recorded validation |
|---|---|---|
| `socketSetIpv6DontFragOption` | Set `ret = SOCKET_SUCCESS` on the successful update path, avoiding an uninitialized return | Independent WP and native regression |
| `socketSetTcpKeepIdleOption`, `socketSetTcpKeepIntvlOption` | Reject negative or excessive seconds before multiplying by 1,000 | Independent WP and native boundary regressions |
| `socketSetSoSndTimeoOption`, `socketSetSoRcvTimeoOption` | Validate seconds/microseconds and the signed millisecond limit before conversion; preserve the field on error | Independent WP and native boundary regressions |
| `tcpAddOption` | Reject payload lengths whose two-byte option prefix would overflow the length field | Eva harness and exhaustive length/offset native regression |
| `ipv4CompPrefix` | Use unsigned literals in the prefix-mask shift expression | Independent WP and UBSan boundary regression |
| `mibTestAndIncSpinLock` | Test `INT32_MAX` before incrementing and wrap to zero without signed overflow; preserve negative-value normalization | Independent WP and ASan/UBSan regression |
| `snmpDecodeInt32` | Accumulate in `uint32_t`, then convert with a representable signed expression, avoiding shifts of negative signed values | Independent WP and ASan/UBSan boundary/reference regressions |
| `httpClientSetContentLength` | Replace the 11-byte buffer with `sizeof(size_t) * CHAR_BIT + 1` bytes | Native ASan/UBSan regression passes; proof remains unresolved |
| `netGenerateRandRange` | Handle `[0, UINT32_MAX]` directly, avoiding a wrapped zero divisor | 57 UBSan boundary cases; local WP and scoped Eva+WP, with callee limits documented in the [repair report](proof/frama-c/codebase/RAND_RANGE_REPAIR.md) |
| 104 driver functions packing MAC bytes | Cast the byte to `uint32_t` before shifting by 24, avoiding overflow after promotion to signed `int` | All 256 byte values under UBSan; standalone arithmetic WP proof; modeled driver Eva diagnostic; 36 changed files compile/parse, 28 retain the same missing-header failures |
| 130 driver functions packing MAC words | Cast the 16-bit word to `uint32_t` before shifting by 16 | All 65,536 values under UBSan; standalone arithmetic WP proof; four overflow warnings removed in a modeled STM32F4 context; 39 files compile/parse, 43 retain identical build errors |
| 23 SPI register-read expressions in 20 drivers | Cast returned bytes to `uint32_t` before shifting by 24 | Actual KSZ8563 body: UBSan failure before repair, all 256 high-byte values pass after; all 20 units compile/parse and match the pinned baseline |
| Third unicast filter in ESP32, M467, M5531 | Use word 1 of address 3 instead of word 2 of address 1 | [393,216 regression cases pass](proof/frama-c/codebase/MAC_THIRD_ADDRESS_REPAIR.md); four extracted RTE goals Valid, arithmetic postcondition unresolved; M467 compiles/parses, two SDK header blockers remain |

A separate proof-oriented [refactoring of `ipv4FindHole`](proof/frama-c/codebase/IPV4_HOLE_BYTE_ASSERT.md)
names the `netBufferAt` result in a local `tmp` so assertions can inspect it
before the return. The call and returned value are unchanged, and the recorded
GCC `-O2` function assembly is identical. This refactoring is pinned separately
from the runtime-error fixes above.

Exact changes and replay instructions are in the [six core fixes](proof/frama-c/core/FINDINGS.md),
[IPv4 prefix fix](proof/frama-c/codebase/PREFIX_FIX.md) and
[three later runtime fixes](proof/frama-c/codebase/RUNTIME_FIXES.md).
The latter also corrects the HTTP **proof profile** to use the Linux 64-bit
`size_t`/printf ABI; that is separate from the production buffer change.
`config/fs_port_config.h` and `config/fs_port_custom.h` select the Linux/POSIX
filesystem backend for compilation. The pinned
[approved baseline](proof/frama-c/approved_baseline.py) distinguishes these
authorized changes from annotation-only edits.

The earlier [range finding](proof/frama-c/codebase/rand-range-finding.json) is
retained as historical evidence. Its [full-width repair](proof/frama-c/codebase/RAND_RANGE_REPAIR.md)
is now applied and pinned in the approved baseline; it does not exclude the
failing interval by adding a precondition. These source-bound follow-up results
have not been merged into the cumulative proof totals above.

### Annotations added

In the cumulative index's census, relative to upstream `28b61194` (which contains
no ACSL comment markers), the production C/header sources contained
**12,742 annotation comments across 912 files**
(77,467 physical comment lines), with **29,020 clause/declaration/directive occurrences**:

| Category | Added |
|---|---:|
| Preconditions (`requires`) | 1,473 |
| Write frames (`assigns`, excluding loop frames) | 1,885 |
| Postconditions (`ensures`) | 489 |
| Loop invariants | 187 |
| Loop write frames (`loop assigns`) | 89 |
| Loop variants | 101 |
| Intermediate assertions (`assert`) | 109 |
| Termination clauses (`terminates`) | 12,203 |
| Program-exit clauses (`exits`) | 12,169 |
| Named behavior declarations | 101 |
| Behavior assumptions (`assumes`) | 103 |
| Complete-behavior declarations | 50 |
| Disjoint-behavior declarations | 50 |
| Eva partition directive (`split`) | 1 |
| Predicate definitions (`predicate`) | 7 |
| Inductive predicate definitions (`inductive`) | 1 |
| Inductive cases (`case`) | 2 |
| **Total** | **29,020** |

The newer [IPv4/IPv6 pass](proof/frama-c/codebase/IP_LESSONS_RETRY.md#patch-and-annotation-counts)
reports its annotation changes separately from this historical census.
The [register-filter follow-up](proof/frama-c/codebase/DRIVER_FILTER_CONTRACTS.md)
also gives its separate net counts, including 198 preconditions, 55 loop invariants
and 33 intermediate assertions across eleven C/header pairs.
The [STM32 filter follow-up](proof/frama-c/codebase/STM32_FILTERS.md) adds separate
net counts of 168 preconditions, 28 loop invariants and twenty assertions across
four more pairs, with full clause counts in its report.
The [additional thirteen filters](proof/frama-c/codebase/FILTER_REGISTER_FAMILY.md)
add 516 preconditions, 86 loop invariants and 65 assertions, with the remaining
clause categories counted separately in that report.
The [enabled CoAP notification setter](proof/frama-c/codebase/REVIEW_COAP_REMAINING.md)
adds two preconditions, twelve postconditions and explicit behavior/dependency
clauses across its declaration and definition, with full net counts in its report.

This is a lexical source census before preprocessing: each clause keyword or
declaration counts once, including separate header declarations, conditional
branches and candidate contracts in unproved functions. It is not a count of
proved properties or annotated functions. Dependency (`\from`) parts are
counted with their `assigns` clauses. It excludes generated RTE checks,
`proof/` harnesses/strategies/library models, and external dependencies. No axioms
or lemmas were added to these production annotations. Per-file counts and hashes
are in [proof-status.json](proof/frama-c/proof-status.json).

The census includes the 11 default-enabled, body-refined
[`socket_misc.h` contracts](proof/frama-c/codebase/SOCKET_GENERATED_SPECS.md).
Their read-only multicast helpers have empty write frames, and the two existing
event getter/unregister proofs pass after moving their contracts into the header.
The remaining checks are partial and add no new accepted function proofs.

The broad expansion contributes 6,233 definition contracts and 5,923 header
contracts. Most are partial: `terminates \false` supplies no termination
guarantee, `exits \true` permits program exit, and an omitted `assigns` leaves
effects unresolved. The annotation count therefore measures specification
coverage and scaffolding, not verified guarantees.

The [shared-blocker annotation count](proof/frama-c/codebase/shared-blockers-r2-annotation-counts.json)
records this follow-up separately: 944 requirements, six guarantees, 308 function
frames, 304 termination and 304 exit clauses, 194 `calls`, 209 assertions, 20 loop
invariants, four loop frames and two variants. Counts include header/definition
copies and conditional branches; inactive-model `assert \true` placeholders are
included. These are additions to a source snapshot, not new proof-goal counts.

### Bugs encountered in Frama-C

The [memset initialization investigation](proof/frama-c/bugs/memset-initialization/README.md)
isolates a missing initialized-byte postcondition in the standard library model
on Frama-C 33 and 34. It includes a real C-loop comparison, a partial-write
negative control, and a local filing draft. The local string model now states
this guarantee explicitly; proofs using it retain that library-model assumption.

The [direct-pointer dependency reproducer](proof/frama-c/bugs/from-direct-pointer/README.md)
compares From validation of direct dependencies, redundant indirect copies and a
negative control on Frama-C 33 and 34. The redundant form validates the reduced
case and selected parser/cache contexts; the local draft distinguishes this
validator issue from genuinely missing data dependencies.

The [Eva inlining investigation](proof/frama-c/bugs/eva-inline-pre/README.md)
compares a parameter-entry assertion before and after `-inline-calls` on Frama-C
33 and 34. Eva loses the fact after inlining; independent WP proves the reduced
assertion. The local filing draft makes no unsoundness claim.

The [flexible-array initialization reproducer](proof/frama-c/bugs/wp-flexible-initialization/README.md)
isolates a WP duplicate-definition crash on Frama-C 33 and 34. Naming the fixed
initialized fields avoids the crash; the report includes both controls and a
local filing draft.

The [strncmp length-case investigation](proof/frama-c/bugs/strncmp-zero-length/README.md)
includes a standalone WP timeout reproducer, a local axiom refinement, and an
issue draft tested on Frama-C 33 and 34. It distinguishes a proof-automation
limitation from a demonstrated unsound axiom, and records the interaction between
`-wp-literals` and `-wp-no-init-const`.

The [WP calls-normalization reproducer](proof/frama-c/bugs/wp-calls-normalization/README.md)
shows that a `calls` annotation can remain on a normalized sequence while WP
reports its inner indirect call as unknown. Two failing cases and two successful
controls are included, with an [issue draft](proof/frama-c/bugs/wp-calls-normalization/ISSUE.md).
No issue has been submitted; a temporary-variable workaround is documented.

The [modular return-initialization investigation](proof/frama-c/bugs/wp-return-initialization/README.md)
provides a standalone example where WP leaves a scalar call result's initialization
unproved. Analysis-time inlining and Eva+WP resolve the example; a local filing
draft and comparison logs are included.

The [Eva equality-domain path-loss investigation](proof/frama-c/bugs/eva-filter-path-loss/README.md)
documents a reproduced issue in Frama-C 33.0 where reachable execution paths
disappear during analysis. It includes a standalone C reproducer, comparison
runs, a workaround, and a [ready-to-file issue draft](proof/frama-c/bugs/eva-filter-path-loss/ISSUE.md).

The [Region/string.h compatibility report](proof/frama-c/bugs/region-string-header/README.md)
documents WP aborting when an unused standard string header is included. It
provides a minimal reproducer, Region/Bytes comparison logs, and an
[issue draft](proof/frama-c/bugs/region-string-header/ISSUE.md).

### Reproduce and inspect

The recorded toolchain is Frama-C 33.0 (Arsenic), Why3 1.8.2, Alt-Ergo 2.4.3,
Z3 4.13.3 and CVC5 1.2.1. See the [proof instructions](proof/frama-c/README.md),
[codebase configuration and replay commands](proof/frama-c/codebase/README.md),
and [Frama-C GUI launcher](proof/frama-c/GUI.md).

The profiles select specific feature branches, generally x86_64 with the real
no-RTOS dependency bodies. Contracts assume live, initialized, suitably aligned
storage, sufficient capacities and the stated separation. Callers establishing
those conditions are not verified globally. Later runs use an explicitly local
[`string.h` model without `non_escaping`](proof/frama-c/models/string-no-non-escaping/README.md);
this model choice is part of their trust boundary. Older records retain their
original models. Unsupported general alignment/indirect-call checks, arbitrary
RTOS/hardware behavior and every build configuration are not covered.

Regenerate the documentation counts and function index from curated records and
the current annotations, without running any new proofs:

```sh
python3 proof/frama-c/summarize_status.py \
  --json proof/frama-c/proof-status.json \
  --functions proof/frama-c/PROVED_FUNCTIONS.md
```
