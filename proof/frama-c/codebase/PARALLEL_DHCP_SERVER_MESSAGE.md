# Parallel DHCP server receive and reply

Both targets remain reviewed=false, accepted=false and certified=false. `dhcpServerProcessMessage` has a partial rejected-length behavior and an explicitly restricted refinement; `dhcpServerSendReply` specifies only its unconditional context/interface/index entry reads. No general receive/send, allocation-success, callback or backend theorem is established. Exact fresh schedules follow below.

Receive subtracts offset from the real unsigned buffer length. Only lengths below240 or above548 receive termination/no-write guarantees; no offset<=total assumption removes wrap cases. The bounded refinement adds exactly that rejected-input requirement. Worker primary76/126 and bounded125/126 use the same126 goal/behavior keys; the bounded sole gap is GetLength initialization-call translation, despite58/58 runtime goals. Two Typed union warnings remain. Reply announced200 goals and timed out at120s with no JSON; seven union warnings remain. Actual GetLength24/24, At25/39, getter59/61, endian4/4 and allocation diagnostic4/7 are distinct helper results, not full API closure. Console termination/unreachable extras are not exported proof goals.

Direct zero-chunk bounded callers fail on Typed unsized-array modeling and have no report; original NetBuffer1/layout-cast callers retain gaps. Primary false receive0/7 and reply0/1 are weak translation-limited controls. Bounded false receive6/7 has six pruned-path goals Valid and one reachable translation failure, not a complete false theorem. Same-field separation fails without those warnings. Actual-body Eva preserves eleven contexts, recursive-sum Unknown and Dead rows; no target From clause or general Reply context is claimed. Helper From evidence is conditional on reached contexts.

Receive caches type before the parse callback; successful callback mutation is observed by selected parsers. Unknown types still reach the callback. Reply caches interface/index before allocation, then rereads request routing, cached interface address and context.netContext after its distinct formatting callback. Arbitrary lifetime destruction, concurrent changes and callback capacity effects remain unvalidated. Discover/Request/Inform and real UDP registration/dispatch are inspected without treating their contracts as proved providers.

Final native runs execute actual allocation/libc/endian/format/UDP/IPv4 bodies. Each original/candidate build records36967 assertions,1231 receive calls,1473 replies,193 Inform calls,448 parse callbacks,256 ACK callbacks,1024 format callbacks and256 maximum-option callbacks. All256 type bytes and Client Identifier lengths0..255 are covered; the maximum finite reply is537bytes. The earlier primary matrix33883assertions/1228receive/1217reply is retained separately. Real netBuffer allocation and UDP register/invoke/unregister/free exercise a public caller. Results are finite and mostly outside the bounded annotation domain; no transmission-success, allocation-failure or general-alias theorem is inferred.

Seven actual sanitizer failures and two explicit IPv6 boundary aborts are preserved. No trailing assertion is counted as a sanitizer witness. External memcmp/memcpy symbols, nm/ldd/libc hashes, original/candidate preprocessing identity and28C/H source views are checked. Historical common formatter annotations differ from main in bytes, while executable tokens and selected getter contracts match; matching private versions are replayed. Installed libc/model/Typed limitations remain explicit. All751share files, source/config/scripts/tools are captured; this is not a hermetic host image.

Earlier audit matcher/reporting failures remain historical; proof inputs were unchanged by those reporting fixes. No production code is changed, and31policy+15feature tests are required before final recording. See [worker handoff](parallel-dhcp-server-message/WORKER_HANDOFF.md), [coordinator audit](parallel-dhcp-server-message/coordinator-review.json) and [machine record](parallel-dhcp-server-message-results.json). Replay both formal and native variants in fresh outputs using the shared E baseline and supplied wrapper/reviewer; worker history-dependent audit/finalization scripts are not portable coordinator recorders.

Coordinator audit correction: the initial read-only review stopped because a whole-row substring check rejected `dhcpServerSendReply` caller preconditions naming `dhcpAddOption`. All 48 such rows per selected context were Dead and remain fully preserved and compared. The check now tests the function column to exclude unrelated helper rows. No proof input or analysis was rerun; the completed fresh review has no goal, stage, warning, or seven-column property differences. The failed reviewer is retained at `/tmp/review_dhcp_server_message_coordinator_before_caller_property_fix.py`.

| Schedule | Coordinator result | Runtime checks Valid/total |
|---|---:|---:|
| complete/false-separation | 0/1 | 0/0 |
| complete/missing | 6/14 | 0/0 |
| complete/allocation-diagnostic | 4/7 | 2/5 |
| complete/proofUnknownType | 17/51 | 9/18 |
| complete/length-helper | 24/24 | 9/9 |
| complete/at-helper | 25/39 | 13/19 |
| complete/proofBadOpcode | 6/13 | 0/0 |
| complete/proofShort | 4/11 | 0/0 |
| complete/independent-dhcpServerProcessMessage | 76/126 | 20/58 |
| complete/unsigned-length | 2/2 | 0/0 |
| complete/proofLong | 4/11 | 0/0 |
| complete/proofUnderflow | 2/9 | 0/0 |
| complete/dhcpServerSendReply-false-post | 0/1 | 0/0 |
| complete/independent-dhcpServerSendReply | No JSON; announced 200 | Unavailable |
| complete/option-helper | 59/61 | 23/24 |
| complete/endian-helpers | 4/4 | 0/0 |
| complete/proofNoFit | 9/16 | 1/1 |
| complete/proofEmpty | 2/9 | 0/0 |
| complete/dhcpServerProcessMessage-false-post | 0/7 | 0/0 |
| refined/false-separation | 0/1 | 0/0 |
| refined/missing | 3/8 | 0/0 |
| refined/length-helper | 24/24 | 9/9 |
| refined/proofShort | 6/12 | 0/0 |
| refined/independent-dhcpServerProcessMessage | 125/126 | 58/58 |
| refined/unsigned-length | 2/2 | 0/0 |
| refined/proofLong | 6/12 | 0/0 |
| refined/dhcpServerProcessMessage-false-post | 6/7 | 0/0 |
| refined/proofEmpty | No JSON; announced  | Unavailable |
| refined/proofUnderflow | No JSON; announced  | Unavailable |

Only exported JSON schedules count as proof evidence; Historical independent and corrected-caller phase lineage is explicit; no missing report is counted.

Goal outcome differences: {}

Stage status differences: {}

Warning differences: {}
