# Restoring substantive function coverage

Follow-up to [MEM_POOL_FREE.md](MEM_POOL_FREE.md). [Evidence index](feature-bodies-results.json), [profile-selection patch](feature-bodies-profile.patch).

Five old unresolved entries were analyzed with their substantive feature branches disabled. Their small schedules did not establish the behavior their names suggest. The unit profiles now enable HTTP server WebSocket upgrades, HTTP/WebSocket basic and digest formatting/checking, and SNMPv3 report formatting. The secure HTTP upgrade also enables WebSocket TLS so its callee declaration and structure layout exist. This changes analysis coverage, not executable production C.

The frozen replay verifies actual calls in each preprocessed function body, plus a nontrivial WP schedule. Native C token/preprocessor checks and all nine profile tests pass. No branch was disabled to improve a result.

| Function | Qed-only baseline goals Valid | Eva baseline status |
| --- | --- | --- |
| `httpUpgradeToWebSocket` | 8/22 | completed |
| `httpCheckPassword` | 96/180 | completed |
| `httpAddAuthenticateField` | 32/74 | completed |
| `snmpFormatReportPdu` | 81/149 | tool_error |
| `webSocketAddAuthorizationField` | 78/141 | completed |

These are baselines, not completed proofs. The SNMP run reaches an unbounded generated `snmpInitMessage` frame with a missing `\from` clause, followed by other missing callee bodies. HTTP upgrade reaches unresolved connection/callee-pointer validity. Authentication/formatting contexts retain initialization, string and allocation/callee obstructions; Dead paths do not count as validation. Exact statuses, configurations, commands and tool versions are indexed in JSON.

Cryptographic routines are dependencies for ordinary C runtime-safety analysis only; no cryptographic security or hardness property is claimed. Basic and digest branches remain enabled together. The SNMP profile retains the default enabled v1/v2c branches alongside v3; optional MIB counter implementations are outside this baseline unless separately enabled.

The next dependency to investigate is `snmpInitMessage`, then `snmpComputeMessageOverhead`, before retrying the actual report formatter. The remaining HTTP/WebSocket entries and the wider queue stay open. Earlier results retain their original source/configuration manifests.
