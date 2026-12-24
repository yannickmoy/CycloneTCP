# Packet-processing follow-up

Continued in [PACKET_NEXT.md](PACKET_NEXT.md), with field-only descriptor metadata,
the local memset guarantee, bounded dependency checks and expanded packet contexts.
The results below retain their original source/model provenance.

This pass investigates three unresolved union/bitfield packet processors and nine
supporting functions. It is not a new whole-codebase sweep. Ordinary independent
WP goals, Eva/combined properties, dependency validation and unresolved callee/model
assumptions are reported separately. Target overrides remain `unreviewed_target`
even when every ordinary WP goal passes; no unconditional certificate is issued
by these experimental profiles.

## Changes

- Added bounded `assigns`/`\from` information to the IPv4 error-statistics and NDP
  helpers. `ndpGetOption` now guarantees readable, initialized storage for at least
  eight bytes on a non-null return. Its option-length bytes are direct dependencies
  of the computed pointer offset; selector/branch-only dependencies stay indirect.
- Added a router-removal contract, bounded loop frame, invariants and variant,
  plus a destination-cache frame and initialization assertion. The detailed router
  contract is conditional on NDP support because only that configuration flushes
  the destination cache. The baseline checker recognizes only the exact new
  annotation-only branch form, with tests rejecting executable content in either
  branch. Production C operations are unchanged by this follow-up.
- Replaced NBNS's whole-UDP-header initialization requirement with its four fixed
  fields. `UdpHeader` has a flexible array member. The whole-object form crashed
  WP on both tested releases; the reduced [reproducer](../bugs/wp-flexible-initialization/README.md)
  and local issue draft preserve failing and working controls.
- Added concrete Eva contexts for option parsers, cache lookup, statistics and
  router removal. The NDP packet context now varies the first cache entry's state,
  addresses and router flag and links actual parser/cache/router/NIC bodies.
  Later paths are reached; an all-empty neighbor cache is not used as evidence for
  those updates. Packet queues and the remaining neighbor entries are still empty.
- Compared buffer-helper inlining against modular calls with the real bodies
  available to Eva. Inlining loses Eva's parameter-entry fact in a
  [small control](../bugs/eva-inline-pre/README.md) on Frama-C 33 and 34. WP proves
  that reduced identity assertion; this is not an unsoundness claim. The actual
  buffer helpers were independently rechecked before using the modular setup.

## Results

The machine-readable [result index](packet-followup-results.json) binds each result
to its attempt, command/report hashes, model and input manifest. Later attempts do
not recertify earlier inputs. Counts below cover distinct functions, including
previously proved helpers rechecked for caller use; they are not a count of newly
proved functions. All project runs use Frama-C 33, the local string model and the
Qed/Alt-Ergo/Z3/CVC5 portfolio. The small tool reproducers also test 34.

| Function | Independent WP goals | Combined target properties |
| --- | --- | --- |
| `ipv4ProcessDatagram` | 26/61 | 56 Valid, 4 Unknown, 2 Partially proven |
| `ipv4UpdateErrorStats` | 44/44 | 43 Valid |
| `ipv6RemoveDefaultRouter` | 77/77 | 31 Valid |
| `nbnsProcessMessage` | 16/31 | 31 Valid |
| `ndpChangeState` | 6/6 | 6 Valid |
| `ndpCheckOptions` | 28/28 | 22 Valid |
| `ndpFindNeighborCacheEntry` | 43/43 | 22 Valid |
| `ndpFlushDestCache` | 7/8 | 7 Valid |
| `ndpGetOption` | 61/61 | 34 Valid |
| `ndpProcessNeighborAdv` | wall_timeout | 154 Valid, 15 Dead, 1 Partially proven |
| `netBufferAt` | 53/53 | 4 Partially proven, 13 Valid, 14 Dead, 1 Invalid or unreachable |
| `netBufferGetLength` | 18/18 | 10 Valid, 3 Partially proven, 1 Dead, 1 Invalid or unreachable |

Eight helper schedules have all **330 ordinary independent WP goals Valid**.
These include revalidated helpers, not eight newly proved functions. Separate
dependency checks and the explicit contracts/models remain qualifications.
`ndpFlushDestCache` still has one independent byte-initialization assertion
unproved after `memset`; its context result is complete. Both buffer helpers have complete independent proofs but unsuitable standalone
generated Eva contexts; their Invalid/unreachable and Dead properties are retained
above. The packet callers use separate constructed buffer contexts.

The router-removal result includes **77/77 independent goals**, **31/31 combined
properties**, and a consistent `terminates \true` at declaration and definition.
A loop invariant preserves the input address's byte-view initialization.

For the packet processors:

- **IPv4 datagram:** the missing statistics dependencies no longer abort Eva.
  Four target-body properties remain Unknown after combining analyses; five WP
  goals remain unresolved. The dispatcher has open effects, so Eva loses the
  validity/provenance/alignment of `interface->netContext` before statistics are
  accessed. An entry requirement alone cannot establish preservation through a
  call with unspecified effects. Review protocol-handler and callback effects.
- **NBNS message:** all 31 target-body properties are Valid in the modular-buffer
  Eva+WP run (two residual WP goals). This is qualified by Typed-union warnings,
  the target's open frame and unverified query/response-handler contracts.
- **NDP advertisement:** target RTE checks complete in the stated context, but
  duplicate-address paths excluded by its empty address list remain Dead. The
  remaining loop-variant goal fails in Why3 translation with
  `Invalid_argument("unbound variable in of_term")` for Alt-Ergo, Z3 and CVC5.
  Disabling pruning, ordinary filtering, initialization filtering or parasite
  filtering separately did not fix it. Typed union warnings, memory hypotheses
  and a missing queue-helper frame remain; this is not a completed proof.

Callee closure also remains explicit: Eva flags the buffer range predicate, parser
invariants and recursive NIC reachability predicate in the packet context. Separate
helper proofs help, but no claim is made that every actual-callee property was
closed in one saved packet context.

## Dependency validation

`-from-verify-assigns -show-indirect-deps -deps` was run separately on the real
bodies. The statistics and state-change clauses validate in their contexts.
The option checker remains Unknown with a varying length, but validates for the
512-byte constant-length control. The getter and cache lookup initially retained Unknown indirect-dependency checks.
A [reduced validator comparison](../bugs/from-direct-pointer/README.md) on 33 and 34
showed that redundant explicit indirect copies were needed for dependencies already
listed as direct. With that workaround, the concrete cache context and fixed
512-byte getter context validate their clauses. The getter's varying-length
context remains Unknown. These scoped checks are not silently included in WP's
green goal counts. The negative control with a genuinely missing direct offset
input remains Unknown; ordinary WP still proves its unrelated four goals.

## Entry contexts and replay

Packet contexts use one initialized arbitrary 512-byte chunk with length 0..512,
zero offset, and separate interface/context/ancillary storage. NBNS includes all
pseudo-header length choices through the IPv6-header size; the NDP context includes
all TTL values and arbitrary pseudo-header/packet bytes, but one varying neighbor
entry, zero address/router lists and empty queues. Parser contexts cover lengths
0..512 and all byte-valued option selectors. The standalone router context varies
all router-list and destination-cache bytes. These scopes exclude other heaps and
alias patterns; inspect the versioned context files and `proof_policy.py` metadata.

From the repository root, use a fresh output directory and the recorded toolchain
on PATH:

```sh
python3 proof/frama-c/codebase/verify_codebase.py \
  --all-codebase --individual \
  --selection-file proof/frama-c/codebase/packet-closure-selection.json \
  --target-overrides proof/frama-c/codebase/packet-closure-targets.json \
  --out proof/frama-c/codebase/out-packet-human \
  --jobs 3 --prover-jobs 1 --timeout 5 --wall-timeout 90 \
  --eva-timeout 100 --context-wp-timeout 60 \
  --contract-interfaces --context-after-proved --continue-on-model-warnings \
  --string-model local-no-non-escaping --eva-before-wp
```

The `packet-followup`, `packet-final`, `packet-consolidated` and
`packet-from-workaround` selection/target pairs
replay the other recorded subsets. Target overrides are experimental and cannot
promote themselves to reviewed certificates. A nonzero runner exit is expected
while independent proofs or qualifications remain unresolved.

GUI replay, using the existing saved Eva state and the same WP settings:

```sh
python3 proof/frama-c/gui.py \
  proof/frama-c/codebase/out-packet-followup/helper-closure-guarded/netbios__nbns_common.c/nbnsProcessMessage/eva/nbnsProcessMessage/combined/command.txt
python3 proof/frama-c/gui.py \
  proof/frama-c/codebase/out-packet-followup/helper-closure-guarded/ipv4__ipv4.c/ipv4ProcessDatagram/eva/ipv4ProcessDatagram/combined/command.txt
python3 proof/frama-c/gui.py \
  proof/frama-c/codebase/out-packet-followup/consolidated/ipv6__ndp.c/ndpProcessNeighborAdv/eva/ndpProcessNeighborAdv/combined/command.txt
```

Raw `out-*` directories are ignored. A clean checkout must regenerate them first;
replace the output prefix in GUI commands after the human replay. An old saved
project retains its parsed contracts; rerun Eva from source after changing them.
No external issue was submitted. No executable project C fix was needed in this
follow-up; all production changes here are annotations.

## Validation

Native approved-token checks passed before and after each completed runner batch.
The runner/policy/baseline suites passed 58 tests; LEANin passed 14 helper tests.
The new baseline controls reject executable content hidden in either annotation
branch. Four GUI commands passed `--print` validation, and local report/skill links
were checked. Both new reduced Eva/From investigations were replayed on Frama-C
33 and 34. No external issue or patch was submitted.
