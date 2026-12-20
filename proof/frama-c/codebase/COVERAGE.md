# Codebase coverage

**Historical full-codebase snapshot:** the subsequent authorized `ipv4CompPrefix`
fix now has a [successful targeted proof](PREFIX_FIX.md). The counts and JSON
records below describe the pre-fix run and have not been relabeled as a current
whole-codebase replay.

The final run accounts for **6,613 production functions**. **214 distinct functions have accepted conditional proofs across the recorded profiles; 6,399 remain unresolved.** This includes 72 IPv4/IPv6 proofs in the new profile and 137 freshly replayed core proofs in the original core profile, plus 5 freshly replayed HTTP utility proofs. They do not form a compositional whole-stack theorem. Older HTTP/TCP/core records are historical and are not counted without a fresh replay.

All **282 IPv4/IPv6 functions were present and attempted individually**. Their outcomes: 72 proved, 158 blocked, 42 wall_timeout, 2 invalid_report, 8 unproved.

IPv4/IPv6 WP results discharge 1,254 obligations, including 731 runtime-safety subgoals. 20 accepted functions have trace-disabled bodies; their annotations are configuration-guarded. Other results remain conditional on their documented object, initialization, bound and separation requirements.

The separate core replay discharges 3,529 WP obligations (2,200 runtime-safety subgoals) and 154 target Eva properties (125 runtime-safety properties). The HTTP replay discharges 3,152 obligations (533 runtime-safety subgoals), including its auxiliary string checks. These are separate profiles, not obligations of a single composed proof.

The HTTP runner reports all six utility reports valid, but the stricter codebase warning gate rejects `httpEncodeHexString` because of additional memory-model hypotheses. Only five HTTP functions are counted here. The other accepted HTTP counts include separately checked auxiliary `strlen` obligations.

## Main codebase-run outcomes

| Outcome | Function definitions |
|---|---:|
| `blocked` | 3,465 |
| `configuration_excluded` | 8 |
| `invalid_report` | 2 |
| `native_compile_error` | 2,953 |
| `proved` | 72 |
| `unproved` | 8 |
| `wall_timeout` | 105 |

Outside IPv4/IPv6, unreviewed functions are attempted in translation-unit batches. A blocked or timed-out batch does not give an independent diagnosis for each member. Compilation blockers and configuration exclusions never count as proofs. Inspect each function's attempt/profile reference in [coverage.json](coverage.json).

The source inventory has 479 C files and 968 C/header files. 466 translation units contain functions and were attempted; the remaining 13 contain data but no discovered function definitions. Profile outcomes: 217 native_compile_error, 249 parsed. Native syntax and byte-identical preprocessing against upstream plus the six authorized fixes pass for every parsed unit. All 23 IPv4/IPv6 units pass.

## Per-directory coverage across the recorded profiles

| Directory | Functions | Accepted conditional proofs | Unresolved |
|---|---:|---:|---:|
| `coap` | 143 | 0 | 143 |
| `core` | 395 | 137 | 258 |
| `dhcp` | 63 | 0 | 63 |
| `dhcpv6` | 74 | 0 | 74 |
| `dns` | 21 | 0 | 21 |
| `dns_sd` | 27 | 0 | 27 |
| `drivers` | 3964 | 0 | 3964 |
| `echo` | 12 | 0 | 12 |
| `ftp` | 109 | 0 | 109 |
| `http` | 104 | 5 | 99 |
| `igmp` | 77 | 0 | 77 |
| `ipv4` | 110 | 40 | 70 |
| `ipv6` | 172 | 32 | 140 |
| `lldp` | 137 | 0 | 137 |
| `llmnr` | 8 | 0 | 8 |
| `mdns` | 46 | 0 | 46 |
| `mibs` | 255 | 0 | 255 |
| `mld` | 40 | 0 | 40 |
| `modbus` | 120 | 0 | 120 |
| `mqtt` | 69 | 0 | 69 |
| `mqtt_sn` | 149 | 0 | 149 |
| `nat` | 24 | 0 | 24 |
| `netbios` | 10 | 0 | 10 |
| `ntp` | 7 | 0 | 7 |
| `nts` | 42 | 0 | 42 |
| `ppp` | 178 | 0 | 178 |
| `smtp` | 36 | 0 | 36 |
| `snmp` | 101 | 0 | 101 |
| `sntp` | 15 | 0 | 15 |
| `syslog` | 8 | 0 | 8 |
| `tftp` | 43 | 0 | 43 |
| `web_socket` | 54 | 0 | 54 |

## Limits and findings

`ipv4CompPrefix` retains a confirmed signed-shift defect for ordinary prefix lengths. Its contract does not exclude those inputs. The [finding and unapplied proposal](FINDINGS.md) include a maintained native reproducer. No new executable fix was applied.

Missing SDK/crypto headers, unsupported configurations, missing callee specifications, incomplete loop/memory reasoning and solver limits prevent broader certification. An unresolved result does not by itself establish a C defect. Whole-stack callers, all conditional branches, concurrency and hardware behavior are not proved.

The annotated core targets and HTTP utilities were freshly replayed in their original profiles after annotation guards were added. Accepted supplementary proofs are identified by each row using its additional_proof field; they do not change the main batch outcomes. All 77 tests pass. The original signed-shift reproducer fails as expected while the temporary unsigned candidate passes lengths 0–33.

[Recorded results](recorded-results.json) bind configurations, inputs, Common, reports and logs to hashes. [Replay instructions](README.md) regenerate the local logs. The full-core and full-codebase theorems remain incomplete.
