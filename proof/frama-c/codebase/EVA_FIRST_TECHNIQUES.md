# Techniques observed during the Eva-first campaign

This journal records tested techniques and limits. It is not a completion report.
The final LEANin revision follows the whole-codebase investigation.

## Separate analysis prerequisites from undecided properties

An Eva timeout, missing implementation/effect specification, or absent target end
state requires investigation before a combined proof. An ordinary Unknown RTE
assertion does not: it can result from abstract-domain imprecision and is a reason
to try WP. The optional `--eva-gate-wp` records this scheduling distinction without
changing proof acceptance. Missing end states also occur for nonreturning routines;
inspect the body before diagnosing a broken harness.

Eva also prints an end-state heading followed by `NON TERMINATING FUNCTION` when
there is no returning state. Check its payload, not just the heading. The driver
screen exposed this after a definite invalid MMIO access; it does not by itself
establish that a real device routine cannot terminate. The working-tree gate and
combined-result check now recognize this form. Legitimate nonreturning routines
need a separately justified finite-prefix safety analysis, rather than a claimed
returning context proof. The frozen broad run retains its original runner; review
its results with this limitation in mind.

## Validate generated harness C before diagnosing a target

The original same-signature wrapper generator recognized plain `void` and standard
storage qualifiers, but not `__weak_func void`. It emitted `return f(...)` in a void
wrapper, which Frama-C rejected before Eva. Matching the terminal return type fixes
that case while preserving `void *` return values. GCC and actual Eva both accept
the repaired minimal wrapper; unit regressions retain weak, inline and pointer
return cases. This was our runner's bug, not a Frama-C defect or a target C defect.

For board-specific weak hooks, inspect preprocessing guards as well. A function can
remain present but compile to an empty body if the board macro is absent. The new
STM32MP13 profile explicitly enables `USE_STM32MP13XX_DK`; both complete driver files
still pass native compilation and Frama-C parsing with GPIO/reset branches enabled.

## Check merged contracts, not only the annotation just edited

The range-generator investigation found old declaration defaults (`terminates
false`) conflicting with stronger definition contracts. Frama-C warned and retained
the first clause. Check the normalized contract and merge warnings before claiming
that a successful run establishes the intended termination property. Keep header
and definition clauses consistent; export full definition contracts to modular
callers when declaration order prevents expressing them in the header.

## Isolate call-result initialization failures

A scalar result can have a proved value postcondition while its initialization flag
remains unconstrained in modular WP. Inspect the printed goal: repeating arithmetic
facts cannot establish that flag. `\initialized(&\result)` is not a valid workaround
because a logic result is not an addressable C object. Inlining the actual callee
body or using a reachable Eva entry context worked in the
[minimal experiment](../bugs/wp-return-initialization/README.md).
Keep the modular failure visible and distinguish context-only results and callee
contract assumptions from a closed independent proof.

## Preserve legitimate boundary inputs when fixing C

For `netGenerateRandRange`, the inclusive full-width interval wrapped its width to
zero before a remainder operation. Excluding that interval with a precondition
would hide a real error for a legitimate request. A dedicated full-width branch
fixed it; UBSan reproduced the old failure and 57 cases checked the repair against
a wider arithmetic reference. See [the repair](RAND_RANGE_REPAIR.md). Record the
executable change separately from annotation changes and update the approved
baseline only for that reviewed change.

## Treat dependency versions as proof inputs

Resolving a missing header may reveal an API mismatch rather than another missing
include directory. For the AM243x/AM64x drivers, adding the genuine SoC configuration
and OS selection advanced compilation, but the latest downloaded SDK's `Enet_init`
signature and packet layout differ from the driver. A pinned 08.05 pair also lacks
the expected `userBufLen`/`bufPtr` fields and utility APIs. Keep these functions
unresolved instead of inventing compatible structures or suppressing prototype
errors. The [experiment record](eva-first-ti-sdk-results.json) preserves both
revisions, commands and diagnostics. SDK headers are in ignored caches; the running
frozen sweep's cache was not edited.

## Inspect hidden terms before adding proof hints

For the STM32MP13 byte CRC, Typed emitted `Hide sub-term definition` on the casts
from `void *` to `uint8_t *`. Printed obligations used unrelated pointers for the
contract and the actual read. A repeated assertion cannot reconstruct an omitted
cast relationship. Plain `Bytes` retained the same pointer in both places and a
diagnostic run discharged all 39 independent goals. `Bytes+raw` instead timed out
on local initialization checks. Choose a model that represents the actual C
operations; disabling local-variable optimizations is a separate choice, not a
required companion to byte memory. The checked caller/callee scope and final
results belong in the experiment report, not an inferred global success count.

## Preserve evidence while repairing the working tree

A frozen broad snapshot can continue while reviewed repairs receive separate,
source-bound runs in the working tree. Never insert later successes into the
earlier snapshot's counts. Resume only after input and checkpoint validation; keep
per-function evidence and final consistency checks. One completed sweep is still
not a completed review of every unresolved function.

## Bound log-processing memory independently of prover memory

Large Eva state logs exposed a separate runner failure: decoding the complete
log exceeded a 640 MiB service cap before the next checkpoint could be recorded.
The working-tree policy now scans Eva preflight warnings, the combined proof's
Eva end state, and live process blockers in fixed-size chunks. Marker overlap
preserves warnings across chunk boundaries, and a short prefix distinguishes
nonreturning states without retaining the abstract-state dump. Complete raw logs
are retained. The active frozen sweep continues with its original parser and
adequate service memory; it was not patched in place.

The [scanner comparison](log-scan-repair-results.json) records identical blocker
reasons on a saved large log, with peak RSS reduced from 556,416 KiB to 17,280 KiB;
the new scan also completed under a 128 MiB address-space limit. The incremental
[runner patch](log-scan-repair.patch) includes tests for chunk-boundary warnings,
nonreturning-state markers, whitespace, repeated headers and bounded read sizes.
The relevant regression suite passed 47 tests and 71 subtests. This repairs
analysis orchestration, not the underlying function's Eva failure.

## Verify dependencies and isolate diagnostic exports

For `tcpComputeWindowScaleFactor`, an explicit output dependency removed Eva's
missing-`\from` error in `socketAllocate`. From analysis showed that the receive
buffer size controls the loop count. Listing that field as both a value and an
indirect control dependency allowed `-from-verify-assigns` to validate it in the
generated entry context. Independent WP still checks the helper's RTE, frame,
termination and initialized-output obligations separately; the caller remains
blocked by other callee effects. See [the focused follow-up](WINDOW_SCALE_DEPENDENCIES.md).

A diagnostic `-load` run also inherited the saved report destination and rewrote
an earlier report. That earlier attempt was marked diagnostic and superseded by
a fresh checked run. Keep source-based diagnostics and their outputs separate;
never repair an evidence mismatch by merely replacing the recorded hashes.

## Review wave: model variables, coverage and preserved bytes

Plain Bytes can still emit separation hypotheses for optimized global variables.
For `netGetDefaultSettings` and `netGetDefaultContext`, selecting Bytes together
with `-wp-alias-vars` for the actual referenced global removed those hypotheses
without suppressing their warnings. New output guarantees refer to initialized
fields, not padded structures. A whole-object `assigns` frame may include bytes
left unchanged by field stores: retaining the old output object in `\from` lets
those bytes depend on their earlier contents. It does not require the output to
be initialized before the call. From validation checks that dependency separately.

For the seven parity helpers, a zero remaining RTE count reflected unsigned scalar
operations with fixed safe shifts, not missing code. Review the compiled body and
retain the function-specific explanation before permitting that coverage case.
Keep nonempty WP goals, such as the frame and a result-range postcondition. Do not
apply this exception to every empty or missing report.

## Use the selected implementation to close environment dependencies

The broad Eva runs of `netLock` and `netUnlock` lacked the real `osAcquireMutex`
and `osReleaseMutex` definitions. Including the pinned `Common/os_port_none.c`
and inlining its actual empty mutex bodies closed that gap for the documented
no-RTOS profile. Related socket setters/getters were then replayed with those
bodies, rather than relying on bodyless mutex effect assumptions. This is not a
proof of an RTOS backend or mutual exclusion. Keep enabled VLAN/VMAN/keep-alive
branches visible in the compiled-body review.

For `socketSetDscp`, the Memory strategy left a signed-left-shift goal Unknown
after inlining. The existing CoreShift tactic discharged it without changing the
C expression, domain or contract. Preserve both attempts and distinguish a tactic
failure from a missing mathematical bound or an actual overflow.

## Preserve the finite length domain while refining From contexts

For length-dependent From regions, a merged interval length can lose the relation
between the bytes read and the current bound. The nine CRC helpers retained their
contracts and full finite length set while using a distinct call site for each
constant length. All dependency checks then passed. This is a context-precision
technique, not a universal dependency proof or evidence of a Frama-C bug. Keep the
original Unknown result and verify every generated call's preconditions. LEANin
now includes a generator with explicit capacity and optional null/zero coverage.

## Provisional per-function sequence for the final skill revision

1. **Establish the actual body.** Read source, contract, callers and preprocessing
   choices. Compile natively and parse with the same configuration. Identify
   excluded branches, empty weak hooks, ABI differences and SDK version mismatches.
2. **Validate the entry program.** Check generated C signatures and merged
   contracts. Use a real caller or build initialized storage with explicit bounds,
   ownership and alias scope. Inspect the initial values; arbitrary scalar values
   do not make a single generated pointer graph a full-contract context.
3. **Run Eva and read the first substantive diagnostic.** Follow the call stack
   to its actual cause. Repair parsing, unavailable effects, contradictions and
   lost entry paths before WP. Check that the intended success/error branches are
   reached and that an end-state heading is not followed by nontermination/bottom.
   Ordinary Unknown RTE goals and informational unsupported-predicate warnings
   are not blanket reasons to suppress WP.
4. **Justify the boundary.** Propagate callee validity/initialization requirements
   with the caller's branch guard. Refine output guarantees and `assigns`/`\from`
   from the implementation. Use actual helper bodies where feasible. State
   external callback/hardware assumptions explicitly and retain their conditional
   status; a ghost effect alone does not establish physical MMIO validity.
5. **Investigate remaining alarms.** Distinguish an invalid input, an underspecified
   contract, abstract-domain imprecision, a model limitation and a real C defect.
   Add local assertions to expose a specific missing implication and prove them.
   For a real defect on legitimate inputs, reproduce it, apply an authorized fix,
   test the boundary and update the executable baseline with the exact change.
6. **Run WP with and without saved Eva information.** Keep the scopes separate.
   Read the generated goal before increasing resource limits. A hidden cast term
   calls for an appropriate memory model; a surviving range/initialization
   hypothesis may need an intermediate assertion. Add justified loop frames,
   invariants and variants. Do not invent a variant for an unbounded hardware poll.
7. **Review the result, not only the prover total.** Account for every target
   property, unknown/dead status, model assumption and unproved callee guarantee.
   Keep wrapper entry obligations separate from target-body checks. Review any
   exception for zero RTE goals against the actual compiled body and still require
   its contract proof. Do not promote a bounded context to a full-contract result.
8. **Close the record and propagate changes.** Save exact argv, tool/input hashes,
   scope, GUI replay, remaining obligations and caller impact. Retry affected
   callers and modified callees. Reduce suspected tool defects to a standalone
   example with controls; preserve unresolved cases instead of silently omitting
   them from the next queue.

This sequence is a draft distilled from completed investigations so far. LEANin
now has an expanded per-function reference based on the completed driver-filter
investigations too. The requested whole-codebase review must still test and refine
it before the final skill revision.

## Register-filter closure and bit-index tactics

Explicit target-local peripheral intervals expose body checks without making the
platform assumption disappear. Require the exact register fields, separate input
storage, and check SDK base/offset/width/alignment constants. Keep successful WP
and Eva+WP attempts in conditional categories. Real bodies with identical tokens
still need separate runs with each SDK's actual addresses.

For the eleven filter functions, a strategy-free SMT diagnostic isolated eight
modular failures. Preserved initialization facts and local assertions reduced the
residue; inlining the actual CRC body removed scalar-return initialization goals.
The final two unsigned index goals required `Wp.modmask` for the six-bit mask
before the existing shift strategy. Full reruns then proved 151 report goals per
function. Goal-selection experiments must have nonempty schedules: generated WP
identifiers did not work as selectors, but the RTE label `index_bound` did.

Debug headers may define trace constants only after public declarations are read.
Inspect compiled contracts under both trace settings; do not merge a weak header
termination clause blindly with a stronger definition or claim register-only
effects when logging is enabled. Repeated default comments also require editing
by exact function spans: executable-token equivalence does not detect a contract
accidentally attached to a different function.

## Union initialization and dependency follow-ups

The next seventeen filter functions pass conditional Eva+WP review while their
independent initialization proofs remain incomplete. Making both the global union
constant and the local union array addressable removes the target union warnings:
`Bytes -wp-alias-vars MAC_UNSPECIFIED_ADDR,unicastMacAddr`. Making only the global
addressable leaves warnings on the local array. This targeted setting also avoids
the harder scalar return loads/stores introduced by `Bytes+raw` in these examples.
It is a per-target model choice, not a general certificate for arbitrary unions.

From requires the copied zero-address constant as a dependency even though it is
immutable. Mode branches that retain old register values also require those output
self-dependencies, or separate behaviors with appropriately narrower frames.
Checking source and compiled bodies distinguishes the five unconditional-filter
functions from eight mode-sensitive functions in the final batch; copying contracts
without that review would misstate their actual inputs and effects.

For byte-to-word initialization, concrete byte facts and address identities proved
thirteen focused assertions where a quantified range conclusion timed out. A full
F4 diagnostic then completed with 465/486 goals Valid, leaving initialization through
copies/loops and a hash bound unresolved. One focused CVC5 success near its timeout
also timed out in the full run. Preserve both outcomes, avoid merging unreviewed
goal subsets into a claimed function proof, and rerun the complete schedule after
promoting hints. [The diagnostic record](byte-word-initialization-results.json)
and LEANin's `examples/byte_word_initialization.c` retain the useful steps.

The separate third-address defect illustrates another boundary: an in-bounds
array index can select the wrong address while all RTE goals pass. Keep functional
regressions and arithmetic postconditions separate from runtime-safety evidence.
Use deliberately distinct source addresses in the regression and retain a failed
functional postcondition even when its four extracted RTE goals are Valid.
