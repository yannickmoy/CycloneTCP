# Parallel DHCP client Discover and Request senders

Both senders remain unresolved. The worker Discover schedule exports 38/94 Valid obligations (25/56 runtime checks); Request announces 143 goals and reaches the unchanged 120-second limit without JSON. The unchanged candidate covers the unconditional NIC/interface prefix and Request's cached address index, leaving successful allocation, index, callback and lifetime requirements open. This investigation remains reviewed=false, accepted=false and certified=false. No production executable change, installed-model change or contract-domain refinement was made.

Both targets select the logical interface before allocating. Request caches an index before allocation and uses it afterward. The options callback can change fields that the sender rereads, including state, server address, lengths and netContext; it does not unlock/relock. Actual allocation failure returns before many otherwise unused inputs. Native tests preserve these null, sparse, poisoned-unused and read-only cases separately from violations of the unconditional entry prefix. A direct sender's unused netContext does not establish preservation for ordinary FSM callers.

Fresh worker helper reports include logical NIC 34/44 (10/15 runtime checks), UDP allocation chain 40/61 (29/45), heap allocation chain 130/154 (63/76), buffer lookup 25/39, AddOption 66/77, GetOption 59/61, elapsed time 18/18 (5 runtime checks), clock 2/2 and UDP sending 39/113 (29/64). Allocation, returned-pointer initialization, frame/dependency, Typed union and callback gaps remain. Existing SetLength, Free and memPoolAlloc C/H mismatches are retained; osAllocMem/osFreeMem have no adjacent explicit contract. The NIC definition matches the private prototype but not the thin public declaration. Target contracts and the actual clock's declaration/definition match; no clock statement bridge is inserted.

Length-addition and callback fixtures export 2/2 and 11/11. Selecting and Requesting caller fixtures export 20/25 and 18/23 without runtime goals; the grouped ten-state FSM diagnostic announces 300 and times out. Four direct caller attempts time out at 32, 33, 35 and 34 goals. Their unconditional expected normal-resource error/mutation assertions omit legitimate OOM; they are false or unjustified general conjectures, not merely solver/model incompleteness. The missing-requirement diagnostic exports 19/42, false separation and false wide addition remain 0/1 each. Six actual-body Eva/From contexts retain the reported Unknown, Invalid/unreachable and Dead properties without converting them into caller closure.

Two original false-post generators put ensures before terminates/exits and were rejected before WP. Their sources and errors remain archived. The fresh endian/control phase makes exactly two changes: inserts ensures at the end of the contract, then runs the two selected false obligations. Each exports 0/1; endian helpers export 4/4. The earlier parse fixture also needed its two assertions split into separate ACSL comments, without executable-token changes. These are tooling corrections, not positive proofs of the failed attempts.

Each original/candidate native build performs 156,823 checks, 8,713 direct calls, 8,712 callbacks, 6,776 packet observations, 8,715 UDP entries, 6,779 IPv4 entries, 8,719 clock entries and 8,716 frees, with zero lock entries and two actual FSM callers. Payload offset is measured as 82. Native-only entry instrumentation observes actual bodies; libc allocation/copy routines remain linked. Ten named client states plus an invalid state, option-order/callback mutations and actual downstream error returns are finite observations. A separate unsanitized 16-MiB RLIMIT_DATA process makes four actual allocation-failure calls per build, checks three unchanged frames and releases its held allocations after restoring the limit.

Eight native controls receive actual sanitizer diagnostics; one callback and four excluded IPv6 backends abort explicitly. The length-wrap-without-PRL control instead reaches its trailing assertion and fails as a sanitizer rejection. That failure is preserved. A separate native-only observation records actual ERROR_INVALID_INTERFACE, initialized first BOOTP bytes 01 03 06 1a 33 3a 3b ff at real free entry, UDP length 308, IP length 328 and context xid 1 in both builds. Existing helper preconditions are violated in this constructed case: it is neither an ordinary network-reachability claim nor a universal defined-behavior or safety result. The first native link failure from an unlinked IPv6 constant remains archived; corrected excluded-backend controls use a local zero value only.

The coordinator replays five final phases: parse, primary proof, linked native checks, separate observation and corrected endian controls. Each has an outer capture of 32,376 native SDK/toolchain files and all 751 installed share files from its start; the initial diagnostic baseline has no SDK capture. The inherited no_retroactive_primary_or_parse_capture flag is preserved literally and does not erase the actual per-phase captures. Neither this capture nor finite native checks constitute a complete OS/runtime or proof certificate.

Historical evidence contains seven inner/SDK captures, 134 commands, 20 nonempty proof reports and eight incomplete attempts, including the two rejected primary false-post translations. The five fresh phases contain 98 command vectors and independently preserve exact goal/function/property/behavior identities, all seven raw CSV fields, actual arguments, statuses, warnings, complete C/H source comparison and original/view token identity. Solver variance is recorded rather than forced to historical success counts. Thirty-five captured C/H files per view and the prior 14,004-file guard remain bound to their hashes; historical DHCP/DHCPv6 annotation differences and unchanged selected getter contracts remain explicit.


Coordinator raw CSV qualification (fresh replay):26 raw reports and6 selected-property reports were compared with all seven fields and duplicate multiplicity preserved. Exactly312 autoIpChangeState generated builtin-directory pairs differ only in their directory. A separate genuine historical dhcpv6GetOption header-contract difference contributes52 coordinator declaration rows versus260 worker declaration rows; these Considered valid rows are retained as different, not normalized or credited as proof. The actual scheduled Frama-C input source units contain no direct reference to that function. All other fields, rows, target/helper goal outcomes and stage statuses agree. Captured C/H differences remain explicit, with unchanged executable tokens.

The Request invocation still times out at120 seconds after143 announced goals without JSON. Its partial log emits147 unbound-variable-in-of_term occurrences versus135 in the worker run. Both raw logs and this warning difference are retained; neither count supplies an exported goal subset or proof evidence. The qualifier and full literal row pairs are bundled with the audit.

| Schedule | Coordinator result | Runtime checks Valid/total |
|---|---:|---:|
| primary/false-separation | 0/1 | 0/0 |
| primary/missing | 19/42 | 0/0 |
| primary/allocation-chain | 40/61 | 29/45 |
| primary/udp-send | 39/113 | 29/64 |
| primary/add-option | 66/77 | 20/23 |
| primary/fixture-callback | 11/11 | 5/5 |
| primary/heap-length-cleanup | 130/154 | 63/76 |
| primary/proofRequestRenew | No JSON; announced 34 | Unavailable |
| primary/logical-nic | 34/44 | 10/15 |
| primary/proofRequestBroadcast | No JSON; announced 33 | Unavailable |
| primary/elapsed-time | 18/18 | 5/5 |
| primary/proofSelectingSend | 20/25 | 0/0 |
| primary/ordinary-callers | No JSON; announced 300 | Unavailable |
| primary/clock-helper | 2/2 | 1/1 |
| primary/dhcpClientSendDiscover-false-post | No JSON; announced  | Unavailable |
| primary/false-length-addition | 0/1 | 0/0 |
| primary/independent-dhcpClientSendRequest | No JSON; announced 143 | Unavailable |
| primary/proofRequestingSend | 18/23 | 0/0 |
| primary/proofRequestMutation | No JSON; announced 35 | Unavailable |
| primary/buffer-at | 25/39 | 13/19 |
| primary/independent-dhcpClientSendDiscover | 38/94 | 25/56 |
| primary/dhcpClientSendRequest-false-post | No JSON; announced  | Unavailable |
| primary/get-option | 59/61 | 23/24 |
| primary/length-addition | 2/2 | 0/0 |
| primary/proofDiscover | No JSON; announced 32 | Unavailable |
| endian/dhcpClientSendDiscover-false-post | 0/1 | 0/0 |
| endian/dhcpClientSendRequest-false-post | 0/1 | 0/0 |
| endian/endian-helpers | 4/4 | 0/0 |

Only nonempty exported JSON schedules count as proof evidence. Prefix-only target contracts still admit unsafe success paths. Rejected primary false-post generators and corrected endian controls have separate lineage; failed length-wrap sanitizer control is preserved, not reclassified.

Goal outcome differences: {}

Stage status differences: {}

Warning differences: {"primary/independent-dhcpClientSendRequest": {"coordinator": {"Cast with incompatible pointers types": 23, "Degenerated": 2, "Neither code nor explicit exits and terminates for function memcmp": 0, "\\aligned not supported": 1, "\\valid_function not supported": 1, "\\valid_function not yet implemented": 2, "might be unsound": 6, "unbound variable in of_term": 147}, "worker": {"Cast with incompatible pointers types": 23, "Degenerated": 2, "Neither code nor explicit exits and terminates for function memcmp": 0, "\\aligned not supported": 1, "\\valid_function not supported": 1, "\\valid_function not yet implemented": 2, "might be unsound": 6, "unbound variable in of_term": 135}}}
