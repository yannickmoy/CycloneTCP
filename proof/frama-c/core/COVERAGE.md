# Core coverage after the authorized fixes

All 297 previously unresolved functions were retried, together with the previously proved 98. **137 of 395 functions now have accepted conditional proofs; 258 remain unresolved.**

There are 39 newly proved functions and 0 regressions relative to the annotation-only record. All six fixed functions pass. The full-core completion gate remains false.

WP: 134 functions, 3529 obligations including 2200 runtime-safety subgoals. Eva: 3 harness-scoped functions, 154 target properties including 125 runtime-safety properties. These are different counting units.

| Translation unit | Functions | Accepted proofs | Newly proved | Unresolved |
|---|---:|---:|---:|---:|
| `core/bsd_socket.c` | 38 | 0 | 0 | 38 |
| `core/bsd_socket_misc.c` | 8 | 7 | 0 | 1 |
| `core/bsd_socket_options.c` | 79 | 61 | 1 | 18 |
| `core/ethernet.c` | 14 | 2 | 2 | 12 |
| `core/ethernet_misc.c` | 11 | 1 | 0 | 10 |
| `core/ip.c` | 16 | 2 | 2 | 14 |
| `core/net.c` | 39 | 22 | 22 | 17 |
| `core/net_mem.c` | 14 | 3 | 2 | 11 |
| `core/net_misc.c` | 16 | 5 | 0 | 11 |
| `core/nic.c` | 11 | 0 | 0 | 11 |
| `core/ping.c` | 8 | 2 | 2 | 6 |
| `core/raw_socket.c` | 7 | 0 | 0 | 7 |
| `core/socket.c` | 43 | 18 | 2 | 25 |
| `core/socket_misc.c` | 11 | 2 | 2 | 9 |
| `core/tcp.c` | 13 | 3 | 0 | 10 |
| `core/tcp_fsm.c` | 12 | 0 | 0 | 12 |
| `core/tcp_misc.c` | 35 | 7 | 2 | 28 |
| `core/tcp_timer.c` | 7 | 0 | 0 | 7 |
| `core/udp.c` | 13 | 2 | 2 | 11 |

## Unresolved outcomes

- `blocked`: 187.
- `invalid_report`: 16.
- `unproved`: 5.
- `wall_timeout`: 50.

`blocked` means Frama-C reported a categorical dependency/model problem, so the attempt stopped early without acceptance. `wall_timeout` means the per-function limit was exceeded. `invalid_report` includes conservative rejection of missing or zero RTE coverage without a reviewed exception. `unreviewed_target` would require dependency review before promotion. None of these statuses establishes a C defect.

The previously recorded IPv6 return, timeout overflow and TCP option-length defects are fixed. `macAddrToEui64` remains unproved under the supported Bytes model; its Typed run was rejected for unsound-union warnings. Other remaining functions need further contracts, dependency specifications and memory/loop reasoning.

All 19 translation units pass native C11 syntax, Frama-C parsing and byte-identical preprocessing against **upstream plus the exact six authorized fixes**. All 395 functions are present. Trace-disabled dump functions and memory-pool-disabled initialization are proved only in that selected configuration.

The [per-function JSON](coverage.json) includes source locations, status changes, counts and diagnostic excerpts. [Recorded results](recorded-results.json) bind outcomes to source, configuration and Common dependency hashes. Full local reports and exact commands are under `out-retry-final/`; [replay instructions](README.md) regenerate them.

This remains conditional function/harness verification, not a proof of all callers, all preprocessor branches, concurrency or hardware behavior.
