# Parallel DHCP server Decline / Inform investigation

Both functions remain **unaccepted, unreviewed and uncertified**. This records fresh coordinator evidence for private annotation candidates; production executable code and main contracts are unchanged. The full [worker handoff](parallel-dhcp-server-decline/WORKER_HANDOFF.md), exact contracts, historical diagnostics, captures and coordinator audit remain attached.

Decline is unproved. It always reads context interface/index fields, but requires pointed address and lookup/binding fields only when guarded server-id/requested-IP patterns can reach them. On the first matching RESERVED/COMMITTED MAC and IP it writes DECLINED, then reads the actual volatile clock and writes timestamp through the cached binding. It does not equate timestamp with entry/exit systemTicks. Unused pointers, index, bindings and old timestamp remain unrestricted where the candidate allows them. Pattern predicates deliberately overapproximate actual option walking, including bytes after END or inside payloads; consequently not all valid early-error inputs are retained. The existing getter requires initialized options and its SIZE_MAX arithmetic bound.

Inform's 9-goal result is a **partial zero-ciaddr specification**, not full API closure. It requires the actually read ciaddr regardless of length. On zero ciaddr, NULL context and arbitrary length are allowed and the function returns without writes. The single refinement restricts abnormal exits on this path and closes its ordinary caller; nonzero-ciaddr forwarding has no validated domain, frame, dependency or termination guarantee. Both alias WP attempts fail on the Typed flexible-array model without JSON. The refined alias fixture is explicitly aligned; bounded Eva/native execution cannot replace missing WP evidence. Variant goal IDs match but formulas differ, so results are kept separate.

Decline/getter/lookup/copy obligations retain incompatible casts, Why3 translation failures and initialization gaps. The two matching/wrong-IP modular callers retain Typed union-unsoundness warnings. The actual SendReply diagnostic schedules 200 goals then reaches its existing 120-second limit with no JSON; partial console successes are not a certificate. No fabricated allocator, callback or successful network provider was added. Actual bytewise memcmp/memcpy declarations and axioms are captured; memcpy lacks an explicit destination-initialization post, while alignment/function-pointer checks and byte/word modeling remain limitations.

All eleven finite Eva selections retain exact properties and contextual From status. The wrong-server-id fixture enters an infeasible lookup path through the memcmp model and is pruned on an Invalid-or-unreachable requirement: neither that row nor Dead successors count as coverage or a native defect. Getter From is contextual, lookup From remains Unknown where reached, clock From is contextual in the matching case, and Decline has no explicit From guarantee. Inform no-client-IP assigns does not validate forwarding dependencies. Decline's false-post control is translation-limited and weak; Inform false posts and false separation remain separate effective controls.

For each original/candidate build in both annotation profiles, final native checks cover 214,736 assertions, 52,231 Declines, 196 Informs, 193 direct replies, 256 actual application callbacks and 1,024 explicit copies. Real allocation/buffer/formatter/UDP/IPv4/clock/endian bodies and external libc comparisons/copies are linked. The finite callback fixtures intentionally mutate context, request and cached interface fields; their expected frames include those effects. They observe actual NO_ROUTE, INVALID_ADDRESS and INVALID_INTERFACE returns, not successful delivery. Six actual sanitizer failures and two explicitly excluded IPv6 abort controls remain separate.

The earlier NULL-NIC "negative" aborted only at the harness's trailing assertion after Inform returned normally. It is rejected evidence and preserved; the final positive fixture instead checks the actual INVALID_INTERFACE result and frames. Allocation failure, successful delivery, arbitrary callbacks, concurrency, general aliases and backend effects remain unproved. Native flexible-array embedding is a measured GCC extension, and sanitizer success is not a general initialization proof. Public ProcessMessage dispatch and its separate parseOptionsCallback are not proved here.

Both variants retain identical production executable tokens and byte-identical target native preprocessing. The exact no-RTOS clock has no residual statement contract. Consumed common C/H files retain historical formatter annotations that differ from main; executable tokens and selected getter C/H contracts match main. No old formatter contract is treated as accepted proof. Captured transitive C/H, baseline profiles, selected tools, full 751-file installed Frama-C/Why3 shares, actual argv and source versions are checked; this is not complete operating-system/environment provenance. Prior bundles, the rejected control and early preparation failures remain intact. Historical worker tests are distinct from the fresh main 31 policy and 15 feature checks required before this record is finalized.

| Schedule | Coordinator result | Runtime checks Valid/total |
|---|---:|---:|
| complete/false-separation | 0/1 | 0/0 |
| complete/missing | 12/32 | 0/0 |
| complete/copy-macro | 3/9 | 0/0 |
| complete/lookup-helper | 29/44 | 9/13 |
| complete/proofDeclineWrongId | 21/39 | 13/25 |
| complete/proofDeclineMatch | 22/43 | 16/29 |
| complete/dhcpServerParseDecline-false-post | 0/1 | 0/0 |
| complete/proofDeclineNoRequest | 21/39 | 13/25 |
| complete/send-helper-diagnostic | No JSON; announced 200 | Unavailable |
| complete/proofInformZero | 3/4 | 0/0 |
| complete/clock-helper | 2/2 | 1/1 |
| complete/proofDeclineWrongIp | 22/43 | 16/29 |
| complete/proofDeclineIdle | 20/39 | 13/25 |
| complete/independent-dhcpServerParseDecline | 31/70 | 12/30 |
| complete/option-helper | 59/61 | 23/24 |
| complete/endian-helpers | 4/4 | 0/0 |
| complete/proofDeclineShort | 8/14 | 0/0 |
| complete/independent-dhcpServerParseInform | 9/9 | 2/2 |
| complete/proofDeclineEmpty | 8/14 | 0/0 |
| complete/dhcpServerParseInform-false-post | 0/1 | 0/0 |
| refined/false-separation | 0/1 | 0/0 |
| refined/missing | 2/6 | 0/0 |
| refined/proofInformZero | 4/4 | 0/0 |
| refined/independent-dhcpServerParseInform | 9/9 | 2/2 |
| refined/dhcpServerParseInform-false-post | 0/1 | 0/0 |

Only exported JSON schedules count as proof evidence; Historical independent and corrected-caller phase lineage is explicit; no missing report is counted.

Goal outcome differences: {}

Stage status differences: {}

Warning differences: {}
