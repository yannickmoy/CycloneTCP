# Complete-codebase Eva-first investigation campaign

Status: **broad sweep completed; deeper review in progress**. The revised sweep
completed at 15:29 CET on 2026-12-23 with input and evidence integrity checks.
It recorded 244 independent WP successes and 352 additional Eva+WP candidates
(576 combined candidates in total, overlapping 224 independent successes).
The remaining 6,017 identities lack either success classification. These are raw
outcomes, not accepted cumulative proof counts. Every identity remains in the
[investigation queue](eva-first-investigation-queue.json); automated
[triage signals](eva-first-triage.json) do not mark any function reviewed.

This document tracks the still-incomplete investigation and proof work.
The selection contains all 6,613 inventory identities across
479 C translation units, including previously accepted proofs, driver functions,
and conditional definitions. The selected feature profiles do not cover every
possible build configuration. The revised sweep enables 57 prepared vendor SDK
profiles, including the two newly compilable STM32MP13 drivers.

## Authorized work and retained baseline

The requested pass includes justified contracts and models, proof harness repairs,
clear executable-code fixes with evidence and documentation, local Frama-C bug
reproducers, and a final LEANin revision. It does not authorize filing issues or
communicating externally. Existing dirty working-tree changes and historical
source-bound evidence are retained.

The first sweep uses a frozen snapshot of the current working tree, not merely
Git HEAD. A checkpointed runner separates a completed sweep from successful
proofs and records its tools, inputs, commands, profiles and evidence hashes.
Shared external dependencies are hashed and rechecked. Historical accepted results
are neither silently discarded nor treated as current-checkout certificates.

## Execution order

1. **Broad Eva-first screen.** Attempt every inventory identity in its documented
   profile. Record native compilation, parsing, entry-context generation and Eva
   failures separately. Defer WP when Eva has analysis/environment blockers or no
   observed target end state. Ordinary Unknown RTE assertions remain eligible for
   WP; they can reflect abstract-interpretation imprecision. Attempt independent
   WP and a separate run loading the saved Eva state when the screen allows it.
2. **Per-function deeper investigation.** Create an explicit queue from every
   result lacking an accepted combined proof, including build failures and
   exclusions. Review each function's body, reached callees, actual diagnostic
   locations, configuration and context. Common root causes may share a repair,
   but each affected function needs its own recorded disposition and replay.
3. **Repair and retry.** Establish natural validity/initialization and ownership
   requirements, precise effects and dependencies, initialized-output guarantees,
   preservation invariants and variants. Model external effects conservatively
   and identify assumptions. Fix concrete C errors only with documented evidence
   and the approved executable-baseline update. Work around tool defects without
   hiding obligations; retain standalone reproducers and filing drafts locally.
4. **Review and summarize.** Inspect successful target proofs and callee closure,
   skipped checks, reachable branches and context limitations. Keep independent,
   context-only, conditional, unresolved and unanalysed results distinct. Retry
   callers affected by shared-contract changes. Publish exact coverage and source
   provenance, remaining blockers, fixes and repeatable commands.
5. **Revise LEANin after the investigations.** Extract a clear per-function
   workflow from the evidence; add, remove or correct techniques as warranted.
   Preserve examples of unsuccessful techniques where they prevent false claims.

## Per-function investigation record

An in-depth item must record the function identity, compiled branch, source/input
hashes, Eva entry domain and reachable paths, first concrete blocking location,
callee/model dependencies, investigation and rationale, changes or reason no
change is justified, fresh commands/results, remaining obligations and scope.
A bulk warning search is a triage signal, not evidence that the function has been
investigated. A timeout is not a C defect. An empty or reduced entry state is not
a successful safety proof. Unavailable hardware/RTOS implementations remain
explicit environment obligations unless a justified model is supplied.

## Scheduling change

`verify_codebase.py --eva-gate-wp` is opt-in. It requires Eva and records
`deferred_eva` together with the underlying results and reasons when investigation
must precede WP. It leaves the original command available for focused replay.
The existing proof-acceptance rules are unchanged. Warnings containing only
`not yet implemented` do not block scheduling or automatically reject proofs.
The gate is a diagnostic scheduling decision, not a verdict about correctness.

The initial regression checks passed 43 tests and 12 subtests. A real-function
smoke run precedes the broad snapshot. Raw runs and snapshot directories use
ignored `out-*` paths; the exact selection is
[eva-first-all-selection.json](eva-first-all-selection.json).

Progress, per-function investigation records, repair evidence and final LEANin
changes will be linked here as they are produced. Until then, the complete task
and the deeper investigation phase remain outstanding.

After the sweep has produced its final summary, create the full follow-up queue:

```sh
python3 proof/frama-c/codebase/investigation_queue.py \
  --run proof/frama-c/codebase/out-eva-first-20261222-r2/workspace/CycloneTCP/proof/frama-c/codebase/out-eva-first-pass \
  --selection proof/frama-c/codebase/eva-first-all-selection.json \
  --out proof/frama-c/codebase/eva-first-investigation-queue.json
```

The helper refuses partial summaries and mismatched input hashes, retains every
selected identity, and never marks an item reviewed automatically. Independent
WP successes without a combined result remain in the investigation queue;
combined successes still require context and callee review. Record investigations
separately and link them from `review_record`; the helper refuses to overwrite an
existing queue. Its queue/progress regression tests pass (7 tests).

New techniques and counterexamples are collected in
[EVA_FIRST_TECHNIQUES.md](EVA_FIRST_TECHNIQUES.md) during the campaign, before the
final consolidation into LEANin.

## Work completed while the initial sweep runs

- The real smoke test proved `autoIpStop`, retained the unresolved `arpEnable`
  goals, and deferred `socketFindMulticastSrcAddr` on an Eva effects warning.
  A cached replay reused all three checked outcomes and passed integrity checks.
- The revised full sweep uses `cyclonetcp-proof-eva-first-r2.service` from
  `out-eva-first-20261222-r2/workspace/CycloneTCP`. Its controller records progress
  in `out-eva-first-20261222-r2/progress.json` and will publish
  `eva-first-broad-results.json` only after complete input/evidence checks.
- The [full-width range defect](RAND_RANGE_REPAIR.md) is repaired in the working
  tree, with native regression and separate caller/callee proof results. The
  revised broad snapshot includes the repair; the earlier snapshot is retained.
- A [scalar return-initialization reproducer](../bugs/wp-return-initialization/README.md)
  records modular Typed/Bytes failures and successful inlining/Eva controls.
  Its issue draft is local; nothing has been submitted upstream.
- The [STM32MP13 screen and four leaf proofs](EVA_FIRST_MP13.md) expanded native
  parsing to 32 further functions. Four are now independently and jointly proved
  under their documented contracts/configurations; 28 remain for deeper review.
- The driver screen exposed a wrapper bug affecting 298 candidate definitions
  (`__weak_func void`) and an end-state check that accepted a heading followed by
  `NON TERMINATING FUNCTION`. Both working-tree checks are repaired and tested.

The initial sweep was stopped at its checkpoints for focused verification. It is
superseded by the revised snapshot so these repairs apply across the full selection.
Its partial diagnostics remain available, without acceptance or completion claims.
Only one proof job runs at a time because memory is constrained. The deeper
whole-codebase pass and final LEANin revision remain pending.

The revised snapshot contains 1,437 copied files, checked against the working-tree
hashes. The controller passed its initial approved-token check.
Its launcher runs the queue builder automatically only after the completed,
integrity-checked summary is collected. Creating that queue does not perform its
manual investigations. `out-eva-first-20261222-r2/launch.json` records exact launch
arguments and the service memory budget (768 MiB soft threshold, 1 GiB maximum),
including when it was applied. Resource exhaustion remains an unresolved
analysis outcome, not a C defect. The final regression run passed 56 tests and
17 subtests; the incremental driver patch passes reverse-application checking.

On 2026-12-22 at 20:38 CET, systemd-oomd killed the revised service under memory
pressure. It had recorded 259 of 6,613 attempts; no final summary was produced.
The sweep was restarted from its checkpoints using the same frozen source,
selection and proof settings under
`cyclonetcp-proof-eva-first-r2-resume.service`. The new service has a 512 MiB soft
threshold, a 640 MiB hard memory limit and no swap allocation, with automatic
restart after signal-based interruptions. The runner validates saved inputs and
evidence before reusing completed attempts. Exact restart arguments and the
checkpoint count at restart are saved in
`out-eva-first-20261222-r2/resume-launch.json`. These changed resource limits can
affect unresolved outcomes; they do not justify counting them as source defects.
The original launch and interruption evidence are retained.

On 2026-12-23 the resumed sweep stalled at 729 recorded attempts and repeatedly
restarted before being stopped. The pending `socketAllocate` Eva log was
184,871,842 bytes. Replaying only the frozen runner's `eva_preflight_blockers`
on that log reached 851,192 KiB peak RSS: the 640 MiB service limit was too small
even for Python log processing. This is a runner resource problem, not an
additional defect in `socketAllocate`; its Eva failure remains a separate
missing-`\from`/environment investigation.

The next resume uses `cyclonetcp-proof-eva-first-r2-resume2.service`, with a
2 GiB soft threshold, 3 GiB hard memory limit and at most 256 MiB swap. The frozen
source, tools, selection and proof settings remain unchanged. Automatic starts
are limited to three per thirty minutes to prevent another rapid restart loop.
`out-eva-first-20261222-r2/log-memory-diagnosis.json` records the measured parser
peak; `resume2-launch.json` records the new service command. Future runner work
should scan logs incrementally rather than materializing large decoded logs.

While that frozen sweep continues, the working tree has a separately checked
[TCP window-scale dependency repair](WINDOW_SCALE_DEPENDENCIES.md). The helper's
strengthened contract passes independent WP and generated-context Eva+WP; From
validates its explicit dependency clause in that context. The caller's missing
dependency error is removed, but its other missing callee effects remain open.
This focused result is not inserted into the frozen sweep's counters.

The first [deeper-review batch](REVIEW_WAVE1.md) completed 24 independent and
generated-context proofs, including seven reviewed scalar parity routines, two
accessor repairs and fifteen existing green core helpers. Explicit dependency
clauses for the nine changed contracts were checked separately with From. The
queue links each reviewed identity to the source-bound record; other entries
remain outstanding.

A second [no-RTOS lock review](REVIEW_LOCKS.md) checked seventeen more functions
with the actual mutex bodies linked/inlined, including the lock helpers and
socket accessors/setters. A dedicated shift tactic closed the one DSCP goal that
remained after inlining. The queue now has 41 reviewed independent/context
successes from these two batches; the whole-codebase investigation is incomplete.

A third [CRC helper review](REVIEW_CRC.md) completed nine more independent and
bounded Eva+WP proofs. Constant-length calling contexts also validated their
dependency clauses after the interval-length attempt remained Unknown. There are
now 50 reviewed independent/context successes in these follow-up batches, with
6,024 investigation entries and 539 candidate scope/callee reviews still pending.

The [SDK-backed CRC batch](REVIEW_SDK_CRC.md) adds 28 individually checked leaf
proofs and bounded From validations. Its 28 direct callers were retried; physical
register validity blocks their default Eva contexts before the CRC calls. The
[IPv4/IPv6 accessor review](REVIEW_IP_ACCESSORS.md) confirms nine more candidates.
At that point the queue contained **87 reviewed independent/context successes,
5,996 pending investigations and 530 pending scope/callee reviews**. These counts describe the
review phase, not a new whole-codebase certificate or additions to the old totals.

Investigating one blocked driver with an explicit register-range assumption
exposed signed overflow in MAC-byte packing. The separately authorized
[repair](MAC_BYTE_SHIFT_REPAIR.md) adds unsigned casts at 126 sites across 64
files. UBSan and a standalone WP proof validate the arithmetic; the modeled
driver's 64 body properties are Valid after repair. Missing frames, full hardware
models and unresolved build inputs remain. No affected driver is counted as
fully proved solely because of that repair.

The [register-filter follow-up](DRIVER_FILTER_CONTRACTS.md) now closes independent
WP and constructed-context Eva+WP obligations for eleven of those drivers, with
register validity explicitly assumed and counted as conditional. Every function
has 151 independent report goals, 37 combined WP goals and 98 Valid combined body
properties. Separate From checks validate all declared effects/dependencies in
the contexts. Both debug settings parse with appropriate contract guards.

Before the blocked-case follow-up, the queue had **94 ordinary independent/context reviews, nine ordinary
context-only reviews, eleven conditional independent/context reviews, seventeen
conditional context-only reviews, 5,966 pending investigations and 516 pending
scope/callee reviews**. The four
[STM32 filters](STM32_FILTERS.md) each have 169 combined WP goals and all 126 body
properties Valid, with independent initialization proofs still incomplete.
The [thirteen subsequent filters](FILTER_REGISTER_FAMILY.md) have 96 or 169 combined
WP goals each and all 115 or 126 body properties Valid. Together these batches
cover exactly the 28 original SDK CRC-calling filters under peripheral assumptions;
seventeen still lack complete independent WP proofs.
Four [CoAP client helpers](REVIEW_COAP_ACCESSORS.md) complete fresh independent
and context proofs with the actual no-RTOS mutex bodies. Their raw Eva behavior
postconditions remain Unknown, then independent WP and combined WP prove them;
both success/error paths remain reachable.
The [further CoAP review](REVIEW_COAP_REMAINING.md) enables the actual notification
setter and observer settings, checks real parser callees and repairs the
flexible-array token context. Three parser/caller cases required selecting their
whole reviewed call chains in WP after generating all callee RTE checks before
Eva. These follow-ups pass 416, 496 and 513 goals; their earlier green target-only
reports remain separate from the complete context proofs.
LEANin now includes an ordered per-function investigation reference; the final
whole-campaign skill review and the rest of the investigations remain incomplete.

Reviewing the next driver family exposed the analogous 16-bit-word promotion
problem. The [MAC-word repair](MAC_WORD_SHIFT_REPAIR.md) fixes 310 shifts across
82 files (130 functions), with exhaustive scalar/UBSan and arithmetic WP evidence.
Thirty-nine units compile and parse before/after; 43 retain identical build errors.
The STM32F4 modeled body has 87 Valid properties after four overflow warnings are
removed. These repair diagnostics do not close additional queue entries.
The later [third-address correction](MAC_THIRD_ADDRESS_REPAIR.md) fixes three
in-bounds but wrong indices in separate drivers, with native regression and
extracted RTE evidence. Its arithmetic postcondition remains unresolved.

The [five-track blocked-case follow-up](BLOCKED_INVESTIGATION.md) completes the
238-function diagnostic screen, verifies seven shared Common helpers separately,
and reviews 25 inventory functions. Of these, 20 came from the original 595
blocked cases: nineteen independent/context successes (including ten empty hooks),
and one loopback-dispatch context success. Two related SPI cases originally
deferred by Eva have conditional context successes. The other three are supporting
empty loopback callbacks. **575 original blocked
functions remain unresolved.**

The queue now has **116 ordinary independent/context reviews, ten ordinary
context-only reviews, eleven conditional independent/context reviews and nineteen
conditional context-only reviews: 156 reviewed functions total**. There are
**5,944 pending investigations and 513 pending scope/callee reviews**. The family
screen is diagnostic only. Its Qed-only results, unsupported bitfield models and
incomplete schedules do not create accepted proofs. Current annotations, explicit
contexts, source/evidence hashes and CLI/GUI commands are linked from the report.
