# Completed broad retry

The frozen retry completed **6,250 selected function attempts across 466 source
files** on **2026-12-21 at 19:33 UTC**, after about 4 hours 59 minutes. Final
source/configuration checks passed. The collected summary matches the runner's
summary, and review revalidated the startup manifest, all 466 checkpoints, and
their saved artifact hashes. The user service exited successfully. The runner's
exit code of 1 means that proofs remain unresolved, not that the sweep stopped.

The reviewed cumulative status is **366 independent WP proofs, 201 additional
Eva+WP context successes, and 6,046 functions with neither**, out of 6,613
inventoried definitions. This is cumulative, source-bound evidence, not a
composed proof of the stack or every build configuration.

## Evidence and settings

- [Full runner summary](completion-broad-results.json): every selected outcome,
  source/configuration hashes, tool versions and per-function diagnostics.
- [Acceptance review](completion-broad-review.json): accepted identities,
  conditional caller proofs, compiled bodies of the new context successes,
  and checked evidence hashes.
- [Cumulative function index](../PROVED_FUNCTIONS.md) and
  [machine-readable status](../proof-status.json).
- [Selection](completion-all-selection.json) and
  [replay/service instructions](COMPLETION_PASS.md).

The run used Frama-C 33.0, GCC 14.2.0, Eva before WP, the local string model
without `non_escaping`, and Alt-Ergo, Z3 and CVC5 alongside WP's internal
simplification/strategy machinery. Independent WP ran in a separate process;
context WP loaded the saved Eva state. Limits were three parallel function
attempts, one prover job per attempt, three seconds per prover goal, 30 seconds
for reviewed independent attempts, 10 seconds for other independent attempts,
five seconds for Eva, and 10 seconds for context WP.

The frozen checkout is
`out-completion-restart-20261221/workspace/CycloneTCP`; its output directory is
`proof/frama-c/codebase/out-completion-pass/run`. The earlier interrupted
snapshot remains diagnostic only and contributed no accepted results.

## Raw outcomes

These independent-attempt statuses are mutually exclusive. Context results are
a separate axis and must not be added to this table.

| Runner status | Functions |
|---|---:|
| Callee/model blocker | 2,638 |
| Wall-clock timeout | 1,718 |
| Native compilation error | 1,302 |
| Invalid/incomplete proof report | 516 |
| Tool error | 33 |
| Completed, but obligations or warnings remain | 24 |
| Local independent WP goals closed | 10 |
| Excluded by compiled configuration | 9 |
| **Total** | **6,250** |

There were **203 raw context successes**, eight of which also had a local
independent WP success. A success here is about the selected function's
obligations; callee closure and configuration scope require review.

All **792 selected functions in the 55 prepared SDK profiles** were included:
393 blocked, 350 timed out, 48 had invalid/incomplete reports, and one was
excluded by its configuration. The earlier “SDK parsing succeeds; no subsequent
proof attempt” category is therefore gone.

## Acceptance decisions

The 10 local WP successes contain **three already accepted independent proofs**:
`coapClientGetMaxBlockSize`, `snmpGetHashAlgo`, and `snmpGetMacLength`.
The other seven remain conditional on selected unproved callee contracts:

| Caller | Outstanding dependency |
|---|---|
| `coapClientGetType` | `coapGetType` |
| `coapClientGetPayload` | `coapGetPayload` |
| `coapParseOptions` | `coapParseOption` |
| `ipCalcUpperLayerChecksum` | `ipCalcChecksum` |
| `ipCalcUpperLayerChecksumEx` | `ipCalcChecksum` |
| `mqttSnFormatSearchGw` | `mqttSnFormatHeader` |
| `mqttSnFormatPingResp` | `mqttSnFormatHeader` |

The **203 context successes** divide into:

- **178 new accepted context-only results** with no callee calls in the reviewed
  compiled target bodies.
- **20 reproduced earlier context-only results**.
- **Three already independently proved functions**; these add no context-only count.
- **Two conditional new candidates**, excluded from the accepted totals.

The new accepted contexts have the following compiled bodies:

| Kind | Functions |
|---|---:|
| Empty callbacks | 126 |
| Constant-return bodies | 34 |
| Fixed-width parity helpers | 7 |
| Bounded floating-point encoding decoders | 3 |
| Field accessors/setters | 8 |
| **New context-only results** | **178** |

These include 149 driver functions, but many are empty hooks or implementation
stubs. They do **not** establish hardware behavior or correctness of optional
feature implementations compiled out of the selected profile. The reviewed
body groups and every identity are in the acceptance JSON.

For each new context, review checked the exact compiled body, evidence hashes,
Eva reaching the target's return, and all reported target obligations being
`Valid`. Function-entry assumptions and generated wrapper-call obligations
remain separate, as requested. Generated pointer contexts can restrict storage
and aliasing; unknown-size entry-storage warnings do not turn these results into
universal full-contract proofs. Independent runs rejected for missing RTE
coverage are not silently promoted to independent proofs.

The two new conditional context candidates are:

- **`coapClientMatchResponse`**: Eva uses the unproved `coapCompareToken`
  specification, which also lacks a result dependency clause. The target's own
  obligations close, but the dependency remains open.
- **`ipCalcUpperLayerChecksum`**: the target's obligations close, but the actual
  `ipCalcChecksum` callee retains unresolved alignment, loop-invariant and
  memory-read properties. This does not resolve the previously documented
  checksum issue.

Three earlier context successes were not reproduced within this sweep's limits:
`coapClientGetPayload` (context tool error), `coapParseOption` (context timeout),
and `ipv6MulticastFilter` (context timeout). Their earlier source-bound evidence
is retained with its original provenance. Consequently the cumulative
context-only count is **23 + 178 = 201**, not a claim that 201 context proofs
passed in this one run.

## Remaining work

The independent-proof failure totals after dependency review are 2,638 blocked,
1,718 timed out, 1,302 compile errors, 516 invalid reports, 33 tool errors,
24 incomplete proofs, nine configuration exclusions and seven conditional
caller proofs: **6,247 without an accepted independent proof**.

Blocker messages overlap: 1,452 results mention neither code nor specification;
927 mention unknown callees/missing callback call sets; 485 mention possible
unsoundness; 335 mention missing assigns; and four mention memory-model
hypotheses. These are diagnostic counts, not counts of confirmed C defects.

The 516 invalid reports include **407 missing function/RTE coverage** and
**109 missing unique WP schedules**. The first group includes simple functions
with no generated RTE goals. The next step is to review such bodies and record
explicit zero-RTE coverage where justified, rather than waive coverage checks
for every function.

The 1,302 native compilation failures still concern target-specific environments.
Large missing-header clusters include `sys/platform.h` (110 selected functions),
`fsl_device_registers.h` (79), `device_registers.h` (51), `iodefine.h` (48),
`bsp_irq_cfg.h` (48), and `hw_include/csl_cpswitch.h` (44). Those counts identify
the first reported missing header, not a guarantee that supplying that one
header would resolve every build issue. Tool errors include WP rejection of
open-ended memory ranges in callee frames.

The IPv4 retry covered 55 functions: 28 blocked, 26 timed out, and one had an
invalid report. Its two fragment-helper contexts passed. The IPv6 retry covered
120 functions: 79 blocked, 39 timed out, and two had invalid reports; the
`ipv6SetPrefix`, `ipv6InsertHole`, and `ipv6FindHole` contexts passed. Cumulative
IPv4/IPv6 proof totals therefore remain unchanged.

No production C, contracts or executable fixes were changed during this review.
The annotation census remains unchanged. The status merger now preserves the
provenance of earlier successful evidence when a bounded replay is inconclusive,
while reporting the latest broad failure categories.
