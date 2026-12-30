# DHCPv6 forwarding — qualified error-path investigation

Reviewed/accepted/certified: **false**. Source-bound worker evidence; full forwarding, packet and backend behavior remains unresolved. Current profile enables IPv6/relay/raw sockets and disables RTOS support and TRACE logging.

Both targets form pointers into `context->buffer` before calling actual `socketReceiveFrom`. The client target reads its declared-array socket slot; neither reads the live interface count before receive. Receive first clears optional `received`, then rejects NULL socket. That ordering is preserved in the fresh helper contract and source body.

The initial scoped targets require a whole readable context object, only the selected handle initialized NULL, and client index 0..7. The context can be readonly and other fields/buffer can be uninitialized. There is no requirement that index be below the unused live count. Whole-object readability is a conservative extent domain; smaller/partially inaccessible objects are not covered. NonNULL sockets and every packet/format/send path remain outside this candidate and open in the original full diagnostic. Error-only scope is not a full API claim.

The NULL-socket helper permits NULL `received` or valid writable output, with no initialization requirement on that output and no requirements on unused address/port/data/size/flags. It does not impose blanket separation. Its guarantee does not apply to successful nonNULL paths, where the actual datagram/raw branch later writes `*received` unconditionally. No general optional-output API guarantee or defect is inferred here.

## Formal results

4 stable inner/SDK captures, each with 751 installed-share and 32,376 SDK files. Automatic15s baseline is diagnostic and has no SDK fingerprint. 15 completed nonempty WP exports/9 incomplete attempts; 14/14 Eva completions; 82 actual argv; 29 literal seven-column CSVs/61555 rows. Exact goals, per-function coverage, RTE, frames, termination, From and Dead/pruned contexts remain in the result and read-only validation.

| Schedule | Valid / exported |
|---|---|
| client-original | No completed nonempty export |
| reply-original | No completed nonempty export |
| client-scoped | 780/781 |
| reply-scoped | 377/378 |
| receive | No completed nonempty export |
| endian | 4/4 |
| locks | 8/10 |
| format-get | 53/74 |
| false-target | 1155/1159 |
| false-receive | No completed nonempty export |
| missing-target | 15/23 |
| missing-output | 3/5 |
| proofClient0-modular | 12/12 |
| proofClientLast-modular | 12/12 |
| proofReply-modular | 11/11 |
| proofReceiveAbsent-modular | 8/8 |
| proofReceiveOutput-modular | 9/9 |
| proofTaskClient-modular | 1/2 |
| proofTaskReply-modular | 1/2 |
| proofClient0-combined | No completed nonempty export |
| proofReply-combined | No completed nonempty export |
| proofReceiveOutput-combined | No completed nonempty export |
| proofTaskClient-combined | No completed nonempty export |
| proofTaskReply-combined | No completed nonempty export |

Schedules emitting explicit Hoare/Typed union-unsoundness warnings remain model diagnostics even if exported goals are Valid. Unsupported alignment/function-pointer checks and incomplete byte/copy models remain separate gaps; the validator marks these per schedule.

Current exported scoped-target residue: `{'client-scoped': ['typed_dhcpv6ForwardClientMessage_assert_rte_initialization_3'], 'reply-scoped': ['typed_dhcpv6ForwardRelayReplyMessage_assert_rte_initialization_3']}`. The initial caller `error_0` initialization checks are kept distinct from packet-buffer initialization and actual native returned values. No return-initialization bridge is introduced. Receive's independent infinite-range translation error leaves its proposed contract unproved.

Console automatic statuses are separate from exported goals: `{'endian': {'export': '4/4', 'console': [['8', '8']], 'automatic': {'Terminating': [2], 'Unreachable': [2]}}, 'locks': {'export': '8/10', 'console': [['12', '14']], 'automatic': {'Terminating': [2], 'Unreachable': [2]}}}`. Terminating/Unreachable categories do not create extra exported goal identities. Only the exact raw exports are counted.

Independent target/helper, modular caller and combined saved-context results remain distinct. The real Receive, endian and lock bodies are independently selected. Actual option add/get helper attempts are separate diagnostics; no earlier partial helper package becomes a successful provider. False-result and missing-requirement controls retain their exact named goals; missing/empty/error exports are nonpositive. Generated helper effects, Typed warnings and unsupported alignment/function-pointer guards are not repaired by successful native tests. Full multiline warnings are archived in `model-warning-blocks.json`.

## Native scope

Both original/scoped annotation builds use the actual source bodies. Each checks48 client and6 reply direct error returns:18 NULL-handle cases in scope and36 actual invalid-socket-type cases outside it. Readonly context variants and whole context/socket/network byte frames distinguish writes. Unused native fields use known patterns for frame comparisons; formal direct callers initialize only reached handle fields. Separate24 actual NULL Receive calls cover optional output, sizes0/1/1232/SIZE_MAX and flags0/PEEK/UINT_MAX, checking zero-output and unused-address/port/data frames.

Two real Task caller children per build reach a native-only observer at the third Poll entry, after two completed actual polls and two forwarding error returns each. The shared handshake/counts and resulting context bytes are required. These are finite Task prefixes, **not Task normal returns or termination proofs**. Forward observers count entries and return without replacing any value; the actual forwarding and Poll bodies follow. The fixed positive oracle is437 checks per build.

Five candidate-only memory controls retain actual first source/function/line for NULL client/reply context, declared index8, invalid socket handle and readonly Receive output. Two legitimate UDP paths outside the candidate reach named abort-only receive exclusions; they execute no successful UDP/backend/packet path and are not sanitizer safety witnesses. A separate valid-input deliberately false result assertion observes INVALID_PARAMETER and aborts. No external reachability or new confirmed production defect is claimed.

## Provenance and replay

Setup audits192 body comparisons across four views, nine exact new C/H/private/unit contract boundaries, all inherited boundaries/merged parsed clauses, and exact original SocketMsg/IPv6 constant definitions. Other helper clauses remain original source-bound assumptions where not independently closed. Native identity checks remove only the three declared observer lines, preserving raw and restored hashes separately. Strict native syntax, consumed SDK dependencies, profile, preprocessing tokens, symbol rows and libc linkage are recorded.

The first24 setup commands retain two caller parse failures: one ACSL comment held two assertions. A fresh copy splits only that comment and adds a caller-only four-command diagnostic phase. Production contracts/bodies/native fixture are unchanged. The earlier preparation-only manifest-enumeration and exact-wrapper-argv rejections occurred before generated output/analysis; retrospective notes do not fabricate contemporaneous captures.

Final validation-01 failed with unchanged inputs when a native-control literal list shadowed the ordered-command dictionary. Its original reader and failed output are preserved. Fresh validation-02 uses only a local variable rename; no proof/native/test repeat.

The first31 policy and15 feature tests pass after captures close. All22 prior packages remain byte-identical. The related sealed Stop running-flag repair remains pending serialized main integration; Stop is not selected/called here. Current ordinary Task caller scope is finite and explicit.

Portable driver `/home/moy/framac_parallel_repaired_20261228_082231/worker-dhcp/tmp/dhcpv6-relay-forward/primary-fixed/run_forward.py` accepts fresh `--run/--assets/--out/--phase`. Read-only validator `/home/moy/framac_parallel_repaired_20261228_082231/worker-dhcp/tmp/dhcpv6-relay-forward/final-tools-fixed/validate_replay.py` accepts explicit baseline/assets/phase/SDK/output paths, reconstructs exact ordered argv and allows genuine solver-result variance. Historical failed caller setup and fresh correction remain distinct. Fixed substantive limits:120s wall,1s prover,one analyzer/prover. Functional endian operations only; no primitive/cryptographic analysis.

Validation `/home/moy/framac_parallel_repaired_20261228_082231/worker-dhcp/tmp/dhcpv6-relay-forward/final-validation-02/summary.json`; source audit `/home/moy/framac_parallel_repaired_20261228_082231/worker-dhcp/tmp/dhcpv6-relay-forward/final-audit/source-audit.json`; result `/home/moy/framac_parallel_repaired_20261228_082231/worker-dhcp/tmp/dhcpv6-relay-forward/preview/result.json`. All open API, model, helper, caller and dependency obligations remain qualified.
