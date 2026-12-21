# CycloneTCP
Dual IPv4/IPv6 Stack

## State of the Frama-C verification

This branch explores proving **absence of runtime errors (RTE)** with ACSL
contracts, Frama-C Eva and WP. The inventory contains **6,613 production function
definitions in 479 C files**. The cumulative records contain **349 independent
WP proofs** and **two additional Eva+WP successes in generated entry contexts**.
Verification remains incomplete.

All 6,613 definitions now have an existing or newly added candidate contract:
380 existing contracts were preserved, 483 new candidates have empty write
frames, 230 have parameter write frames, and 5,520 explicitly leave effects
unresolved. These are unconditional annotations, not new proof certificates.
See the [all-function contract report](proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md)
for the inference limits, validation and replay commands.

This summary covers records through commit `11cf0deb` and the subsequent socket-contract
regressions. It combines source-bound
results from successive, sometimes differently configured runs; it is **not a
fresh verification of the entire checkout or a composed whole-stack theorem**.
Later targeted results replace earlier outcomes only for the functions retried.
The [complete function index](proof/frama-c/PROVED_FUNCTIONS.md) identifies every
recorded success and its evidence. The [machine-readable summary](proof/frama-c/proof-status.json)
records provenance, counts and the annotation census.

| Scope | Inventoried functions | Independent WP | Additional Eva+WP only | Neither independent WP nor combined proof |
|---|---:|---:|---:|---:|
| `core` | 395 | 135 | 0 | 260 |
| `ipv4` | 110 | 55 | 0 | 55 |
| `ipv6` | 172 | 50 | 2 | 120 |
| Other directories | 5,936 | 109 | 0 | 5,827 |
| **Total** | **6,613** | **349** | **2** | **6,262** |

**Independent WP** means a fresh WP process proves the function under its
contracts without importing Eva's results. Qed, Alt-Ergo, Z3 and CVC5 are used;
“WP alone” does not mean Qed alone. Eva may have run beforehand for diagnostics.
Examples include socket option accessors, `macAddrToEui64`, `ipv4CompPrefix`,
`ipv4CheckDestAddr`, `ipv6GetCommonPrefixLength`, `ipv6CompPrefix`,
`ipv6FindSrcAddr`, `ndpAddOption`, `mibTestAndIncSpinLock` and `snmpDecodeInt32`.
The 109 successes outside core/IP comprise 35 MIB, 12 HTTP, 10 NTS, nine Modbus,
nine MQTT, eight MQTT-SN, six CoAP, five FTP, five SNMP, five WebSocket, four SMTP
and one driver function. These include small accessors and selected disabled-trace
bodies, not complete implementations of those protocols.

**Additional Eva+WP successes** are `ipv6SetPrefix` and `ipv6MulticastFilter`.
WP loads the saved Eva state and closes the remaining function obligations.
These results cover the recorded generated entry contexts, which restrict
pointer graphs and aliasing; independent full-contract proofs remain unresolved.
Function entry requirements and generated wrapper-call obligations are reported
separately. Context success is not a proof that every caller satisfies the contract.

Three further functions—`tcpGetOption`, `tcpAddOption` and
`tcpUpdateSackBlocks`—have **Eva-only RTE results in specialized TCP harnesses**.
Those checks exclude frame and termination obligations. They remain in the
260 core functions without an independent or combined proof and are not added
to either success column. See the [scope distinctions](proof/frama-c/codebase/EVA_LOCAL_REPLAY.md).

### Remaining proof work

**6,264 functions lack an independent WP proof**, including the two context-only
successes. Their latest recorded independent outcomes, supplemented by the SDK
compilation checks, fall into these broad categories:

| Category | Functions | What prevents an accepted proof |
|---|---:|---|
| Callee/model blockers (`blocked`) | 2,821 | Missing callee contracts or effects, unknown callbacks, unsupported memory reasoning, or model hypotheses requiring justification |
| Compilation prerequisites still missing | 1,302 | Vendor SDK files, device definitions, interrupt/compiler settings or other target-environment requirements |
| SDK compilation/parsing succeeds; no subsequent proof attempt | 792 | Real target ABI, MMIO/DMA/interrupt models and external-call contracts still need preparation |
| Wall-clock timeout | 867 | The attempt exhausted its budget; loop/frame contracts, assertions or more tractable memory reasoning may help |
| Incomplete/invalid proof report | 440 | Missing or empty schedules, absent selected-function/RTE coverage, or another report-acceptance failure |
| Completed attempt with unproved goals | 33 | At least one required obligation remains unresolved |
| Excluded by the selected configuration | 8 | The function was not present in the compiled profile |
| Tool error | 1 | Analysis did not complete successfully |
| **Total without independent proof** | **6,264** | |

These are analysis outcomes, **not counts of bugs**. Historical blockers have not
all been rerun under the latest warning policy. In particular, a “not yet
implemented” warning alone no longer rejects a run; goal status, coverage and
other substantive diagnostics still matter. The 792 SDK functions previously
belonged to the compilation-error category; parsing them does not establish RTE
safety. See the [SDK report](proof/frama-c/codebase/SDK_DEPENDENCIES.md).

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
Across all IP records, **177 of 282** still lack independent proofs; the
[IP GUI index](proof/frama-c/codebase/GUI_UNRESOLVED_IP.md) lists all 177.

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

Exact changes and replay instructions are in the [six core fixes](proof/frama-c/core/FINDINGS.md),
[IPv4 prefix fix](proof/frama-c/codebase/PREFIX_FIX.md) and
[three later runtime fixes](proof/frama-c/codebase/RUNTIME_FIXES.md).
The latter also corrects the HTTP **proof profile** to use the Linux 64-bit
`size_t`/printf ABI; that is separate from the production buffer change.
`config/fs_port_config.h` and `config/fs_port_custom.h` select the Linux/POSIX
filesystem backend for compilation. The pinned
[approved baseline](proof/frama-c/approved_baseline.py) distinguishes these
authorized changes from annotation-only edits.

### Annotations added

Relative to upstream `28b61194`, which contains no ACSL comment markers, the
production C/header sources now contain **12,705 annotation comments across 912 files**
(76,536 physical comment lines), with **28,239 clause/declaration/directive occurrences**:

| Category | Added |
|---|---:|
| Preconditions (`requires`) | 1,062 |
| Write frames (`assigns`, excluding loop frames) | 1,818 |
| Postconditions (`ensures`) | 328 |
| Loop invariants | 151 |
| Loop write frames (`loop assigns`) | 76 |
| Loop variants | 90 |
| Intermediate assertions (`assert`) | 78 |
| Termination clauses (`terminates`) | 12,209 |
| Program-exit clauses (`exits`) | 12,170 |
| Named behavior declarations | 85 |
| Behavior assumptions (`assumes`) | 87 |
| Complete-behavior declarations | 42 |
| Disjoint-behavior declarations | 42 |
| Eva partition directive (`split`) | 1 |
| **Total** | **28,239** |

This is a lexical source census before preprocessing: each clause keyword or
declaration counts once, including separate header declarations, conditional
branches and candidate contracts in unproved functions. It is not a count of
proved properties or annotated functions. It excludes generated RTE checks,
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
