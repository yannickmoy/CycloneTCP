# Applying the IPv4/IPv6 proof lessons

This pass retries every entry in the remaining IPv4/IPv6 selection and adds
contracts and contexts where the earlier examples apply. It closes **32 more
entries: nine with independent WP and 23 with Eva+WP in documented entry
contexts**. Two of the nine independent successes are feature-disabled AH/ESP
fallback bodies. **132 entries remain unresolved: 45 IPv4 and 87 IPv6.**

Executable production C is unchanged. The changes are ACSL annotations in 27
production files, proof configurations, constructed Eva contexts, and runner
policy/tests. This is a runtime-safety/contract result, not a proof of protocol
functional correctness.

## Scope and evidence

The [starting selection](ip-lessons-selection.json) has 167 entries. Three were
already closed in previously reviewed contexts/models (`ipv4AddrToString`,
`ipv4DropMulticastAddr`, `autoIpChangeState`), so the new-work denominator is 164.
The broad run includes ten additional helpers/regression controls. Follow-ups
include four further controls, giving **181 distinct attempted functions**.

| Outcome | Previously unresolved selection | All attempted functions, including controls |
| --- | ---: | ---: |
| Independent WP | 9 | 20 |
| Additional Eva+WP context successes | 23 | 25 |
| Remaining in the new-work selection | 132 | — |

The machine-readable [results](ip-lessons-results.json) retain each latest attempt,
earlier attempts, tool versions, input hashes, evidence hashes, target properties,
callee review, warnings and scope. The [function table](ip-lessons-functions.tsv)
includes individual WP and Eva+WP GUI commands. These scoped results do not update
or recertify the historical whole-codebase index.

All five formal runs finished and wrote their summaries after the runner's final
source/tool/profile/evidence checks. Every selected source profile parsed and
passed the native preprocessed-token comparison against the approved executable
baseline. Each run has its own frozen inputs: earlier results are evidence for
those recorded inputs, not a claim that all 181 functions were reproved together
after the last edit. `complete_selected: false` means not all selected functions
proved independently; it does not mean that the run was interrupted.

| Run directory | Selected | Source units | Independent wall / prover / Eva / combined-WP limits (seconds) |
| --- | ---: | ---: | --- |
| `out-ip-lessons-final` | 177 | 24 | 25 / 2 / 15 / 20 |
| `out-ip-lessons-followup` | 24 | 10 | 75 / 3 / 45 / 60 |
| `out-ip-lessons-final-refinements` | 5 | 3 | 75 / 3 / 45 / 60 |
| `out-ip-lessons-packet-contexts` | 4 | 4 | 25 / 2 / 45 / 30 |
| `out-ip-lessons-pmtu-dependency` | 2 | 2 | 75 / 3 / 45 / 60 |

The portfolio is Qed, Alt-Ergo 2.4.3, Z3 4.13.3 and CVC5 1.2.1, with Frama-C 33
and Why3 1.8.2. Each run uses two function workers and one prover worker. Eva runs
first; independent WP starts afresh from source, while a separate combined run
loads the saved Eva project. A timeout is a resource outcome, not a demonstrated
runtime error.

## Changes that generalized successfully

- **Propagated guarded preconditions.** Unchanged interface/network pointers now
  carry the validity and initialization needed by locks and field accesses.
  Requirements remain guarded where the original null/error path does not access
  the object. This was applied across ARP, Auto-IP, IPv6, NDP, SLAAC and router
  advertisement code; deeper queue/driver callees still need separate contracts.
- **Specified actual effects and outputs.** Lifecycle operations use bounded
  no-RTOS frames and initialized-context outputs where the bodies justify them.
  Settings require initialized fields, without unnecessarily requiring initialized
  padding. IPv6 getters, address mapping, list operations and statistics have
  validity/initialization and separation requirements, explicit write ranges and
  output guarantees where appropriate.
- **Added loop contracts.** Searches state table membership of returned pointers.
  Table traversals have bounds, frames, initialized-element invariants and variants
  based on the increasing index. Prefix/router flushing, source-list removal,
  multicast entry creation, routing and router selection use these contracts.
- **Made dependencies usable by Eva.** `autoIpResetConfig`, `netBufferGetLength`
  and `netBufferAt` have explicit `\from` dependencies. Both buffer helpers were
  independently reproved. The actual `ndpFindDestCacheEntry` body is included and
  analysis-inlined in the two path-MTU proofs, avoiding an opaque returned pointer.
  A final `\from` refinement to `ipv6UpdatePathMtu` preserves its independent
  proof and lets the ICMPv6 caller's Eva run finish instead of aborting on missing
  dependencies. The frame includes old values for cache slots left unchanged.
- **Exposed intermediate facts.** Deinitialization assertions expose initialized
  cleared storage. Two checked assertions in `ipv6UpdateOutStats` repeat that
  `interface->netContext` equals its entry value after counter writes. The latter
  closes all 47 target properties in the constructed context.
- **Separated structure from pointer safety.** The existing split NIC parent-chain
  predicates are reused for multicast callers. The allocation-dependent property
  stays distinct from recursive structural membership, as in the earlier case.
- **Used byte models selectively.** Fourteen targets now use `Bytes` with explicit
  `-wp-alias-vars` for the relevant global union constant, instead of making every
  scalar local raw. The constants are `IPV6_UNSPECIFIED_ADDR`,
  `IPV6_SOLICITED_NODE_ADDR_PREFIX` or `MAC_UNSPECIFIED_ADDR`, depending on the
  target. Statistics use `Bytes`. The earlier `ipv4DropMulticastAddr` profile
  retains `Bytes+raw`. A Region statistics diagnostic failed while loading a libc
  logic term and was not counted as a proof.

Contracts requiring complete structure types remain on definitions. Conflicting
default header clauses were removed; `--contract-interfaces` imports the full
specifications after complete types are available. Imports do not prove callee
implementations. New specifications on still-unresolved functions remain candidates.

The runner lets a degenerated WP goal finish reporting instead of aborting the
entire analysis immediately; it still rejects that result as a success. Unsupported
feature warnings alone remain nonblocking. No acceptance rule was weakened to
count missing effects or dead target paths as a complete proof.

## New successes

The seven independent successes with active implementation bodies are:

`ipv6FlushPrefixList`, `ipv6FlushDefaultRouterList`, `ipv6IsOnLink`,
`ipv6AddSrcAddr`, `ipv6GetPathMtu`, `ipv6UpdatePathMtu`, `slaacStop`.

`ipv6ParseAhHeader` and `ipv6ParseEspHeader` also prove independently, but only
their existing constant-error fallback bodies are enabled in this configuration.
These are not proofs of enabled AH/ESP processing; no feature was newly disabled
to obtain these results.

The 23 additional context-only successes are:

| Family | Functions |
| --- | --- |
| Auto-IP | `autoIpInit`, `autoIpStart`, `autoIpDeinit` |
| IPv6 getters | `ipv6GetLinkLocalAddr`, `ipv6GetGlobalAddr`, `ipv6GetPrefix`, `ipv6GetDefaultRouter` |
| Prefix/address/statistics helpers | `ipv6RemovePrefix`, `ipv6ComputeSolicitedNodeAddr`, `ipv6UpdateInStats`, `ipv6UpdateOutStats` |
| Multicast list helpers | `ipv6MapMulticastAddrToMac`, `ipv6CreateMulticastFilterEntry`, `ipv6DeleteMulticastFilterEntry`, `ipv6RemoveSrcAddr` |
| Routing | `ipv6AddRoute`, `ipv6DeleteAllRoutes`, `ndpSelectDefaultRouter`, `ndpSelectNextHop` |
| Router advertisement and SLAAC | `ndpRouterAdvInit`, `ndpRouterAdvDeinit`, `slaacInit`, `slaacDeinit` |

Helper/regression replays include independent proofs of the ARP/NDP/multicast
searches, `autoIpStop`, `autoIpResetConfig`, `ipv4TrapIgmpPacket`, `ipv6CompPrefix`
and the two buffer helpers. Both fragment-hole helpers retain context-only
successes with the updated `netBufferAt` contract.

### Context and model limits

The feature profile uses x86_64, no-RTOS locks and disabled tracing. The local
string model removes only `non_escaping` and its four requirements; that remains
an explicit library-model assumption, not a proof of those removed conditions.

The new constructed contexts initialize actual backing storage and explicitly use
C's initial state for mutable globals (`-no-lib-entry`). Existing generated
contexts retain their previous setting. The contexts are checked-in files under
[contexts/](contexts/), registered with their coverage in
[proof_policy.py](../proof_policy.py). In particular:

- Lifecycle contexts use separate context/interface/network objects, default
  settings, null callbacks and link down; they include the stated null/error cases.
- List contexts initialize a finite interface/network pair and vary address bytes,
  states, lifetimes, indices and counts in the harness's recorded ranges. Router
  selection also varies neighbor addresses/states, optional unreachable addresses
  and `dontRoute`, with separate output storage.
- Multicast NIC contexts use three interfaces, null/in-pool parent links including
  cycles, no NIC driver, bounded filter reference counts and a fixed group.
- ICMP contexts use a real fragment-backed chunk, a word-aligned 256-byte arbitrary
  payload, lengths 0–256, in-range offset and initialized ancillary/network state.
  These improve the entry storage but do not complete the packet proofs.

These are proofs in those entry contexts, not over every pointer graph, aliasing
arrangement or callback allowed by a general library API. Wrapper entry assumptions
are recorded separately and are not counted as defects inside the target.

### Callee and reachability review

In the parent Eva runs, `ipv6CompPrefix` retains an unknown mask assertion and
index bound. Its independent WP proof discharges those properties, and the reached
calls in `ipv6IsOnLink`, `ipv6RemovePrefix` and `ndpSelectNextHop` have Valid
preconditions. Similarly, the fragment-hole contexts retain some unknown
`netBufferAt` annotations, discharged by the independently reproved helper; their
call preconditions are Valid. These are explicit modular resolutions, not ignored
callee alarms.

No accepted context-only target has Dead or Invalid/unreachable target properties
in its raw Eva status counts. The generic buffer-helper entry contexts do lose
paths; their independent WP proofs supply the accepted evidence instead.

The Ethernet helper `ethAcceptMacAddr` remains unresolved. Its Eva run loses the
path inserting a new filter entry despite allowing free slots in the harness:
14 target properties are Dead, with three Unknown in the combined report. A
staged ghost-index witness did not restore the path, so it was not applied to
production annotations. Investigating the invariant/state reduction remains
necessary before accepting a complete multicast-add proof.

`ipv6AcceptMulticastAddr` and `ipv6DropMulticastAddr` have respectively 39 and 30
Valid target properties, but missing general callee effects remain. They are
**not included** among the 23 additional successes. The earlier, explicitly scoped
`ipv4DropMulticastAddr` and `ipv4AddrToString` results remain separate controls;
their target properties remain green. The existing external-callback model for
`autoIpChangeState` remains a conditional result, not a contract inferred for
arbitrary callbacks.

## Remaining work

The 132 remaining functions have latest independent attempt statuses of 90 wall
timeouts, 41 blocked analyses and one invalid/incomplete report. Those statuses
are not root-cause diagnoses. The functional clusters are:

| Cluster | Count | Examples |
| --- | ---: | --- |
| ARP/NDP neighbor and destination caches | 37 | `arpAddStaticEntry`, `arpEnqueuePacket`, `ndpResolve` |
| Packet processing and address conversion/configuration | 37 | `icmpProcessMessage`, `ipv4ProcessPacket`, `ipv6ProcessPacket` |
| Fragment buffers, queues and reassembly | 16 | `ipv4ReassembleDatagram`, `ipv6ParseFragmentHeader` |
| Address configuration, lifecycle and callbacks | 14 | `autoIpTick`, `slaacStart`, `ndpRouterAdvStop` |
| Multicast membership and source filters | 11 | `ipv4AcceptMulticastAddr`, `ipv6AcceptMulticastAddr` |
| Address lists, helpers and statistics | 9 | `ipv6AddAddr`, `ipv6AddPrefix`, `ipv6FlushAddrList` |
| NDP packet construction and option processing | 6 | `ndpParsePrefixInfoOption`, `ndpUpdateNextHop` |
| Routing and path MTU | 2 | `ipv6DeleteRoute`, `ipv6ForwardPacket` |

Overlapping log signals occur for missing callee effects (116), generated flexible
array storage (108), missing return dependencies (75), unsupported/degenerated
model operations (11) and implicit memory-model hypotheses (8). These are search
signals across each attempt's logs, not independently established causes for every
failure; some concern declarations or wider branches rather than the failing goal.

The remaining work needs chunk ownership/initialization contracts, queue/cache
invariants, initialized callee outputs and dependencies, precise application/driver
effects, and suitable entry storage. Simply propagating a lock precondition cannot
establish those facts. The four packet follow-ups remain incomplete: ICMPv4 reaches
missing effects/model hypotheses, IPv4 packet processing times out, ICMPv6 does not
produce an available combined result, and IPv6 packet processing reports missing
code/specification and a potential-unsoundness warning. The final PMTU dependency
replay repairs ICMPv6's missing-`\from` abort, but does not close its wider NDP
callee effects. None of these packet functions is promoted.

## Patch and annotation counts

The [incremental annotation patch](ip-lessons-annotations.patch) is relative to the
user's working tree at the start of this task, not upstream HEAD. It contains only
the production annotation changes; keep the accompanying configurations, contexts
and runner changes to replay the analyses. Do not apply it again to this tree.

| ACSL category | Net change |
| --- | ---: |
| `requires` | +287 |
| `ensures` | +28 |
| `assigns` | +44 |
| `\from` dependencies | +6 |
| `assert` | +9 |
| `loop invariant` | +39 |
| `loop assigns` | +13 |
| `loop variant` | +13 |
| `behavior`, `assumes` | +35 each |
| `complete behaviors`, `disjoint behaviors` | +16 each |
| `terminates`, `exits` | −12, −11 |

These are lexical net changes, including feature branches and removed duplicate
header contracts. Annotation comment count falls from 418 to 409 in the 27 changed
production files. Negative counts reflect consolidation/refinement, not removal of
the proof checks. Harnesses, models and generated RTEs are excluded. The
[count record](ip-lessons-annotation-counts.json) lists the files and method.

## Replay and GUI

From the repository root, the following repeats the broad selection into a fresh
output directory. It uses the current sources; the recorded results above remain
bound to each original run's hashes.

```sh
export PATH="$PWD/../.proof-tools/bin:$HOME/.opam/default/bin:$PATH"
python3 proof/frama-c/codebase/verify_codebase.py \
  --all-codebase --individual \
  --selection-file proof/frama-c/codebase/ip-lessons-final-selection.json \
  --out proof/frama-c/codebase/out-ip-lessons-human \
  --jobs 2 --prover-jobs 1 --wall-timeout 25 --timeout 2 \
  --eva-timeout 15 --context-wp-timeout 20 \
  --string-model local-no-non-escaping --eva-before-wp \
  --contract-interfaces --context-after-proved
```

For focused replays, substitute the selection/output and time limits from this
table; retain all other flags. Always use a new output directory.

| Selection file (under `proof/frama-c/codebase/`) | Suggested output suffix | Wall / prover / Eva / combined limits |
| --- | --- | --- |
| `ip-lessons-followup-selection.json` | `out-ip-lessons-human-followup` | 75 / 3 / 45 / 60 |
| `ip-lessons-refinement-selection.json` | `out-ip-lessons-human-refinements` | 75 / 3 / 45 / 60 |
| `ip-lessons-dependency-selection.json` | `out-ip-lessons-human-packets` | 25 / 2 / 45 / 30 |
| `ip-lessons-pmtu-dependency-selection.json` | `out-ip-lessons-human-pmtu-dependency` | 75 / 3 / 45 / 60 |

Open the completed statistics example with its saved Eva state and the same WP
model/provers:

```sh
python3 proof/frama-c/gui.py \
  proof/frama-c/codebase/out-ip-lessons-final-refinements/ipv6__ipv6_misc.c/ipv6UpdateOutStats/eva/ipv6UpdateOutStats/combined/command.txt
```

Open the unresolved Ethernet-helper example:

```sh
python3 proof/frama-c/gui.py \
  proof/frama-c/codebase/out-ip-lessons-followup/core__ethernet.c/ethAcceptMacAddr/eva/ethAcceptMacAddr/combined/command.txt
```

The combined commands load `eva.sav` and run WP; they do not rerun Eva. The sibling
`eva/<function>/command.txt` reruns Eva from its entry source. Commands for every
attempt are in [ip-lessons-functions.tsv](ip-lessons-functions.tsv). Raw `out-*`
directories are ignored by Git, so another checkout must first run the selection
to regenerate its commands/projects. `gui.py --print` prints the actual GUI launch
without opening a window and preserves proof outputs in a separate directory.

Validation: 23 runner/policy tests and 12 subtests pass; all formal profiles parse
and retain native tokens; the incremental patch passes reverse-application check.
