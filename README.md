# CycloneTCP
Dual IPv4/IPv6 Stack

## State of the Frama-C verification

This branch explores proving **absence of runtime errors (RTE)** with ACSL
contracts, Frama-C Eva and WP. The inventory contains **6,613 production function
definitions in 479 C files**. The cumulative records contain **369 independent
WP proofs** and **201 additional Eva+WP successes in generated entry contexts**.
Verification remains incomplete.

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

Ten functions received explicitly authorized implementation fixes. Other production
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

The completion pass also reproduces division by zero for
`netGenerateRandRange(context, 0, UINT32_MAX)`. The
[reproduction and finding](proof/frama-c/codebase/rand-range-finding.json) and
[proposed fix](proof/frama-c/codebase/proposed-rand-range-fix.patch) are recorded;
this newly proposed executable change has **not** been applied.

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
