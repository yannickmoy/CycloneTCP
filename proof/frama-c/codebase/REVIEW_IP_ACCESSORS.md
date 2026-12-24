# Nine IPv4/IPv6 candidate reviews

Nine existing broad-sweep candidates passed a fresh independent WP run and a
separate generated-context Eva+WP run after review. No source, contract or target
setting was changed in this batch. Input, native-token and checkpoint checks pass.

| Function | Independent WP goals | Combined Valid target properties |
| --- | ---: | ---: |
| arpInit | 17 | 9 |
| arpSetReachableTime | 50 | 31 |
| arpSetProbeTimout | 50 | 31 |
| autoIpGetDefaultSettings | 10 | 8 |
| autoIpGetState | 14 | 18 |
| ipv4SetDefaultTtl | 15 | 16 |
| ipv6GetMtu | 17 | 18 |
| ipv6SetDefaultHopLimit | 17 | 17 |
| ipv6GetLinkLocalAddrState | 6 | 6 |

The review covers nullable/error branches, accessed fields and existing
validity/initialization/separation contracts. Both ARP timeout setters traverse
all cache slots with the existing bounds, frames, initialization invariant and
decreasing variant. Only matching-state entries whose timeout exceeds the new
bound change. These are runtime-safety and stated-contract results, not full
protocol correctness.

`arpInit` relies on the standard `memset` specification through `osMemset`.
The two direct leaf helpers have no callees. The other six functions use actual
`netLock`, `netUnlock`, `osAcquireMutex` and `osReleaseMutex` bodies, included and
inlined under the documented no-RTOS configuration. Its mutex operations are
empty; this does not prove mutual exclusion or another RTOS backend.

Combined results cover their generated entry contexts, while independent WP
uses the stated contracts. The x86_64 feature profile and local string model are
unchanged. Existing caller obligations remain. These nine reviewed successes
overlap the historical candidates and must not be added as nine new functions
in the historical cumulative index.

The [source-bound record](review-ip-accessors-results.json) contains exact results,
scope, commands and input/evidence hashes. All nine identities are linked from
the investigation queue.

## Replay

From the project root, with the recorded toolchain on PATH:

```sh
python3 proof/frama-c/codebase/verify_codebase.py \
  --all-codebase --individual \
  --selection-file proof/frama-c/codebase/review-ip-accessors-selection.json \
  --jobs 1 --prover-jobs 1 --timeout 5 --wall-timeout 60 \
  --diagnostic-wall-timeout 20 --eva-timeout 20 --context-wp-timeout 45 \
  --eva-before-wp --eva-gate-wp --contract-interfaces --context-after-proved \
  --string-model local-no-non-escaping \
  --out proof/frama-c/codebase/out-review-ip-accessors-replay
```

To inspect a retained combined proof:

```sh
python3 proof/frama-c/gui.py proof/frama-c/codebase/out-review-ip-accessors/first/ipv4__arp.c/arpSetReachableTime/eva/arpSetReachableTime/combined/command.txt
```

Use the outer function `command.txt` for independent WP. Other functions follow
the same `source__file.c/function` output-directory pattern.
