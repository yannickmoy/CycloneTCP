# Parallel DHCP client Message and Offer investigation

This record preserves the worker candidate and a fresh coordinator replay. It is an investigation, not acceptance or certification. Production executable C/H remains unchanged. Original broad and restricted return-path contracts are separate theorems; native cases outside the restricted contracts are finite source observations only.

The independent coordinator audit checks all captured project C/H, all installed Frama-C/Why3 share inputs, normalized actual argv, exact nonempty unique goal/behavior inventories, passed=Valid, all seven raw CSV fields, declaration/definition consistency and native identity. Solver, stage, warning and raw property differences are retained. Historical failures and warning-classifier v1 are preserved; v2 changes only read-only classification. The tables below the worker account are derived from fresh coordinator JSON.

The NIC definition matches the private complete-type declaration; the historical public thin header remains unchanged. General forwarding contracts admit unsafe NULL-context and read-only-context paths. The two bounded requirements exclude these and also legitimate no-fit/unknown-type receive returns. No helper initialization, callback frame, general API, returned-pointer From or memory-model closure is inferred.

## Worker account (source-bound historical evidence)

# DHCP client Message / Offer investigation

Both targets remain **investigate, reviewed=false, accepted=false**. This batch contains partial candidate contracts and diagnostics, not full API certificates. The single bounded refinement is finished. No production executable change, installed model edit, feature override, successful provider substitute, limit increase or central queue edit was made.

## Candidate domains and actual ordering

The primary ProcessMessage contract requires only a readable initialized chunk count, readable reached descriptor array, and initialized reached lengths. It does not impose maxChunkCount, size, address, payload, context, interface, pseudo-header, UDP-header or ancillary requirements on rejected lengths. The actual length is the size_t-wrapped sum minus offset; only values below 240 or above 548 have a no-write/return candidate guarantee. The unsigned arithmetic wrapper is independently checked. In-range dispatch is explicitly unvalidated: contiguity/header/selected-parser/callback storage and effects are not completed. **The minimal primary requirements admit a valid Offer packet forwarded with NULL param, and the actual native control fails inside Offer. This is an unsafe candidate-domain hole, not a precondition-negative success.**

Actual ProcessMessage retrieves length, checks it, obtains a contiguous range, then checks opcode, hardware type, hardware length, cookie and message-type option before directly dispatching OFFER, ACK or NAK. It has no central parseOptionsCallback call. Unknown types can legitimately return with NULL context; a callback assumption copied from the server dispatcher would be incorrect. The actual netBufferAt helper contract requires nonwrapping ranges and more descriptor/payload initialization than some actual no-fit early paths. Partial native no-fit fixtures therefore need not satisfy that stronger helper candidate. No implicit NetBuffer1-to-flexible-array initialization bridge is supplied.

Primary Offer first requires a context object and readable initialized interface-pointer value. It preserves the exact existing NIC definition's reached VLAN prerequisites: interface.netContext and its numInterfaces field; initialized readable six-byte MACs at reached steps below that bound; parent read/initialization and NULL-or-object-pointer condition only at reached zero-MAC nodes. Cycles are allowed within the counter bound; the netContext.interfaces array and whole objects need not be initialized. **nicGetLogicalInterface executes before transaction-ID rejection**, so a mismatching xid does not exempt NULL interface or NULL interface.netContext. The existing terminal-parent object-pointer requirement can be stronger than storage ultimately read; it is retained explicitly.

Only message.xid and context.transactionId are then required unconditionally; message.yiaddr is required when the xid matches. Xid mismatch and matching-xid/zero-yiaddr behaviors promise no writes and return. The predicate uses the uint32_t cast aligned with the actual swapInt32 result, not an assumed wider macro equivalence. General forwarding after these guards leaves MAC/state/options/callback/copy/state-change storage, aliases and effects open. **Readonly initialized context can satisfy the primary Offer requirements and fail at the actual post-guard copy; this is a second admitted unsafe forward domain.** No external reachability claim follows. context.netContext, used by later client locking, is distinct from context.interface.netContext, used by NIC; no equality or unused client-lock initialization is assumed for early returns. Length remains unconstrained, including SIZE_MAX, where options are never reached.

The sole bounded-return refinement adds a global rejected-length requirement to ProcessMessage and a global xid-mismatch-or-zero-offer requirement to Offer. It excludes both unsafe forwarding domains explicitly. It also excludes legitimate no-contiguous-fit and unknown-type returns from the bounded receive domain; those callers are retained as domain-impact controls, not positive bounded coverage. Only the two target C/H annotation views change. Private prototypes and specification assets match. No blanket separation or callback preservation is introduced.

Separately, proofXidParent's six-byte initialization loop receives a prefix initialization/zero invariant, frame and decreasing variant. Its executable tokens do not change; its original local loop frame/initialization/termination gaps are not NIC defects. The original missing-requirement control failed translation because badIface used a direct flexible-array DhcpMessage local. The bounded control instead uses an actual 240-byte buffer and xid store, retaining NULL interface; this is a fixture representation correction, not an assumed initialization bridge. Both original controls and reports are preserved.

## Independent proof, callers and model limits

| Schedule | Valid / goals | RTE valid / goals |
|---|---:|---:|
| bounded/dhcpClientParseOffer-false-post | 0/1 | 0/0 |
| bounded/dhcpClientProcessMessage-false-post | 4/5 | 0/0 |
| bounded/endian-helpers | 4/4 | 0/0 |
| bounded/false-separation | 0/1 | 0/0 |
| bounded/independent-dhcpClientParseOffer | 96/98 | 31/32 |
| bounded/independent-dhcpClientProcessMessage | 91/92 | 34/34 |
| bounded/length-helper | 24/24 | 9/9 |
| bounded/logical-helper | 34/44 | 10/15 |
| bounded/missing | 39/73 | 2/3 |
| bounded/proofEmpty | 4/10 | 0/0 |
| bounded/proofNoFit | 11/17 | 1/1 |
| bounded/proofStateHelper | 9/10 | 0/0 |
| bounded/proofUnderflow | 4/10 | 0/0 |
| bounded/proofUnknownType | 16/46 | 8/16 |
| bounded/proofXidParent | 39/47 | 6/7 |
| bounded/proofXidZeroCount | 22/29 | 2/3 |
| bounded/proofZeroOffer | 26/33 | 3/5 |
| bounded/unsigned-length | 2/2 | 0/0 |
| primary/at-helper | 25/39 | 13/19 |
| primary/clock-helper | 2/2 | 1/1 |
| primary/dhcpClientParseOffer-false-post | 0/1 | 0/0 |
| primary/dhcpClientProcessMessage-false-post | 0/5 | 0/0 |
| primary/endian-helpers | 4/4 | 0/0 |
| primary/false-separation | 0/1 | 0/0 |
| primary/independent-dhcpClientProcessMessage | 58/91 | 20/34 |
| primary/length-helper | 24/24 | 9/9 |
| primary/logical-helper | 34/44 | 10/15 |
| primary/no-rtos-helpers | 12/12 | 2/2 |
| primary/option-helper | 59/61 | 23/24 |
| primary/proofEmpty | 2/9 | 0/0 |
| primary/proofNoFit | 9/16 | 1/1 |
| primary/proofStateHelper | 9/10 | 0/0 |
| primary/proofUnderflow | 2/9 | 0/0 |
| primary/proofUnknownType | 14/45 | 8/16 |
| primary/proofXidParent | 15/37 | 4/7 |
| primary/proofXidZeroCount | 20/28 | 2/3 |
| primary/proofZeroOffer | 25/32 | 3/5 |
| primary/state-helper | 35/47 | 10/20 |
| primary/unsigned-length | 2/2 | 0/0 |

Every completed report is nonempty, has unique (goal, behavior) keys, matches its exact console schedule and status/RTE accounting. These are separate independent targets/helpers or modular callers, not additive closure. Typed, one process/prover, 1-second prover limit and 120-second command cap are unchanged. Incomplete attempts remain incomplete:

- primary/independent-dhcpClientParseOffer: {"wall_timeout": 120}; console scheduled 98; no JSON; undefined array size=False.
- primary/missing: {"exit": 1}; console scheduled ; no JSON; undefined array size=True.

Bounded ProcessMessage retains all 91 primary raw goal keys and adds the Offer bounded-return call requirement; that added requirement is vacuous on the rejected-length domain. Its remaining netBufferGetLength requires_4 goal was Valid in the primary report but fails Why3 translation (`unbound variable in of_term`) in the bounded report. Do not equate its schedules or convert this regression into source proof. Bounded Offer leaves actual yiaddr-read validity and NIC requires_5 unresolved. The primary Offer timed out without JSON; its console schedule alone is not a certificate or a complete raw inventory.

Actual NIC independently remains 34/44 with an open compared_zero assertion cut, reached pointer/initialization/access goals and four memcmp call requirements. Later invariant/post results depending on the unproved assertion remain conditional. The unchanged historical public nic.h contains a thin contract; the full exact definition contract is repeated only in a private prototype after NetInterface is complete. This is **C/private-prototype matching, not full public C/H synchronization**. Repeated declaration-merge and any termination warnings remain in the logs. The original attempt to place full field contracts in public nic.h failed on incomplete NetInterface; parse-01 and its exact old views are preserved. No contract or initialization bridge is inferred from successful parsing.

The real callback-free ChangeState helper is independently only 35/47. It reads the volatile clock, writes timestamp, timeout, retransmitCount and state, then rereads stateChangeEvent. A callback path unlocks context.netContext, invokes the callback with the then-current interface, and locks the reread context.netContext afterward. Arbitrary callbacks, locks and aliases remain open. The function contract guarantees no clock entry/exit equality. Actual osGetSystemTime has matched function contracts and zero residual source/parsed statement contracts. Matched real no-RTOS lock bodies and endian helpers are rerun; these local results do not close calling requirements or callback behavior. The getter, netBufferAt and NIC remain open providers. Actual ACK/NAK bodies are linked for native early-reject observations, not independently validated general providers here.

False posts and same-field false separation remain weak negative controls under the translation/model limitations; failure is not model consistency. The bounded receive false-post schedule is 4/5: four branch obligations discharge, while the remaining deliberate-false part fails translation. It is not a successful false-post theorem. Missing requirements retain raw failed and vacuous/discharged clauses. There is no union-based false-separation success in this batch. Typed union warning schedules are diagnostic:

- bounded/dhcpClientParseOffer-false-post: 1 union-unsoundness warning(s).
- bounded/dhcpClientProcessMessage-false-post: 1 union-unsoundness warning(s).
- bounded/independent-dhcpClientParseOffer: 1 union-unsoundness warning(s).
- bounded/independent-dhcpClientProcessMessage: 1 union-unsoundness warning(s).
- bounded/logical-helper: 1 union-unsoundness warning(s).
- bounded/missing: 1 union-unsoundness warning(s).
- bounded/proofXidParent: 6 union-unsoundness warning(s).
- bounded/proofXidZeroCount: 1 union-unsoundness warning(s).
- bounded/proofZeroOffer: 1 union-unsoundness warning(s).
- primary/dhcpClientParseOffer-false-post: 1 union-unsoundness warning(s).
- primary/dhcpClientProcessMessage-false-post: 1 union-unsoundness warning(s).
- primary/independent-dhcpClientProcessMessage: 1 union-unsoundness warning(s).
- primary/logical-helper: 1 union-unsoundness warning(s).
- primary/proofXidParent: 2 union-unsoundness warning(s).
- primary/proofXidZeroCount: 1 union-unsoundness warning(s).
- primary/proofZeroOffer: 1 union-unsoundness warning(s).
- primary/independent-dhcpClientParseOffer: 1 union-unsoundness warning(s).
- primary/missing: 1 union-unsoundness warning(s).

The full warning matrix also records skipped alignment and function-pointer validity checks, missing calls, merged declarations, incompatible pointer casts, unbound Why3 variables, unsized arrays and missing loop frames. Actual-body Eva/From is separate from WP. Every selected row is checked against raw CSV. Unknown requirements are not validation; Dead or invalid/unreachable successors are excluded from coverage. The bounded no-fit/unknown-type callers are deliberately outside the candidate domain. The NIC pointer result lacks an explicit From clause; its pedantic warning is retained. The first read-only validator missed this wording in its warning count. Its source/output and first archive/tests are preserved; the corrected v2 audit reruns only validation and tests, with no proof/native rerun. No target finite From closure is inferred from absent From rows; per-function status, assigns and From counts are in final-audit-v2/eva-from.json. Neither phase produces selected Invalid-or-unreachable rows here. In particular, Eva leaves the bounded no-fit/unknown-type requirement Unknown rather than detecting its actual excluded domain; absence of Invalid is not validation.

| Actual-body fixture | Selected status totals | From status totals |
|---|---|---|
| bounded/proofEmpty | {"Dead": 225, "Unknown": 5, "Valid": 58} | {"Valid": 1} |
| bounded/proofNoFit | {"Dead": 197, "Unknown": 5, "Valid": 94} | {"Valid": 2} |
| bounded/proofStateHelper | {"Dead": 231, "Valid": 64} | {"Valid": 5} |
| bounded/proofUnderflow | {"Dead": 224, "Unknown": 5, "Valid": 59} | {"Valid": 1} |
| bounded/proofUnknownType | {"Dead": 139, "Unknown": 10, "Valid": 172} | {"Unknown": 1, "Valid": 2} |
| bounded/proofXidParent | {"Dead": 197, "Unknown": 11, "Valid": 96} | {} |
| bounded/proofXidZeroCount | {"Dead": 213, "Unknown": 10, "Valid": 74} | {} |
| bounded/proofZeroOffer | {"Dead": 211, "Unknown": 10, "Valid": 78} | {} |
| primary/proofEmpty | {"Dead": 224, "Unknown": 3, "Valid": 57} | {"Valid": 1} |
| primary/proofNoFit | {"Dead": 196, "Unknown": 3, "Valid": 93} | {"Valid": 2} |
| primary/proofStateHelper | {"Dead": 230, "Valid": 62} | {"Valid": 5} |
| primary/proofUnderflow | {"Dead": 223, "Unknown": 3, "Valid": 58} | {"Valid": 1} |
| primary/proofUnknownType | {"Dead": 138, "Unknown": 8, "Valid": 171} | {"Unknown": 1, "Valid": 2} |
| primary/proofXidParent | {"Dead": 196, "Unknown": 11, "Valid": 90} | {} |
| primary/proofXidZeroCount | {"Dead": 212, "Unknown": 10, "Valid": 71} | {} |
| primary/proofZeroOffer | {"Dead": 210, "Unknown": 10, "Valid": 75} | {} |

## Native observations and controls

Each corrected original/candidate build in both primary and bounded phases completes **13,074 checks, 4,560 receives, 788 direct Offers, 256 parse callbacks, 128 state callbacks and two actual registry deliveries**. The native build uses unchanged target and actual helper bodies; no fabricated successful helper/backend is supplied. Finite tests include lengths 0..600 with zero, exact, beyond and SIZE_MAX offsets; two-chunk split/no-fit paths; all opcode/hardware/message-type byte values and cookie bit flips; partial zero-count and one-parent NIC paths; bounded nonzero-MAC, NULL-parent and cyclic chains; missing/malformed/server-ID lengths 0..255; and direct/dispatcher success/error/callback paths. Zero-count and one-hop xid-mismatch fixtures intentionally leave unused MAC, parent, state, callback, options and client-lock fields uninitialized. Whole byte frames are checked where objects are initialized, and known fields where they are partial. These are finite captured ABI/layout observations, not universal alias or initialization theorems.

Parse callbacks can mutate the cached serverIdOption payload and yiaddr before the later copies. One native callback also changes that cached option's code and length to zero, transaction ID, context.interface, context.netContext and callback pointer. Actual success copies the mutated four-byte payload and even zero yiaddr, without rechecking those guards; callback error returns with only the callback's mutations. State callback cases observe preceding writes, then mutate state/address/timer/count fields and replace the lock pointer with another valid context; a parse callback can install this state callback. General preservation of callbacks, cached packet pointers, interface values and lock-pointer rereads is not assumed. Native fixed clock values, including UINT32_MAX, do not prove a universal volatile-clock equality.

The actual UDP register/invoke/unregister lifecycle delivers two packets. Unregister clears the callback only, retaining interface, port and param. The first native fixture incorrectly asserted the whole table became zero: both native-01 builds compiled, then aborted at that trailing fixture assertion. That rejected fixture is preserved and contributes no successful positive count. The corrected expectation copies the prior registry and clears only callback, with separate retained-field assertions. No production change was made.

Nine candidate-native controls fail with actual ASan/UBSan diagnostics before a trailing assertion: NULL buffer, NULL forwarded context, NULL Offer context/message/interface/interface.netContext, address-1 parent endpoint, readonly forward context, and a state callback that clears the lock pointer before the actual later netLock reread. The invalid parent is an invalid-pointer requirement control, not a legitimate NULL terminal-parent failure. The two admitted broad forwarding failures are distinguished above. An application parse callback explicitly aborts with a sentinel; it is an excluded arbitrary-callback boundary, not a successful provider. Negative native modes execute the candidate build only; positive identity/count checks execute both builds. Many success/unknown/no-fit native observations lie outside the bounded domain and cannot certify it.

## Source, profile and provenance

All 31 captured original/candidate C/H executable token streams match. The target translation unit’s native preprocessor byte identity is also **true** in both phases, separately from literal/comment-aware token identity; raw hashes and empty differences are retained. The prior server batch's whitespace difference is not imported. Patches are against these captured dirty originals, not upstream. Exact target and state C/H/private/spec matches, NIC C/private matching and original public header, helper C/H matches, source/profile reuse audit and actual command arrays are retained in final-audit-v2.

macCompAddr expands to actual six-byte memcmp; memory copies use actual libc memcpy. Exact local string specifications and installed axioms are preserved, including valid/initialized byte requirements, byte From and existing memcmp equality axiom. The model has no code or explicit exits/terminates for memcmp; Frama-C’s warning about generated default clauses remains part of that existing library boundary. Packed/byte pointer conversion, flexible-array layout/initialization, returned-pointer/getter positions, memcpy initialization and Typed/Why3 gaps remain open; native libc checks do not prove them. Bytes is not used. No installed model is changed.

The four historical worker common C/H annotation differences from main remain explicit and hashed; selected dhcpGetOption C/H contracts match main. Old dhcpAddOption candidates remain incomplete/overrestrictive and cannot validate ACK/NAK/send paths. Clock annotation reuse is source-bound, with the old original hashes checked and relevant no-RTOS/profile macros compared; the prior server profile and this client profile are not claimed identical. All selected helper proof counts are current reruns or explicitly open reused boundaries, never borrowed acceptance.

Actual public callers are ClientStart's UDP registration and ProcessMessage's Offer dispatch; final-audit-v2/public-callers.json records source searches. The earlier Start investigation and registry lifecycle are not universal public caller validation. Arbitrary application callbacks, general ACK/NAK, full forwarding and asynchronous registry/lifetime/alias guarantees remain open.

Every formal/native/control phase brackets task/source/header/generated configuration/Why3 actual-command inputs, six executable fingerprints, and every file in all three installed Frama-C/Why3 share roots: **751 files, including 158 .drv and 30 .gen**, unchanged before/after. Native also captures nm, ldd and actual libc. This is the complete declared share/source capture, not a hermetic whole-host/dynamic-library/Python proof. Both selected fresh baseline targets time out at diagnostic 15-second limits; those are not certificates. The 10,382-file prior and 692-file primary guards pass, preserving all earlier bundles and failures. Patch dry runs and 31 policy + 15 feature tests pass after proof/native freezes end.

## Portable replay and read-only validator

From a replay snapshot's CycloneTCP cwd, set task_assets and fresh output variables. Drivers derive project/sibling roots from cwd, accept explicit assets/output and save actual argv. No historical absolute command file is executed. Run sequentially:

```sh
python3 "$task_assets/run_baseline.py" --assets "$task_assets" --out "$fresh_base"
python3 "$task_assets/run_message_offer.py" --assets "$task_assets" --run "$fresh_base" --phase parse --out "$fresh_parse"
python3 "$task_assets/run_message_offer.py" --assets "$task_assets" --run "$fresh_base" --out "$fresh_primary"
python3 "$task_assets/run_native.py" --assets "$task_assets" --run "$fresh_base" --out "$fresh_native"
python3 "$task_assets/bounded-return/run_message_offer.py" --assets "$task_assets/bounded-return" --run "$fresh_base" --phase parse --out "$fresh_bounded_parse"
python3 "$task_assets/bounded-return/run_message_offer.py" --assets "$task_assets/bounded-return" --run "$fresh_base" --out "$fresh_bounded"
python3 "$task_assets/bounded-return/run_native.py" --assets "$task_assets/bounded-return" --run "$fresh_base" --out "$fresh_bounded_native"
python3 "$task_assets/validate_replay.py" --assets "$task_assets" --baseline "$fresh_base" \
 --phase parse="$fresh_parse" --phase primary="$fresh_primary" --phase native="$fresh_native" \
 --phase bounded-parse="$fresh_bounded_parse" --phase bounded="$fresh_bounded" --phase bounded-native="$fresh_bounded_native" \
 --phase-assets bounded-parse="$task_assets/bounded-return" --phase-assets bounded="$task_assets/bounded-return" \
 --phase-assets bounded-native="$task_assets/bounded-return" --out "$fresh_summary"
```

The validator reads explicit fresh inputs and writes only a new output directory outside them. It does not rerun proofs/tests, modify assets or depend on historical seals/queue/history. It checks schemas, nonempty exact schedules, actual argv/limits/config/model/source lineage, native/control identity and selected CSV/From accounting, recording actual solver verdicts without historical numerator equality. Its full-input read-only check is recorded separately. audit_archive.py contains historical/current-source guards and is not required for fresh replay. result-client-message-offer.json records exact results, driver/report hashes, limitations and the immutable manifest.

## Coordinator comparison

All exported goal outcomes, stage statuses and tracked warning counts match the worker. All16 selected caller property sets match. The55 full raw reports retain660 autoIpChangeState row pairs differing only in generated temporary directory labels. Each also retains a genuine historical dhcpv6GetOption declaration difference: two coordinator versus ten worker Considered-valid rows. Both actual parsed units contain only its single prototype, with no call, definition or analysis selection; these are neither independent proofs nor accepted providers. The SHA-bound difference audit preserves the raw differences, exact source contracts and parsed-unit hashes. All other seven-field property content matches.

| Schedule | Coordinator result | Runtime checks Valid/total |
|---|---:|---:|
| primary/false-separation | 0/1 | 0/0 |
| primary/missing | No JSON; announced  | Unavailable |
| primary/proofUnknownType | 14/45 | 8/16 |
| primary/length-helper | 24/24 | 9/9 |
| primary/at-helper | 25/39 | 13/19 |
| primary/proofXidParent | 15/37 | 4/7 |
| primary/dhcpClientParseOffer-false-post | 0/1 | 0/0 |
| primary/proofZeroOffer | 25/32 | 3/5 |
| primary/clock-helper | 2/2 | 1/1 |
| primary/independent-dhcpClientProcessMessage | 58/91 | 20/34 |
| primary/proofXidZeroCount | 20/28 | 2/3 |
| primary/state-helper | 35/47 | 10/20 |
| primary/proofStateHelper | 9/10 | 0/0 |
| primary/unsigned-length | 2/2 | 0/0 |
| primary/proofUnderflow | 2/9 | 0/0 |
| primary/option-helper | 59/61 | 23/24 |
| primary/no-rtos-helpers | 12/12 | 2/2 |
| primary/dhcpClientProcessMessage-false-post | 0/5 | 0/0 |
| primary/endian-helpers | 4/4 | 0/0 |
| primary/proofNoFit | 9/16 | 1/1 |
| primary/proofEmpty | 2/9 | 0/0 |
| primary/logical-helper | 34/44 | 10/15 |
| primary/independent-dhcpClientParseOffer | No JSON; announced 98 | Unavailable |
| bounded/false-separation | 0/1 | 0/0 |
| bounded/missing | 39/73 | 2/3 |
| bounded/proofUnknownType | 16/46 | 8/16 |
| bounded/length-helper | 24/24 | 9/9 |
| bounded/proofXidParent | 39/47 | 6/7 |
| bounded/dhcpClientParseOffer-false-post | 0/1 | 0/0 |
| bounded/proofZeroOffer | 26/33 | 3/5 |
| bounded/independent-dhcpClientProcessMessage | 91/92 | 34/34 |
| bounded/proofXidZeroCount | 22/29 | 2/3 |
| bounded/proofStateHelper | 9/10 | 0/0 |
| bounded/unsigned-length | 2/2 | 0/0 |
| bounded/proofUnderflow | 4/10 | 0/0 |
| bounded/dhcpClientProcessMessage-false-post | 4/5 | 0/0 |
| bounded/endian-helpers | 4/4 | 0/0 |
| bounded/proofNoFit | 11/17 | 1/1 |
| bounded/proofEmpty | 4/10 | 0/0 |
| bounded/logical-helper | 34/44 | 10/15 |
| bounded/independent-dhcpClientParseOffer | 96/98 | 31/32 |

Only exported JSON schedules count as proof evidence; Primary and bounded scopes have explicit independent phase lineage; no missing report is counted.

Goal outcome differences: {}

Stage status differences: {}

Warning differences: {}
