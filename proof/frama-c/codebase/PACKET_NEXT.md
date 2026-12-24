# Packet handlers: metadata, initialization and dependency follow-up

This continues [PACKET_FOLLOWUP.md](PACKET_FOLLOWUP.md). It is a targeted retry,
not an updated whole-codebase total. Ordinary WP goals, context properties,
dependency checks and remaining callee/model obligations are separate claims.
The machine-readable evidence index is [packet-next-results.json](packet-next-results.json).
Diagnostic overrides remain unreviewed; they do not issue unconditional certificates.

The subsequent [checksum-range follow-up](CHECKSUM_RANGE.md) implements the slice
contracts described below and records fresh wrapper/caller checks. This document
retains the earlier checkpoint and its source-bound results.

## Changes and successful checks

- `netBufferChunkMetadataInitialized` now names `address`, `length` and `size`
  separately. Actual allocation initialized all these fields but left descriptor
  padding indeterminate. The former aggregate predicate rejected the allocated
  buffer in both ICMP and NBNS paths. The field-specific predicate removes those
  invalid caller checks; `netBufferAt` still closes all 53 independent WP goals.
  This repairs the contract without adding production writes to padding.
- The local string model now guarantees initialization of the bytes written by
  `memset`. This closes the last independent `ndpFlushDestCache` goal (8/8), under
  that explicit library-model assumption. The runner validates the exact change;
  it does not edit the installed library or weaken validity/frame requirements.
  A [standalone comparison and filing draft](../bugs/memset-initialization/README.md)
  reproduces the gap on Frama-C 33 and 34, with full-write and partial-write C-loop
  controls. No issue was submitted.
- A bounded increment assertion in `ndpProcessNeighborAdv`, proved with the
  existing `Memory` strategy's built-in `Wp.filter` tactic, avoids the Why3
  `unbound variable in of_term` failure for the duplicate-address loop variant.
  The assertion itself and both variant goals are Valid. Simply moving an
  unresolved goal into an assertion would not have counted as a fix.
- `--context-wp-strategy Memory` now preserves the requested tactic setting in
  the combined run and its GUI command. It is optional; the ordinary combined
  solver portfolio remains the default. Qed-only diagnostics ignore the strategy.
- Actual IPv4, TCP, IGMP, NBNS and allocation bodies are included in the packet
  Eva contexts. The NBNS context retains both an empty hostname and `PROOF`, plus
  an empty/tentative/valid first IPv4 address. It now reaches response construction
  and sending. Adding the actual IPv4 source selector removes the spurious
  uninitialized `ipAddr` result caused by its missing specification in the earlier
  bodyless call. Deeper send/fragment/checksum obligations remain.
- The NDP context now permits every local IPv6 address to have any enumerated
  state and arbitrary address bytes. Duplicate-address comparison is live.
  A null/non-null `ndpGetOption` return split, three branches of partition history
  and interprocedural history preserve the relation between the option pointer
  and `differentLinkLayerAddr`. Both later link-layer reads become Valid without
  an added input assumption. An equality-domain-only control did not resolve them.

Executable production C is unchanged by this follow-up. The incremental
[annotation patch](packet-next-annotations.patch) contains the metadata predicate
and loop hint; local model and runner/context edits are separate files.

## Remaining packet obligations

| Function | Independent WP | Combined target properties | Qualification |
| --- | --- | --- | --- |
| `ipv4ProcessDatagram` | 26/61 ordinary goals Valid | 62 Valid | Typed/union warnings and unresolved callees remain |
| `nbnsProcessMessage` | 16/31 | 31 Valid | Typed/union warnings; actual sending reaches unresolved callees |
| `ndpProcessNeighborAdv` | wall-clock timeout, no complete independent schedule | 166 Valid, 5 Dead; all scheduled combined WP goals Valid | Typed/union hypotheses; queue-dependent branch excluded |
| `ndpFlushDestCache` | 8/8 | 7 Valid | Assumes the recorded local memset model |
| `ipv6RemoveDefaultRouter` | 77/77 | 31 Valid | Bytes model and recorded constant treatment |
| `netBufferAt` | 53/53 | Generic standalone context remains inadequate | Actual packet allocation contexts were also checked |
| `netBufferGetLength` | 18/18 | Generic standalone context remains inadequate | Its ordinary independent goals remain Valid |
| `ipv6StringToAddr` | 203/208 | 117 Valid; 105/105 combined WP goals | Fresh ten-second replay; earlier comparison runs timed out on one invariant |

The buffer helpers' generic entry contexts retain Partial/Dead/Invalid-or-unreachable
properties; green WP goals after loading those states do not establish context
coverage. Packet contexts construct actual buffers, but their deeper callees still
need review. The NDP queue count is zero: five checks in the `n > 0` branch of
`ndpSendQueuedPackets`'s caller are Dead. They are not counted as proved.

Packet contexts use separate storage, a single initialized chunk of at most 512
bytes, zero offset, and a zero-start interface/context except for the explicitly
varied fields. Mutable globals have the recorded no-library-entry startup state.
They do not model every running stack state, aliases, concurrency or hardware.

The IPv6 string parser is also replayed as a model regression check. The final
fresh ten-second run proves all 105 combined WP goals and all 117 target properties,
under the new local model. Earlier comparison runs timed out on preservation of
the initialized output prefix at `ipv6/ipv6.c:2913`, including one ten-second run.
Keep that automation variability visible; it is not evidence that the new model
is semantically wrong or that a tactic alone fixes the invariant. The
[older all-green combined result](STRNCMP_ZERO_RETRY.md) retains its own provenance.
Independent WP still has four initialization checks and one invariant unresolved.

## Next blockers to investigate

1. **Checksum contracts require too much initialized storage.**
   `ipCalcChecksumEx` and `ipCalcUpperLayerChecksumEx` require every chunk byte
   initialized. ICMP, TCP and UDP construct a payload after reserving lower-layer
   header space; that prefix is not yet initialized and is outside the checksum
   slice. The resulting invalid callee requirements occur at `ipv4/icmp.c:481`,
   `core/tcp_misc.c:553` and `core/udp.c:884`. Define initialization for the actual
   offset/length across chunks, prove the slicing/loop facts, and retry all three
   callers. Do not initialize unrelated bytes or propagate an unnecessarily strong
   whole-buffer requirement merely to silence these checks. The replacement
   range contract has not been applied in this pass.
2. **Checksum loop precision and alignment.** The actual `ipCalcChecksum` body
   still has read, initialization and alignment alarms after pointer arithmetic
   and iteration merging. Its code tests alignment before word loads; the alarms
   are not by themselves a demonstrated misaligned C execution. Preserve the
   relationship among current pointer, remaining length and original buffer.
3. **Caller input validation.** The isolated IPv4 datagram context admits headers
   that the normal `ipv4ProcessPacket` caller rejects (header length below five
   words or beyond the available packet). A diagnostic header guard alone did
   not remove the downstream alarms. Establish the complete caller-to-handler
   range relation and distinguish malformed-context paths from reachable defects.
4. **Further actual bodies/effects.** IGMP still reaches a missing `netStartTimer`
   specification/body; its implementation is in `core/net_misc.c`. NBNS reaches
   `ipv4FragmentDatagram` without its actual body (`ipv4/ipv4_frag.c`). The current
   interface context has zero MTU, empty DNS requests/socket tables and no active
   NIC backend. Review those environment states and real initialization before
   claiming ordinary successful transmission or DNS-response coverage.
5. **Sound union model and queue coverage.** The three packet handlers still emit
   Typed/union diagnostics. A solved arithmetic goal or green context property
   list does not discharge those model hypotheses. Validate a compatible model
   and exercise nonempty packet queues with initialized descriptors and payloads.
6. **Independent IPv6 parser proof.** Inspect the four remaining initialization
   checks and invariant preservation in Bytes, and try proved byte/word bridge
   assertions. The combined context is now green; it does not discharge these
   general-contract goals. Keep resource/option comparisons matched.

## Bounded dependency validation

Both `ndpGetOption` and `ndpCheckOptions` have Valid `\from` clauses in a harness
with one distinct call site for every length 0 through 512. The 512 payload bytes
are arbitrary and initialized; the getter selector ranges over 0 through 255.
All 1,539 target-call precondition checks per harness are Valid. No length in the
bounded interval was removed. These checks do not cover larger buffers, all heaps
or all aliasing states, and they do not replace the helpers' independent WP runs.
Some Eva loop/assertion properties remain Unknown; dependency validity is a
separate result. The original interval-at-one-call-site checks remain Unknown.

[packet_dependencies.py](packet_dependencies.py) generates these finite contexts
and replays From using a fresh Eva command's configuration. To obtain such a base
command from a clean checkout, run the usual verifier with `--all-codebase
--individual --functions ndpGetOption ndpCheckOptions --contract-interfaces
--eva-before-wp --context-after-proved --continue-on-model-warnings`, the local
string model, and a new output directory. Then, for example:

```sh
python3 proof/frama-c/codebase/packet_dependencies.py \
  --function ndpGetOption \
  --eva-command proof/frama-c/codebase/out-dependency-base/ipv6__ndp_misc.c/ndpGetOption/eva/ndpGetOption/command.txt \
  --out proof/frama-c/codebase/out-dependency-getter
```

Repeat with `ndpCheckOptions` and a different output directory. The script records
commands, entry hashes, From properties and unresolved entry checks. The default
capacity is 512; `--prepare-only` writes the context and command without running it.

## Proof and GUI replay

From the repository root, with the recorded Frama-C/Why3/provers on PATH:

```sh
python3 proof/frama-c/codebase/verify_codebase.py \
  --all-codebase --individual \
  --selection-file proof/frama-c/codebase/packet-next-final-selection.json \
  --target-overrides proof/frama-c/codebase/packet-next-final-targets.json \
  --out proof/frama-c/codebase/out-packet-next/verified \
  --jobs 3 --prover-jobs 2 --timeout 10 --wall-timeout 180 \
  --eva-timeout 120 --context-wp-timeout 160 \
  --contract-interfaces --context-after-proved --continue-on-model-warnings \
  --string-model local-no-non-escaping --eva-before-wp

python3 proof/frama-c/codebase/verify_codebase.py \
  --all-codebase --individual \
  --selection-file proof/frama-c/codebase/packet-next-ndp-selection.json \
  --target-overrides proof/frama-c/codebase/packet-next-ndp-targets.json \
  --out proof/frama-c/codebase/out-packet-next/ndp-verified \
  --jobs 1 --prover-jobs 1 --timeout 5 --wall-timeout 90 \
  --eva-timeout 120 --context-wp-timeout 100 --context-wp-strategy Memory \
  --contract-interfaces --context-after-proved --continue-on-model-warnings \
  --string-model local-no-non-escaping --eva-before-wp
```

Use a new output directory for a new experiment; use `--resume` only with exactly
matching saved inputs/settings. The nonzero batch status reflects unresolved or
unreviewed targets; inspect its summary and integrity checks. Open the saved
combined analyses with:

```sh
python3 proof/frama-c/gui.py proof/frama-c/codebase/out-packet-next/verified/ipv4__ipv4.c/ipv4ProcessDatagram/eva/ipv4ProcessDatagram/combined/command.txt
python3 proof/frama-c/gui.py proof/frama-c/codebase/out-packet-next/verified/netbios__nbns_common.c/nbnsProcessMessage/eva/nbnsProcessMessage/combined/command.txt
python3 proof/frama-c/gui.py proof/frama-c/codebase/out-packet-next/ndp-verified/ipv6__ndp.c/ndpProcessNeighborAdv/eva/ndpProcessNeighborAdv/combined/command.txt
```

These commands load the recorded Eva state and run WP with the recorded model
and strategy. They do not update a saved AST after source/model edits: rerun Eva
first in that case. Add `--print` to inspect the generated GUI command.

## Validation and provenance

The first expanded batch was rejected because a new replay script was added
during its input snapshot. It remains diagnostic only (`final/`, `ndp-expanded/`).
The final records use separate frozen-input reruns (`verified/`, `ndp-verified/`).
Both final runs passed production-token and end-of-run input checks.
The earlier `replay/` is a valid but narrower-context experiment. Historical
results and raw logs were not overwritten.

Policy/GUI tests: 32 passed. Core regression suite: 52 passed. Codebase runner
tests: 8 passed. LEANin helper tests: 15 passed. The reusable skill now explains
field-only metadata, slice initialization, tactic scope, and the optional memset
model refinement. Its buffer example still has documented unresolved payload
and return-pointer checks; parsing it is not counted as a new proof.
