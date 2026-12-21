# IPv4/IPv6 wall-timeout contract replay

Of the **41 selected functions, 24 have accepted independent WP proofs**. This includes four recent regression targets and **20 additional independent proofs**. 2 more pass combined Eva/WP only in generated entry contexts. 17 remain without an independent proof. All 41 compile in the final profile.

Selection is pinned in [ip-wall-timeout-selection.json](ip-wall-timeout-selection.json): every IPv4/IPv6 definition whose independent status was `wall_timeout` in `eva-local-results.json`, even when its combined status differed. Four already-proved functions were included as regression checks.

The [annotation/configuration patch](ip-wall-timeout-contracts.patch) and [source-bound result record](ip-wall-timeout-results.json) retain the exact profiles, inputs, tools, reports and individual outcomes. Counts combine the completed runs listed in that record; no historical result was silently re-certified.

## Changes and proof scope

- Added 36 candidate entry contracts, readable/writable pointer and initialization requirements, count/capacity bounds, frames, loop invariants and variants. Existing annotations on the five previously reviewed targets were retained.
- Added intermediate initialization assertions, including byte-range facts matching the libc model. All assertions in accepted functions are proved; two bridge assertions remain unproved independently in `ipv6MulticastFilter`. The source-selector interface hint now must be null or a readable interface.
- Enabled `SOCKET_MAX_MULTICAST_SOURCES=4` in the proof configuration, alongside the existing four IPv4/IPv6 sources, so the per-socket source-filtering fields and loops are present. This is a proof-profile change, not a production-code change.
- Used Eva first, then independent WP with Alt-Ergo, Z3 and CVC5 available, and separate combined attempts where needed. Six refined targets use direct SMT hints.
- Used the explicitly selected local string model without `non_escaping`; standard-library termination/effects remain modeled assumptions. Caller entry requirements remain separate from obligations inside the function.
- Executable C is unchanged. Native token/preprocessing checks and 28 codebase runner tests pass. No code change was applied to conceal an unresolved goal.

The new contracts of unresolved functions are **candidates, not proved guarantees**. Missing callee effects, ownership, or structural invariants must still be supplied and checked. In particular, no terminating variant was invented for an arbitrary cyclic fragment-hole chain. Proof failures below are not, by themselves, confirmed C defects.

## Replay

From the repository root, using a fresh ignored output directory:

```sh
python3 proof/frama-c/codebase/verify_codebase.py --dirs ipv4 ipv6 \
  --selection-file proof/frama-c/codebase/ip-wall-timeout-selection.json --individual \
  --string-model local-no-non-escaping --eva-before-wp \
  --jobs 3 --prover-jobs 1 --timeout 5 --wall-timeout 180 \
  --eva-timeout 30 --context-wp-timeout 60 \
  --out proof/frama-c/codebase/out-ip-wall-timeout-replay
```

Exit 1 is expected while any independent target remains unresolved. Inspect `context_proof` separately. The table opens independent WP; where available, load the corresponding `eva/FUNCTION/combined/command.txt` for WP on the saved Eva state. Historical output paths must be regenerated in a clean checkout.

## Per-function results

| Function | Independent WP | Combined-only success | GUI command |
|---|---|---|---|
| `arpFlushCache` | `wall_timeout` | — | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-ip-wall-timeout-contracts-pass2/ipv4__arp_cache.c/arpFlushCache/command.txt` |
| `autoIpResetConfig` | `proved` | — | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-ip-wall-timeout-contracts-pass2/ipv4__auto_ip_misc.c/autoIpResetConfig/command.txt` |
| `ipv4AddrToString` | `unproved` | — | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-ip-wall-timeout-contracts-pass2/ipv4__ipv4.c/ipv4AddrToString/command.txt` |
| `ipv4StringToAddr` | `unproved` | — | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-ip-wall-timeout-contracts-refined/ipv4__ipv4.c/ipv4StringToAddr/command.txt` |
| `ipv4CheckFragOverlap` | `wall_timeout` | — | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-ip-wall-timeout-contracts-pass2/ipv4__ipv4_frag.c/ipv4CheckFragOverlap/command.txt` |
| `ipv4InsertHole` | `wall_timeout` | — | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-ip-wall-timeout-contracts-pass2/ipv4__ipv4_frag.c/ipv4InsertHole/command.txt` |
| `ipv4CheckDestAddr` | `proved` | — | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-ip-wall-timeout-contracts-pass2/ipv4__ipv4_misc.c/ipv4CheckDestAddr/command.txt` |
| `ipv4CheckSourceAddr` | `proved` | — | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-ip-wall-timeout-contracts-pass2/ipv4__ipv4_misc.c/ipv4CheckSourceAddr/command.txt` |
| `ipv4GetBroadcastAddr` | `proved` | — | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-ip-wall-timeout-contracts-pass2/ipv4__ipv4_misc.c/ipv4GetBroadcastAddr/command.txt` |
| `ipv4IsLocalHostAddr` | `proved` | — | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-ip-wall-timeout-contracts-pass2/ipv4__ipv4_misc.c/ipv4IsLocalHostAddr/command.txt` |
| `ipv4SelectDefaultGateway` | `proved` | — | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-ip-wall-timeout-contracts-pass2/ipv4__ipv4_misc.c/ipv4SelectDefaultGateway/command.txt` |
| `ipv4SelectSourceAddr` | `proved` | — | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-ip-wall-timeout-contracts-final/ipv4__ipv4_misc.c/ipv4SelectSourceAddr/command.txt` |
| `ipv4UpdateErrorStats` | `proved` | — | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-ip-wall-timeout-contracts-pass2/ipv4__ipv4_misc.c/ipv4UpdateErrorStats/command.txt` |
| `ipv4UpdateInStats` | `proved` | — | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-ip-wall-timeout-contracts-pass2/ipv4__ipv4_misc.c/ipv4UpdateInStats/command.txt` |
| `ipv4UpdateOutStats` | `proved` | — | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-ip-wall-timeout-contracts-pass2/ipv4__ipv4_misc.c/ipv4UpdateOutStats/command.txt` |
| `ipv4CreateMulticastFilterEntry` | `proved` | — | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-ip-wall-timeout-contracts-pass2/ipv4__ipv4_multicast.c/ipv4CreateMulticastFilterEntry/command.txt` |
| `ipv4DeriveInterfaceState` | `blocked` | — | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-ip-wall-timeout-contracts-pass2/ipv4__ipv4_multicast.c/ipv4DeriveInterfaceState/command.txt` |
| `ipv4JoinMulticastGroup` | `wall_timeout` | — | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-ip-wall-timeout-contracts-pass2/ipv4__ipv4_multicast.c/ipv4JoinMulticastGroup/command.txt` |
| `ipv4LeaveMulticastGroup` | `wall_timeout` | — | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-ip-wall-timeout-contracts-pass2/ipv4__ipv4_multicast.c/ipv4LeaveMulticastGroup/command.txt` |
| `ipv4MulticastFilter` | `proved` | — | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-ip-wall-timeout-contracts-pass2/ipv4__ipv4_multicast.c/ipv4MulticastFilter/command.txt` |
| `ipv4RemoveSrcAddr` | `proved` | — | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-ip-wall-timeout-contracts-refined/ipv4__ipv4_multicast.c/ipv4RemoveSrcAddr/command.txt` |
| `ipv6SetPrefix` | `wall_timeout` | yes | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-ip-wall-timeout-contracts-pass2/ipv6__ipv6.c/ipv6SetPrefix/command.txt` |
| `ipv6CheckFragOverlap` | `wall_timeout` | — | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-ip-wall-timeout-contracts-pass2/ipv6__ipv6_frag.c/ipv6CheckFragOverlap/command.txt` |
| `ipv6InsertHole` | `wall_timeout` | — | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-ip-wall-timeout-contracts-pass2/ipv6__ipv6_frag.c/ipv6InsertHole/command.txt` |
| `ipv6CheckDestAddr` | `proved` | — | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-ip-wall-timeout-contracts-pass2/ipv6__ipv6_misc.c/ipv6CheckDestAddr/command.txt` |
| `ipv6FlushAddrList` | `wall_timeout` | — | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-ip-wall-timeout-contracts-pass2/ipv6__ipv6_misc.c/ipv6FlushAddrList/command.txt` |
| `ipv6GetAddrState` | `proved` | — | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-ip-wall-timeout-contracts-pass2/ipv6__ipv6_misc.c/ipv6GetAddrState/command.txt` |
| `ipv6IsAnycastAddr` | `proved` | — | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-ip-wall-timeout-contracts-pass2/ipv6__ipv6_misc.c/ipv6IsAnycastAddr/command.txt` |
| `ipv6IsLocalHostAddr` | `proved` | — | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-ip-wall-timeout-contracts-pass2/ipv6__ipv6_misc.c/ipv6IsLocalHostAddr/command.txt` |
| `ipv6IsTentativeAddr` | `proved` | — | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-ip-wall-timeout-contracts-pass2/ipv6__ipv6_misc.c/ipv6IsTentativeAddr/command.txt` |
| `ipv6RemoveAddr` | `wall_timeout` | — | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-ip-wall-timeout-contracts-pass2/ipv6__ipv6_misc.c/ipv6RemoveAddr/command.txt` |
| `ipv6CompareSrcAddrLists` | `proved` | — | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-ip-wall-timeout-contracts-pass2/ipv6__ipv6_multicast.c/ipv6CompareSrcAddrLists/command.txt` |
| `ipv6DeriveInterfaceState` | `blocked` | — | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-ip-wall-timeout-contracts-pass2/ipv6__ipv6_multicast.c/ipv6DeriveInterfaceState/command.txt` |
| `ipv6FindMulticastFilterEntry` | `proved` | — | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-ip-wall-timeout-contracts-pass2/ipv6__ipv6_multicast.c/ipv6FindMulticastFilterEntry/command.txt` |
| `ipv6FindSrcAddr` | `proved` | — | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-ip-wall-timeout-contracts-pass2/ipv6__ipv6_multicast.c/ipv6FindSrcAddr/command.txt` |
| `ipv6LeaveMulticastGroup` | `wall_timeout` | — | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-ip-wall-timeout-contracts-pass2/ipv6__ipv6_multicast.c/ipv6LeaveMulticastGroup/command.txt` |
| `ipv6MulticastFilter` | `unproved` | yes | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-ip-wall-timeout-filter-final/ipv6__ipv6_multicast.c/ipv6MulticastFilter/command.txt` |
| `ndpFindDestCacheEntry` | `proved` | — | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-ip-wall-timeout-contracts-pass2/ipv6__ndp_cache.c/ndpFindDestCacheEntry/command.txt` |
| `ndpFindNeighborCacheEntry` | `proved` | — | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-ip-wall-timeout-contracts-final/ipv6__ndp_cache.c/ndpFindNeighborCacheEntry/command.txt` |
| `ndpFlushNeighborCache` | `wall_timeout` | — | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-ip-wall-timeout-contracts-pass2/ipv6__ndp_cache.c/ndpFlushNeighborCache/command.txt` |
| `ndpAddOption` | `proved` | — | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-ip-wall-timeout-contracts-final/ipv6__ndp_misc.c/ndpAddOption/command.txt` |

## Remaining issues

| Function | Reason / next specification work |
|---|---|
| `arpFlushCache` | Queue flushing and buffer deallocation lack usable side-effect/ownership specifications; loop framing and memory-model obligations remain. |
| `ipv4AddrToString` | Two sprintf preconditions about validity of the format literal remain unproved with the selected Bytes/constant settings; formatter frame and pointer-result model hypotheses also need treatment. |
| `ipv4StringToAddr` | Five string-offset, suffix-validity and unchanged-input loop-invariant preservation goals remain unproved (127/132 goals pass). |
| `ipv4CheckFragOverlap` | A coherent multi-part-buffer/hole-list contract is missing: lookup results, safe hole reads, ordered/acyclic links for a decreasing rank, and drop/deallocation effects. No variant was invented for arbitrary cyclic links. |
| `ipv4InsertHole` | The hole lookup needs a writable-result contract backed by the multi-part-buffer representation; pointed-to hole initialization and alias/frame obligations remain. |
| `ipv4DeriveInterfaceState` | Enabled source filtering exposes union-model warnings and the unspecified external socketFindMulticastSrcAddr call. Add/remove helpers need effect/count postconditions for loop framing and decrease. |
| `ipv4JoinMulticastGroup` | The lookup/create results need usable pointer postconditions, and the multicast-update call needs a verified specification; timeout is not a confirmed code defect. |
| `ipv4LeaveMulticastGroup` | The lookup result needs usable pointer postconditions and the multicast-update call needs a verified specification. |
| `ipv6SetPrefix` | Independent WP remains time-limited on its Bytes memory goals; combined Eva/WP succeeds only in its generated entry context. |
| `ipv6CheckFragOverlap` | A coherent multi-part-buffer/hole-list contract is missing: lookup results, safe hole reads, ordered/acyclic links for a decreasing rank, and drop/deallocation effects. No variant was invented for arbitrary cyclic links. |
| `ipv6InsertHole` | The hole lookup needs a writable-result contract backed by the multi-part-buffer representation; pointed-to hole initialization and alias/frame obligations remain. |
| `ipv6FlushAddrList` | ipv6SetAddr and its transitive network/callback effects need usable contracts to preserve iteration and memory facts. |
| `ipv6RemoveAddr` | ipv6SetAddr and its transitive network/callback effects need usable contracts to preserve iteration and memory facts. |
| `ipv6DeriveInterfaceState` | The external socketFindMulticastSrcAddr call and add/remove helpers need specifications, including count changes needed for the shrinking-list variant. |
| `ipv6LeaveMulticastGroup` | The lookup result needs usable pointer postconditions and the multicast-update call needs a verified specification. |
| `ipv6MulticastFilter` | Two byte-range initialization bridge assertions remain unproved independently; combined Eva/WP succeeds in its generated entry context. |
| `ndpFlushNeighborCache` | Queue flushing, error-packet transmission and buffer deallocation need callee/ownership specifications; loop framing remains unresolved. |

For runs stopped before a complete SMT report, supplemental Qed-only diagnostics enumerate obligations under `out-ip-wall-timeout-diagnostics/`. These are **not certificates** and do not change acceptance counts. The formatter diagnostic isolates the failed format-literal properties; no buffer-overflow claim is inferred from them.
