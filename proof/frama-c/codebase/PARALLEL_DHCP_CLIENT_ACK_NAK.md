# Parallel DHCP client ACK and NAK parsing

Both functions remain reviewed=false, accepted=false and certified=false. Primary contracts cover only early return behavior; their matched forward paths retain unresolved storage, initialization, callback, alias, frame and termination requirements. Readonly forward ACK context and readonly forward NAK interface are admitted unsafe candidate-domain holes demonstrated by native stores, not rejected-precondition successes. The sole bounded refinement adds ACK xid-mismatch-or-zero-address and NAK xid-mismatch requirements, excluding these holes and legitimate later no-write returns. Caller/native fixtures are unchanged. Fresh coordinator schedules follow below.

ACK calls logical and physical NIC helpers and reads index before checking xid. NAK calls logical NIC first, without reading index or yiaddr on mismatch. The minimal domain retains reached MAC/parent/driver traversal guards, bounded cycles, distinct interface.netContext and client.netContext pointers, and arbitrary early ACK indices and message lengths. The original physical NIC contract demands whole-interface/pool initialization and an interfaces pointer even at zero count; those stronger requirements remain open rather than being silently added to the target. Logical NIC's compared_zero assertion cut remains unproved. Full NIC contracts match C/private prototypes only; public declarations remain their historical differing forms.

Worker bounded NAK85/86 includes33/33 runtime goals, with logical NIC requires5 and a Typed union warning remaining. ACK468 goals times out at120seconds without JSON. Primary NAK86 also times out. Nine historical incomplete attempts include primary/bounded ACK false-post, parent caller and missing-requirement groups. Forty completed reports,151 argv vectors and18 Eva/From sets are distinct evidence categories, not an aggregate theorem; fresh completion or verdict differences are retained. Physical NIC47/47 has a union warning and stronger domain; ResetConfig77/77 has no union warning but does not establish callback preservation or arbitrary overlap. Logical34/44, State35/47, getter59/61, At25/39 and caller gaps remain.

Partial ACK Eva contexts fail the physical helper's whole-initialization boundary, reported both at function and call site. The ACK parent fixture instead retains the logical nicLogicalZero assertion as invalid-or-unreachable. These are formal helper/precision boundaries, not claims that the actual zero-count C path reads all fields. Dead successors provide no coverage. ResetManual's nine Valid From rows and StateHelper's five are finite results. Every raw seven-column CSV is preserved; legacy selected JSON omits multiline NIC quantifier continuation text. The coordinator reconstructs and compares complete raw properties separately from that lossy projection.

ACK caches interface, logical/physical pointers, index and server-ID/lease option pointers before the parse callback. Later reads use cached option payloads and physical driver, reread options, yiaddr, state and manualDnsConfig, and write the cached interface/index. NAK's later ResetConfig rereads interface/index/manualDnsConfig and can modify a different interface. StateChange writes first, unlocks, invokes the callback and relocks using reread client netContext, preserving callback mutations. Arbitrary lifetimes, reentrancy, callbacks and other feature profiles remain unproved. Actual volatile clock samples are separate; no entry/exit or inter-sample equality is assumed.

The actual default T2 expression multiplies uint32_t leaseTime by7 before division by8. For4294967294, native ACK produces T2=536870910 and clamps T1 to that value; wider integer arithmetic gives3758096382. This is defined unsigned wrap, not an undefined-overflow finding or network-reachability claim. Exact scalar extraction2/2 and false wider-expression0/1 remain separate from the entire ACK branch. LOAD32BE13/14 includes12/12 RTE but retains its numerical postcondition; it is not an accepted provider. Source/macro hashes and the actual native witness remain recorded.

Each original/candidate primary/bounded native build passes20507 checks,3521 direct ACKs,958 direct NAKs,672 receives,576 parse callbacks,288 state callbacks,2 actual UDP registry deliveries and1752 wrap observations. Seven input states cover acceptance branches and representative rejections; INIT_REBOOT, PROBING and ANNOUNCING are not individually exercised. Cases cover option lengths, finite/infinite/wrapped leases, manual DNS, rapid commit, parent cycles, callback success/error and post-write mutation. Whole initialized frames and partial known fields are checked separately. No-RTOS and disabled MDNS define this profile. Actual libc, NIC, network registry and state bodies are used; a static input driver supplies MTU without invoking a successful fake callback.

Fourteen candidate-only sanitizer controls fail before trailing assertions; one application callback aborts explicitly. Required-storage violations remain distinct from broad forward-domain holes. Both positive builds, actual memcpy/memcmp symbols, original/candidate raw preprocessing bytes and all31 C/H token streams match. Prior11759-file and539-file primary guards, setup-only queue-key failure and validator development history are preserved. All751 installed share files, generated configuration, declared inputs and resolved tools are captured, without a whole-host claim. No source body or installed model change is made. Integration requires31policy+15feature tests. See [handoff](parallel-dhcp-client-ack-nak/WORKER_HANDOFF.md), [coordinator audit](parallel-dhcp-client-ack-nak/coordinator-review.json) and [machine record](parallel-dhcp-client-ack-nak-results.json).

Fresh coordinator replay matches all40 completed schedules,9 incomplete attempts, goal verdicts, stage statuses and warning counts. There is no fresh solver-status variance in this batch. The full58 raw CSV comparisons retain696 generated builtin-directory pairs and exactly repeated historical declaration differences: two coordinator fallback versus ten worker candidate rows for uncalled dhcpv6GetOption, all Considered valid. Its body is absent from the actual frontend and parsed program; executable tokens match and the distinct captured header annotation hashes are retained. The18 selected JSON comparisons match. No raw fields or multiplicities are dropped; the supplemental CSV qualification script is bundled.

| Schedule | Coordinator result | Runtime checks Valid/total |
|---|---:|---:|
| primary/false-separation | 0/1 | 0/0 |
| primary/missing | No JSON; announced 87 | Unavailable |
| primary/t2-arithmetic | 2/2 | 0/0 |
| primary/reset-helper | 77/77 | 29/29 |
| primary/length-helper | 24/24 | 9/9 |
| primary/proofNakParent | 37/45 | 6/7 |
| primary/independent-dhcpClientParseNak | No JSON; announced 86 | Unavailable |
| primary/dhcpClientParseNak-false-post | 0/1 | 0/0 |
| primary/at-helper | 25/39 | 13/19 |
| primary/physical-helper | 47/47 | 17/17 |
| primary/load32-arithmetic | 13/14 | 12/12 |
| primary/proofNakDispatch | 26/54 | 8/16 |
| primary/clock-helper | 2/2 | 1/1 |
| primary/state-helper | 35/47 | 10/20 |
| primary/proofResetManual | 17/17 | 0/0 |
| primary/proofAckZero | 32/39 | 3/5 |
| primary/proofStateHelper | 9/10 | 0/0 |
| primary/proofAckMismatch | 27/35 | 2/3 |
| primary/dhcpClientParseAck-false-post | No JSON; announced 1 | Unavailable |
| primary/option-helper | 59/61 | 23/24 |
| primary/independent-dhcpClientParseAck | No JSON; announced 468 | Unavailable |
| primary/no-rtos-helpers | 12/12 | 2/2 |
| primary/false-wide-t2 | 0/1 | 0/0 |
| primary/endian-helpers | 4/4 | 0/0 |
| primary/proofAckDispatch | 28/56 | 8/16 |
| primary/proofAckParent | No JSON; announced 40 | Unavailable |
| primary/logical-helper | 34/44 | 10/15 |
| primary/proofNakMismatch | 20/27 | 2/3 |
| bounded/false-separation | 0/1 | 0/0 |
| bounded/missing | No JSON; announced 91 | Unavailable |
| bounded/t2-arithmetic | 2/2 | 0/0 |
| bounded/proofNakParent | 39/46 | 6/7 |
| bounded/independent-dhcpClientParseNak | 85/86 | 33/33 |
| bounded/dhcpClientParseNak-false-post | 0/1 | 0/0 |
| bounded/physical-helper | 47/47 | 17/17 |
| bounded/load32-arithmetic | 13/14 | 12/12 |
| bounded/proofNakDispatch | 26/54 | 8/16 |
| bounded/proofResetManual | 17/17 | 0/0 |
| bounded/proofAckZero | 33/40 | 3/5 |
| bounded/proofStateHelper | 9/10 | 0/0 |
| bounded/proofAckMismatch | 29/36 | 2/3 |
| bounded/dhcpClientParseAck-false-post | No JSON; announced 1 | Unavailable |
| bounded/independent-dhcpClientParseAck | No JSON; announced 468 | Unavailable |
| bounded/false-wide-t2 | 0/1 | 0/0 |
| bounded/endian-helpers | 4/4 | 0/0 |
| bounded/proofAckDispatch | 28/56 | 8/16 |
| bounded/proofAckParent | No JSON; announced 41 | Unavailable |
| bounded/logical-helper | 34/44 | 10/15 |
| bounded/proofNakMismatch | 22/28 | 2/3 |

Only exported JSON schedules count as proof evidence; Primary and bounded scopes have explicit independent phase lineage; no missing report is counted.

Goal outcome differences: {}

Stage status differences: {}

Warning differences: {}
