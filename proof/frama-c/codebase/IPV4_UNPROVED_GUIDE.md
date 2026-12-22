# IPv4 investigation guide: 53-function baseline

**Follow-up:** `autoIpStop` and `ipv4TrapIgmpPacket` now have independent proofs;
[see the results and new GUI commands](IPV4_PROPAGATED_PRECONDITIONS.md). There are
51 remaining functions. The classification and frozen GUI commands below preserve
the original 53-function investigation baseline.

The subsequent [Region trial for `ipv4DropMulticastAddr`](IPV4_DROP_REGION.md)
fails before WP goal generation in a standard string-library axiom, with a
minimal reproducer. It adds no proof success. The
[`ipv4AddrToString` separation follow-up](IPV4_ADDRESS_SEPARATION.md) records its
new annotations and checked memory-model obligations; it remains unresolved.

Based on the completed broad retry and reviewed cumulative index. IPv4 has 110 functions: 55 independent WP proofs, two additional context-only successes, and these 53 remaining functions. No production source or proof contract is changed by this classification.

## Primary categories

These are mutually exclusive classifications of the latest independent attempt, not assertions that each function has only one obstacle. All 53 passed compilation.

| Primary reason | Functions |
|---|---:|
| Union access under Typed/Hoare model | 11 |
| Missing callee implementation/specification | 15 |
| Unresolved callback targets | 2 |
| Attempt exceeded wall-clock budget | 24 |
| Missing report coverage and unresolved callee frame | 1 |

The combined attempts instead ended as 22 timeouts, 19 blockers, four incomplete proofs and eight unavailable attempts (five Eva tool errors, three Eva timeouts). A timeout is a censored attempt: it does not identify a false obligation or show that increasing limits alone will work. Independent budgets were 10 or 30 seconds; combined WP had 10 seconds.

## Suggested investigation order

1. **`autoIpStop`** — 13/14 target properties Valid. The remaining property is the netLock precondition at auto_ip.c:216, for context->netContext. Preserve the null-context error case while investigating validity/initialization of the nested pointer and an accurate write frame. Reuse the pattern for ipv4SetHostAddrEx (20/21 Valid), then ipv4SetHostAddr.

2. **`ipv4TrapIgmpPacket`** — A small read-only predicate: its remaining concrete memory obligation is valid_read(&header->fragmentOffset) at ipv4_misc.c:983. Investigate readable/initialized header fields, an explicit read-only frame, and a verified visible swapInt16 specification or body. That endian helper is missing in 11 independent IPv4 attempts.

3. **`ipv4AddrToString`** — All 20 reported target properties are Valid, but the run still prints a missing assigns clause and a Bytes-model hypothesis: ensures \separated(\result, &ipAddr). Investigate the model obligation and how to express writes to either the caller buffer or the function-local static buffer when str is null. A green target counter alone does not establish that hypothesis.

4. **`ipv4DropMulticastAddr`** — Small representative of the 11 primary union blockers: the warning is at ipv4_multicast.c:625, where a local MacAddr has byte/word union views. Investigate a sound WP model/contract representation for these views, then check Ethernet callee effects. Do not waive the union warning or assume switching models alone closes the proof.

5. **`autoIpChangeState`** — The indirect call at auto_ip_misc.c:356 lacks a known calls set. Clarify permitted stateChangeEvent implementations, their effects and what must remain valid for netLock after the callback. Also expose osGetSystemTime effects and context field requirements. Reuse the callback approach for autoIpLinkChangeEvent; do not make the callback null just to eliminate the legitimate branch.

After these representatives, `ipv4StringToAddr` is a useful loop/quantifier case: the current run scheduled 132 independent and 66 combined goals before timing out. Its existing string-length, initialization and value-range invariants need inspection, rather than assuming it lacks a loop variant.

## Shared obstacles

- `swapInt16` is missing from 11 independent attempts; `osGetSystemTime` from six; `swapInt32` from two. These sets overlap and include some union/callback cases. Make verified contracts or real bodies visible in the appropriate analysis, rather than trusting generated defaults.
- Five Eva runs fail on missing explicit dependencies: `arpAddStaticEntry`, `arpResolve`, `arpTick`, `arpSendRequest`, and `autoIpStart`. The relevant callees include `arpChangeState`, `ipv4SelectSourceAddr`, and `autoIpResetConfig`; investigate explicit output/return `\from` clauses against their bodies.
- Frames and memory hypotheses also affect `arpRemoveStaticEntry`, `arpCreateEntry`, and `ipv4AddrToString`. `ipv4FlushFragQueue` has an unknown pointer-value property at its cast to `NetBuffer *`, plus a missing frame and partially proved properties.
- `ipv4SetHostAddr` is a thin wrapper. Its two reported combined target properties are Valid, but `ipv4SetHostAddrEx` has an unresolved write frame and independent report coverage was rejected. Prove/refine the callee first, then review the wrapper’s zero-direct-RTE coverage explicitly.

## Full function lists

### Union access under Typed/Hoare model (11)

`arpAddStaticEntry`, `arpResolve`, `arpEnqueuePacket`, `arpProcessReply`, `arpSendProbe`, `arpSendReply`, `ipv4DispatchDatagram`, `ipv4UpdateMulticastFilter`, `ipv4DeriveInterfaceState`, `ipv4AcceptMulticastAddr`, `ipv4DropMulticastAddr`.

### Missing callee implementation/specification (15)

`arpTick`, `arpProcessPacket`, `arpSendRequest`, `arpCreateEntry`, `autoIpTick`, `autoIpGenerateAddr`, `icmpProcessEchoRequest`, `icmpSendErrorMessage`, `ipv4ProcessPacket`, `ipv4ProcessDatagram`, `ipv4SendPacket`, `ipv4ReassembleDatagram`, `ipv4FragTick`, `ipv4SearchFragQueue`, `ipv4TrapIgmpPacket`.

### Unresolved callback targets (2)

`autoIpLinkChangeEvent`, `autoIpChangeState`.

### Attempt exceeded wall-clock budget (24)

`arpEnable`, `arpRemoveStaticEntry`, `arpProcessRequest`, `arpFlushCache`, `arpSendQueuedPackets`, `arpFlushQueuedPackets`, `autoIpInit`, `autoIpStart`, `autoIpStop`, `autoIpDeinit`, `icmpProcessMessage`, `ipv4Init`, `ipv4SetHostAddrEx`, `ipv4LinkChangeEvent`, `ipv4SendDatagram`, `ipv4StringToAddr`, `ipv4AddrToString`, `ipv4FragmentDatagram`, `ipv4FlushFragQueue`, `ipv4DropFragDatagram`, `ipv4CheckFragOverlap`, `ipv4AddRouterAlertOption`, `ipv4JoinMulticastGroup`, `ipv4LeaveMulticastGroup`.

### Missing report coverage and unresolved callee frame (1)

`ipv4SetHostAddr`.

## GUI replay

Use the frozen checkout helper so source locations match the saved AST. These commands load saved Eva and rerun WP. They preserve the recorded prover goal limits; the batch runner’s process wall-clock cutoff is not imposed by the GUI. Fresh GUI outputs preserve the original evidence.

```sh
cd /home/moy/framac_by_llm_project/CycloneTCP/proof/frama-c/codebase/out-completion-restart-20261221/workspace/CycloneTCP
proof_run=proof/frama-c/codebase/out-completion-pass/run

python3 proof/frama-c/gui.py \
  "$proof_run/ipv4__auto_ip.c/autoIpStop/eva/autoIpStop/combined/command.txt"

python3 proof/frama-c/gui.py \
  "$proof_run/ipv4__ipv4_misc.c/ipv4TrapIgmpPacket/eva/ipv4TrapIgmpPacket/combined/command.txt"

python3 proof/frama-c/gui.py \
  "$proof_run/ipv4__ipv4.c/ipv4AddrToString/eva/ipv4AddrToString/combined/command.txt"

python3 proof/frama-c/gui.py \
  "$proof_run/ipv4__ipv4_multicast.c/ipv4DropMulticastAddr/eva/ipv4DropMulticastAddr/combined/command.txt"

python3 proof/frama-c/gui.py \
  "$proof_run/ipv4__auto_ip_misc.c/autoIpChangeState/eva/autoIpChangeState/combined/command.txt"

```

Run each GUI command separately. Editing current source does not update a loaded Eva state; regenerate Eva before validating a proposed annotation change.

The [machine-readable classification](ipv4-unproved-classification.json) records every identity and its separate WP/Eva/context outcomes. The [completed broad summary](completion-broad-results.json) contains the original results.
