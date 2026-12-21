# Proof attempts for newly compilable files

This report preserves the earlier 102-function replay and its original hashes.
The subsequent [three runtime fixes](RUNTIME_FIXES.md) have a separate targeted
proof record; this earlier set was not fully rerun after those changes.

The complete baseline attempted **859 functions in 76 C files**, individually,
using Eva first, then an independent WP process, with contextual Eva/WP retries
recorded separately. After adding contracts, the actual annotated-source replay
proves **102 functions in 36 files**, with **1513 obligations**, including
**333 runtime-check subgoals**. **757 functions remain unresolved** in this
newly compilable scope. This is not a proof of every file or the whole codebase.

[The result record](newly-compilable-results.json) contains both source-bound
phases, every selected function identity and outcome, tools, profiles, source and
dependency hashes, proof-report hashes, and the unresolved list. Baseline
failures describe the source before this annotation patch; they are not certificates
for the current source. The older 219 full-contract successes remain historical
results under their recorded inputs and have not been freshly recertified here.

The separate [SDK search](SDK_DEPENDENCIES.md) makes another **55 files / 792
functions** pass syntax checking and Frama-C parsing. Those hardware profiles are
not included in these 859 proof attempts. They still require correct target ABI,
MMIO, interrupt and external-function models. **86 files / 1302 functions** remain
without a complete compilation environment in that dependency-search scope.

## Reproduce the accepted contracts

From the CycloneTCP root, with the dependencies described in
[COMPILE_ENV.md](COMPILE_ENV.md), run:

```sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase \
  --selection-file proof/frama-c/codebase/new-contract-selection.json \
  --individual --string-model local-no-non-escaping --eva-before-wp \
  --jobs 2 --prover-jobs 1 --timeout 5 --wall-timeout 120 \
  --diagnostic-wall-timeout 15 --eva-timeout 8 --context-wp-timeout 10 \
  --out proof/frama-c/codebase/out-new-contract-proof-replay
```

Use a new output directory. Successful completion requires every selected target
to pass the strict report, model-warning and input-integrity checks. Tools were
Frama-C 33.0 (Arsenic), GCC 14.2.0, Why3 1.8.2, Alt-Ergo 2.4.3, Z3 4.13.3 and
CVC5 1.2.1. Qed simplifies goals automatically; the configured portfolio also
includes the existing TIP strategies. Prover success is checked per obligation.
In this accepted replay, Qed discharged 1,180 goals and Alt-Ergo discharged 333;
Z3 and CVC5 were configured but were not needed for those successful discharges.

To inspect one resulting proof in the GUI, for example:

```sh
python3 proof/frama-c/gui.py \
  proof/frama-c/codebase/out-new-contract-proof-replay/http__http_server_misc.c/httpConvertArrayToHexString/command.txt
```

To attempt all 859 functions again with the new annotations, substitute
`newly-compilable-selection.json` for the selection file and use another new
output directory. Expect a nonzero exit while coverage remains incomplete.
The original unannotated diagnostic baseline used `--wall-timeout 30`; unreviewed
functions have the separate 15-second diagnostic budget. Each function retains
its own command and log rather than inheriting a translation-unit result.

## What the contracts cover

| Subdirectory | Attempted | Proved | Unresolved |
| --- | ---: | ---: | ---: |
| `coap` | 41 | 6 | 35 |
| `drivers` | 8 | 1 | 7 |
| `ftp` | 109 | 5 | 104 |
| `http` | 81 | 7 | 74 |
| `mibs` | 255 | 34 | 221 |
| `modbus` | 57 | 9 | 48 |
| `mqtt` | 35 | 9 | 26 |
| `mqtt_sn` | 30 | 8 | 22 |
| `nts` | 42 | 10 | 32 |
| `ppp` | 13 | 0 | 13 |
| `smtp` | 36 | 4 | 32 |
| `snmp` | 101 | 4 | 97 |
| `web_socket` | 51 | 5 | 46 |

Contracts specify live typed storage, initialized read fields, buffer bounds and
separation where required, together with frame conditions and selected return-value
or output properties. Loop invariants and intermediate assertions support the
unsigned SNMP decoders, SSI search, parameter lookup and hexadecimal converters.
These are runtime-safety contracts, not complete protocol specifications. Callers
have not generally been proved to establish the new preconditions.

The two NTS parsers admit a source record inside the context receive buffer: their
separation requirements concern the destination arrays. MQTT callback registration
admits exact self-assignment. Hexadecimal output is proved initialized and null
terminated; decoding proofs do not establish rejection of oversized encodings.

Six mutex-using contracts are guarded by the actual no-RTOS header selection and
use Common's real mutex bodies. Union/pointer-sensitive targets use the recorded
`Bytes`, `Bytes+raw` or `Typed+raw` models. `-wp-alias-vars` explicitly places certain
globals and static arrays in aliased memory; it is not an unchecked no-alias
assumption. The runner now derives entry-feature switches from the first definition
in the whole source, independently of which function is selected. A regression
test covers the previously inconsistent HTTP client profile. Every refined unit's
feature overrides were checked against its complete-baseline profile.

33 reviewed helpers generate no direct RTE guard, for example constant-return
bodies or wrappers around library memory operations. They still require a nonempty
proof schedule and prove their frame/functional obligations and applicable library
preconditions. Their individual reasons are recorded in `targets.json`.

## Remaining failures and trust boundary

The unannotated diagnostic baseline recorded:

| Baseline outcome | Functions |
| --- | ---: |
| `blocked` | 609 |
| `invalid_report` | 76 |
| `unproved` | 5 |
| `wall_timeout` | 169 |

These categories describe unsuccessful analysis, not a count of bugs. Most
blocking diagnostics concern missing callee code/contracts, incomplete frame
conditions, unknown indirect calls, unsupported predicates or incompatible memory
models. Time limits and invalid/incomplete proof reports also prevent acceptance.
Most `invalid_report` entries lack an emitted nonempty WP schedule; others lack
selected-function/RTE coverage. Some no-goal runs correspond to optional code
disabled in the selected profile. Parsed definition presence does not establish
coverage of every conditional branch. The 102-contract refinement addresses
selected cases; it does not eliminate these obstacles for the remaining functions.
The separate baseline Eva/WP runs recorded no combined successes under generated
entry contexts. Such results would be counted separately from full-contract proofs.

Three actual runtime errors were reproduced independently: signed overflow in
`mibTestAndIncSpinLock`, a content-length formatting defect in
`httpClientSetContentLength`, and a negative signed shift in `snmpDecodeInt32`.
[NEW_RUNTIME_FINDINGS.md](NEW_RUNTIME_FINDINGS.md) contains exact-body sanitizer
replay commands and suggested fixes. No new executable fixes were applied.

The local string model is unchanged and removes only `non_escaping` and its uses.
Its memory-copy contracts describe byte values without guaranteeing copied
initialization flags. Consequently the NTS name parser contract proves its RTEs,
return status and terminator, but does not claim initialized copied output; the
MQTT callback initializer specifies zero byte values, not initialized output.
A `mibCompIpAddr` pilot discharged its input-slice obligations after matching the
model's character-slice form, but still left initialization of the local value
returned by `memcmp` unresolved. That pilot was not accepted or applied.

The current x86_64/no-RTOS compilation profile has a known size-format mismatch
for some formatting operations; the HTTP finding explains it. Proved unrelated
functions in those translation units do not execute those calls. General alignment
and indirect-call RTE limitations, library contracts, Frama-C memory models and
SMT solvers remain part of the trust boundary described in [README.md](README.md).
There is no claim for all compile-time configurations, RTOS concurrency, hardware
behavior, termination of arbitrary callbacks, or cryptographic security.

## Patch and validation

[contracts-newly-compilable.patch](contracts-newly-compilable.patch) contains the
production annotation changes only, against checkout
`113fafaa87b6e4a538c40c0b329cb543177b9c60`. The proof runner changes, target
manifest, selections, configuration and replay helpers are
separate versionable files in the working tree and are needed to reproduce results.
Already-applied patches should not be applied a second time.

Every changed production file passed executable-token comparison and byte-for-byte
native preprocessing comparison with the approved executable baseline. All 27
codebase infrastructure tests passed. The installed SDK helper reproduced three
representative profiles (STM32F4, XMC4400 and USB), and the native runtime
reproducer observed all four expected diagnostic cases covering the three
documented defects.
Applying the exported patch to clean copies of its recorded base reconstructed
all 36 annotated production files byte-for-byte.
Proof inputs were frozen and rehashed at the end of both complete runs. SDK trees,
solver sessions, generated harnesses and logs remain under ignored `out*` directories;
`git add proof/frama-c` does not include them under the existing ignore rules.
