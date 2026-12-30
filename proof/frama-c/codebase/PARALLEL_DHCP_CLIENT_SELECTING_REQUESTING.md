# DHCP client Selecting and Requesting investigation

Reviewed, accepted and certified remain false. Broad prefix diagnostics and the distinct exhausted, callback-free Requesting candidate leave general API, helper, dispatcher and dependency obligations unresolved. Production executable tokens are unchanged.

Both handlers sample the actual volatile clock before timestamp/timeout reads. Selecting sends Discover before rereading and updating retransmitTimeout; multiplication wraps before the actual16000 clamp. Requesting sends through retries0..3, but exhausted retries call ChangeState(INIT) and then always CheckTimeout with a later clock sample. Callbacks can mutate fields subsequently reread, including interface, netContext, state and timers. Functional RNG/library contracts are dependencies, without primitive or randomness-quality claims.

Worker broad schedules yielded Selecting20/39 (RTE18/31) and Requesting30/50 (RTE28/42). The single Requesting refinement requires initialized count>=4, readable initialized NULL state/timeout callbacks, and writable potentially changed state/timestamp/timeout/count. It does not initialize state or require interface/netContext/config/running/retransmitTimeout/whole-object initialization/separation. Legitimate future calls with unread arbitrary callbacks, other counts or readonly storage are excluded. The bounded schedule80/91 (RTE41/42) still has11 open obligations, including the callback-preservation cut, posts, clock initialization, termination/exits and frame parts. Two inserted ChangeState assertions are individually Qed-valid; they do not prove the unchanged weak helper contract or its19 original gaps.

The first bounded source grouped two assertions in one comment and was rejected before WP/Eva. A syntax-only correction separates the comments without changing formulas, contracts, fixtures or drivers. A passing earlier native run and rejected proof run remain historical. Final proof/native views match all35 C/H files exactly. Selecting has no new proof refinement.

Future/exhausted sparse callers25/25 remain conditional on the target contract. Tick14/18 and actual helper/caller gaps remain. The const-local readonly-exclusion control is ineffective:10/10 Valid with zero RTE, including the potential-writes requirement. It does not validate writable storage. Native readonly-future observations also lie outside this formal domain and do not repair that control. Four finite target From obligations remain Unknown; valid assigns rows do not establish indirect dependency guarantees.

Corrected native original/candidate matrices each perform4182 checks with123 calls per handler,734 clock entries,192 option callbacks,48 state callbacks,96 timeout callbacks,144 lock/unlock pairs and193 sends. The extended matrix performs4424 checks,184 Requesting calls,886 clock entries,35 quiet and272 active cases, including60 sparse exhausted cases and one readonly future case. Native fixtures initialize state for byte comparisons although the formal domain permits it unread/uninitialized. Actual clock-entry instrumentation writes the actual volatile clock before its unchanged body and is outside production frame claims. Replacement netContext fields used by the fixture are valid but that whole replacement object is not byte-compared.

Seven sanitizer and five abort controls are candidate-only. Separate16MiB real allocation exhaustion checks actual Discover/Request and both handlers, preserving recorded prefix/retry updates and freeing held allocations. The first native positive fixture incorrectly expected unchanged interface state and had MTU0; the corrected fixture sets MTU1500 and accounts for actual IPv4 identifier/statistics writes. Its failed positives and independently completed controls/OOM cases remain preserved.

Historical194 argv include rejected native and bounded syntax attempts plus an earlier passing bounded-native phase. Fresh replay executes130 argv in five retained phases. Worker evidence has32 nonempty WP schedules, one Request helper143-goal announcement without JSON after the120-second/model failure, nine finite Eva sets, and41 complete CSVs. Missing JSON, unsupported unsized arrays/Typed unions, pruned/Dead rows and ineffective controls remain nonpositive. No schedule numerators are combined.

The1968-file seal,966 initial closed files and18227 prior files are retained. All751 installed share files and32376 SDK files were captured from the start of each archived/fresh separate phase; the diagnostic baseline SDK gap remains explicit. Seven source views,2282 production C/H comparisons, exact C/H/private target contracts, parsed declaration/definition semantics, statement assertion differences, full property rows and source ordering are independently checked. Existing thin NIC/RNG and SetLength/Free/memPool C/H discrepancies remain qualified. No executable/model/provider change, initialized-return bridge, raised limit or general certificate is introduced.

| Schedule | Coordinator result | Runtime checks Valid/total |
|---|---:|---:|
| primary/false-separation | 0/1 | 0/0 |
| primary/dhcpClientStateSelecting-false-post | 0/1 | 0/0 |
| primary/missing | 8/20 | 0/0 |
| primary/range-wrapper | 20/21 | 1/2 |
| primary/dhcpClientStateRequesting-false-post | 0/1 | 0/0 |
| primary/ordinary-dispatcher | 2/11 | 0/3 |
| primary/request-helper | No JSON; announced 143 | Unavailable |
| primary/locks | 12/12 | 2/2 |
| primary/proofRequestingFuture | 11/15 | 0/0 |
| primary/proofTickRequesting | 6/10 | 0/0 |
| primary/independent-dhcpClientStateSelecting | 20/39 | 18/31 |
| primary/proofTickSelecting | 14/18 | 0/0 |
| primary/proofRequestingExhausted | 7/11 | 0/0 |
| primary/proofSelectingFuture | 11/15 | 0/0 |
| primary/proofSelectingRetry | 15/19 | 0/0 |
| primary/clock-helper | 2/2 | 1/1 |
| primary/discover-helper | 31/94 | 22/56 |
| primary/state-helper | 5/24 | 3/20 |
| primary/timeout-helper | 6/27 | 4/23 |
| primary/false-clamp | 0/1 | 0/0 |
| primary/independent-dhcpClientStateRequesting | 30/50 | 28/42 |
| primary/arithmetic | 10/10 | 0/0 |
| primary/admitted-forward | 6/11 | 0/1 |
| bounded/missing | 39/51 | 0/1 |
| bounded/dhcpClientStateRequesting-false-post | 0/1 | 0/0 |
| bounded/ordinary-dispatcher | 2/16 | 0/3 |
| bounded/proofRequestingFuture | 25/25 | 0/0 |
| bounded/proofTickRequesting | 14/18 | 0/0 |
| bounded/clock-helper | 2/2 | 1/1 |
| bounded/proofRequestingExhaustedSparse | 25/25 | 0/0 |
| bounded/state-helper | 7/26 | 3/20 |
| bounded/timeout-helper | 6/27 | 4/23 |
| bounded/independent-dhcpClientStateRequesting | 80/91 | 41/42 |

Only nonempty exported JSON schedules count as proof evidence. Broad and exhausted callback-free domains remain separate; target, ordinary caller, active-path and helper obligations remain open. The readonly-exclusion control is ineffective. Actual volatile samples and callback rereads remain explicit, with no clock equality or initialized-value bridge.

Goal outcome differences: {}

Stage status differences: {}

Warning differences: {"primary/request-helper": {"coordinator": {"Cast with incompatible pointers types": 21, "Degenerated": 2, "Neither code nor explicit exits and terminates for function memcmp": 0, "\\aligned not supported": 1, "\\valid_function not supported": 1, "\\valid_function not yet implemented": 2, "might be unsound": 6, "unbound variable in of_term": 149}, "worker": {"Cast with incompatible pointers types": 21, "Degenerated": 2, "Neither code nor explicit exits and terminates for function memcmp": 0, "\\aligned not supported": 1, "\\valid_function not supported": 1, "\\valid_function not yet implemented": 2, "might be unsound": 6, "unbound variable in of_term": 138}}}
