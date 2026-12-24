# Investigation of the 595 model/specification-blocked attempts

This follow-up implements all five investigation tracks: shared missing helpers,
indirect calls, memory-model comparisons, missing frames, and implicit alias
hypotheses. It does not establish a proof of all 595 functions. The original
classification is preserved in [the complete index](blocked-investigation-index.json).
The warning groups overlap: 341 indirect-call cases, 133 missing helper definitions
or specifications, 106 possible-unsoundness warnings, 22 missing-frame cases and
one explicit memory-model-hypothesis case. Of the 595 functions, 448 are drivers.

## Accepted results and scope

The reviewed results and input/evidence hashes are in
[blocked-investigation-results.json](blocked-investigation-results.json).
The final replay covers 25 functions: 20 from the original blocked set, two
related SPI cases originally deferred by Eva, and three supporting loopback
callbacks. Among the original 595:

| Outcome | Functions | Scope |
| --- | ---: | --- |
| Independent WP and Eva+WP | 19 | Nine nonempty functions and ten empty default hooks |
| Eva+WP only | 1 | `nicTick`, restricted to actual loopback callbacks |
| Still unresolved | 575 | Not promoted from diagnostic results |

The nine nonempty independent successes are `macAddrToEui64`, `ipIsUnspecifiedAddr`,
`ipIsLinkLocalAddr`, `ipIsMulticastAddr`, `ipIsBroadcastAddr`, `ipCompAddr`,
`netGetDefaultInterface`, `socketGetLocalAddr`, and `socketGetRemoteAddr`.
Independent proofs cover the stated contracts and selected configuration. Combined
proofs cover their documented entry contexts. All final target properties and
selected wrapper call preconditions are Valid. These are source-bound results;
they do not recertify earlier whole-codebase results.

Two additional ENC28J60 bit operations pass conditional Eva+WP under explicitly
assumed SPI contracts. Their original status was `deferred_eva`, so these successes
do not reduce the 595-function blocked denominator.
The three supporting loopback callbacks also pass independent WP and Eva+WP.
Their bodies are empty. They were outside the original 595, so they increase the
reviewed follow-up queue without reducing its blocked denominator. Seven Common
helpers were verified separately and are outside the CycloneTCP inventory.

Executable production C is unchanged by this follow-up. The
[incremental annotation/model patch](blocked-contracts.patch) contains the
production contracts, proof models, contexts and target settings changed here.
Runner/tool changes are present separately in the working tree; this patch does
not include unrelated earlier edits or claim to be the complete branch diff.

## 1. Supply and verify the actual shared helpers

[common_helpers.h](../models/common_helpers.h) supplies contracts for `swapInt16`,
`swapInt32`, `osSetEvent`, `osAcquireMutex`, `osReleaseMutex`, `osSuspendAllTasks`,
and `osResumeAllTasks`. The proof uses the pinned **actual Common bodies**, without
editing that dependency. All ten independent WP goals pass, and the selected
Eva/From properties, including dependencies, are Valid. The scalar swaps' effects
are checked; this is not a separate functional byte-order theorem.

Four mutex/scheduler functions are empty in the selected no-RTOS backend. Their
proof does not establish synchronization or another backend. The two unsigned
swaps have constant in-range shifts and no generated direct RTE checks. These six
functions have explicit reviewed exceptions to the nonzero-RTE rule.

Linking the helpers removes the first missing-definition obstruction in the
selected caller family. It does not settle the rest of the caller proof:
`adin1100Tick` still needs its PHY callback contract, and `ipv6StringToAddr` still
needs string/suffix, index and initialized-output loop reasoning. The parser now
has candidate entry/output contracts, loop frames, invariants and variants, but
is **unresolved**. Increased Eva unrolling did not improve its result.

## 2. Resolve indirect targets and make external assumptions explicit

[blocked-callback-families.json](blocked-callback-families.json) indexes callback
expressions and candidate descriptors. The repository has 167 NIC, 62 PHY and 25
switch descriptor definitions. No concrete `SpiDriver`, `ExtIntDriver`,
`SmiDriver` or `UartDriver` descriptor definitions were found. This is a static
candidate list, not proof of every possible runtime assignment.

For `nicTick`, guarded preconditions and `calls` annotations select the real
loopback callbacks. The actual implementations are included and separately
verified. The context retains both configured values and null/non-null driver
choices. All 33 target properties become Valid with Eva+WP. Independent WP retains
three function-pointer obligations. Hardware driver callbacks remain outside
this result. A field-level contract had to be placed after `NetInterface` is
complete; the early public declaration must not merge a conflicting default.

For `enc28j60SetBit` and `enc28j60ClearBit`,
[spi_callbacks.h](../models/spi_callbacks.h) explicitly assumes named SPI callbacks
that return normally, preserve ordinary C memory and object lifetimes, and may
write an abstract ghost device token. Transfer results may be any byte. The
[Eva bodies](../models/spi_callbacks_eva.c) and
[context](contexts/blocked_spi_bits.c) are proof environment models, not verified
application implementations. Each target has all 35 properties Valid with
Eva+WP, under these assumptions. Independent WP is incomplete. Backends that
write software/DMA state require wider contracts; no hardware protocol or MMIO
refinement is claimed.

## 3. Compare memory models on concrete accesses

Bytes removes the Typed union-access assumptions for the selected address
conversion, predicates/comparator and socket getters. The global unspecified
IPv6 address is made addressable with a targeted alias setting. Its initialization
requirement and intermediate assertion use the exact byte-range form expected by
`memcmp`: `(const char *)&IPV6_UNSPECIFIED_ADDR + (0 .. 15)`. This closes the last
initialization goal; an assertion over the byte member alone had not done so.
The complete function then passes, including that assertion.

The initial generated socket contexts left a `\separated` caller check Unknown.
Their nine-goal independent proofs already succeeded. The final explicit context
uses three disjoint objects with arbitrary initialized address bytes and all
16-bit port values. All six caller requirements per getter are then Valid. This
context covers successful non-null calls; the independent proofs cover the full
contracts. No socket implementation or existing socket contract was changed.

Bytes is not a general replacement: **all 25 tool errors** in the diagnostic
family sweep are `Bitfields not allowed in Bytes model`. The existing
[Region/string-header reproducer](../bugs/region-string-header/README.md) was
rerun: both Region/header cases still fail, while Region without the header and
Bytes+raw with the header pass their controls. No duplicate bug report was created.

## 4. Specify missing frames with their configuration guards

Ten default hooks now have guarded `assigns \nothing`, termination and
normal-return contracts in both source and header:

`m467EthInitGpio`, `mimxrt1050EthInitGpio`, `mimxrt1060Eth1InitGpio`,
`nuc472EthInitGpio`, `sam9x6Eth1InitGpio`, `sama5d3Eth1InitGpio`,
`stm32f1xxEthInitGpio`, `stm32f4xxEthInitGpio`, `stm32h7rsxxEthInitGpio`,
and `gpy111InitHook`.

Each selected body is empty and proves its frame. These results do **not** cover
board-enabled register initialization or application overrides. The guards remain
inside ACSL comments, preserving native C preprocessing. Native syntax and Frama-C
profile checks pass with the pinned SDK recipes. Other nonempty hooks require
actual register/callee effects; a missing frame is not justification for an empty
one. Six other configuration-disabled/debug fallback bodies remain unpromoted.

## 5. Resolve the default-interface alias hypothesis

`netGetDefaultInterface` passes all 16 independent goals with Typed and
`-wp-alias-vars netDefaultContext`. Its constructed context includes a null or
non-null default and null/local/default arguments, including argument equality
with the default. All 18 body properties are Valid with Eva+WP. This required a
storage-model setting, not a new separation precondition that would exclude
that legitimate alias.

## Diagnostic sweep and remaining work

A bounded **238-function Qed-only sweep** completed after linking selected Common
bodies, applying diagnostic model profiles and allowing warnings to reach report
export. It recorded:

| Diagnostic result | Functions |
| --- | ---: |
| Complete report, unproved | 189 |
| Bytes bitfield tool error | 25 |
| Wall timeout | 15 |
| Invalid/incomplete goal schedule | 9 |

Seven of the complete reports have no recorded blocking warning. The nine invalid
schedules consist of six empty/constant-return fallback bodies and three cases
requiring explicit no-direct-RTE coverage review. None was promoted automatically.
The screen exposed missing frames, implicit model hypotheses and degenerated
contexts after the initial obstruction was removed. Warning categories overlap.

Its historical summary's `provers` field names the configured portfolio; saved
argv and the manifest's `diagnostic_qed` setting establish that execution was
**Qed-only**. The runner now records the actual diagnostic prover selection.
An earlier short external-prover family screen was deliberately interrupted;
its partial results are not accepted evidence.

Next work should follow the shared blockers: concrete PHY/interrupt/SPI backends
and their effects, bitfield-compatible model configurations, then string/parser
invariants and byte/aggregate initialization. An isolated `socketBind` candidate
still has aggregate initialization/validity obligations and was not applied to
production. The parser annotations remain candidates, not verified output
guarantees. The other 575 original blocked functions still need review or proof.

## Replay and GUI

Run from the CycloneTCP root, with the local toolchain available:

```sh
export PATH=/home/moy/framac_by_llm_project/.proof-tools/bin:/home/moy/.opam/default/bin:$PATH

python3 proof/frama-c/codebase/verify_codebase.py \
  --all-codebase --individual \
  --selection-file proof/frama-c/codebase/blocked-final-selection.json \
  --out proof/frama-c/codebase/out-blocked-human \
  --jobs 4 --prover-jobs 1 --timeout 3 --wall-timeout 60 \
  --eva-timeout 25 --context-wp-timeout 45 \
  --contract-interfaces --context-after-proved --continue-on-model-warnings \
  --sdk-root proof/frama-c/codebase/out-eva-first-sdk-cache \
  --sdk-manifest proof/frama-c/codebase/blocked-sdk-profiles.json

python3 proof/frama-c/codebase/verify_common_helpers.py \
  --out proof/frama-c/codebase/out-common-human
```

Use fresh output directories. The main runner returns nonzero because three
independent attempts remain unproved; their separate context results are in the
summary. All five tracks use the recorded feature configuration. The main proof
portfolio includes Alt-Ergo, Z3 and CVC5; the local string model removes
`non_escaping` and its uses as previously authorized. This remains an explicit
library-model adaptation, not proof of the removed conditions.

Open saved **Eva+WP** attempts with the same models, context and settings:

```sh
python3 proof/frama-c/gui.py proof/frama-c/codebase/out-blocked-investigation/final-contexts/core__ip.c/ipIsUnspecifiedAddr/eva/ipIsUnspecifiedAddr/combined/command.txt

python3 proof/frama-c/gui.py proof/frama-c/codebase/out-blocked-investigation/final-contexts/core__net.c/netGetDefaultInterface/eva/netGetDefaultInterface/combined/command.txt

python3 proof/frama-c/gui.py proof/frama-c/codebase/out-blocked-investigation/final-contexts/core__nic.c/nicTick/eva/nicTick/combined/command.txt

python3 proof/frama-c/gui.py proof/frama-c/codebase/out-blocked-investigation/final-contexts/drivers__eth__enc28j60_driver.c/enc28j60SetBit/eva/enc28j60SetBit/combined/command.txt
```

For independent WP, select the function directory's outer `command.txt` instead.
For a fresh human rerun, replace the `out-blocked-investigation/final-contexts`
prefix with `out-blocked-human`. The GUI helper preserves the saved evidence and
creates separate output files; `--print` prepares the command without launching.

The diagnostic family run is replayable using `blocked-family-selection.json`,
`--target-overrides blocked-family-overrides.json`, `--diagnostic-qed`,
`--continue-on-model-warnings`, and the SDK manifest
`blocked-family-sdk-profiles.json`, all relative to this directory. The exact
resource/profile settings remain in the saved `family-qed/run-inputs.json`.
Overrides cannot grant reviewed status, and are hashed as run inputs.

Raw logs, saved states and sessions are ignored under `out-blocked-investigation/`.
The versioned index, selection files, reviewed result record, source/model files
and commands describe how to regenerate them. Collection validates artifact hashes
and current final inputs before updating the investigation queue. LEANin references
now include the configuration-dependent frame, exact initialization-expression
and diagnostic-screen lessons from this work.

Validation used Frama-C 33 Arsenic, Why3 1.8.2, Alt-Ergo 2.4.3, Z3 4.13.3 and
CVC5 1.2.1. The 23 proof-policy tests, 15 codebase/checkpoint tests and 17 baseline
tests pass. Before/after native production comparisons pass, the incremental
patch passes `git apply --reverse --check`, and a saved combined command was
prepared successfully with the GUI helper's `--print` mode. No interactive GUI
session was launched as part of these checks.
