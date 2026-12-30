# Parallel mDNS initialization and sending

Both functions remain reviewed=false, accepted=false and certified=false. Init has a return-only candidate, with no storage, frame or termination guarantee. Send has a separate zero-capacity resize-failure candidate; ordinary allocated sends and their callers remain outside that domain. No general network, callback, resource or ownership theorem is established. Fresh coordinator schedules appear below.

Fresh coordinator replay preserves every comparable exported goal outcome. The actual netBufferSetLength helper now reaches the90-second wall limit without JSON or CSV, so the worker's110/127 and62/73 runtime checks are historical observations only. Forty available CSV comparisons differ solely in560 temporary-directory fields. Both UDP helper attempts time out without JSON; their truncated Why3 `of_term` error counts differ171 versus182. Four worker-only occurrences of “incomplete” name an existing PPP behavior in its completed property report; they are not four additional warnings. The [difference audit](parallel-mdns-init-send/coordinator-differences.json) retains these distinctions and the raw evidence.

Init joins IPv4, then IPv6, then registers UDP. Later failures preserve earlier membership changes; repeated registrations append until full. The first full nonmatching IPv4 table can return using only address fields, but the existing join helper requires unused reference-count initialization and prunes that sparse formal context. Actual native existing-member paths use configured filters and nonmatching IGMP entries; they do not prove arbitrary MAC/IGMP callbacks. MLD_NODE_SUPPORT is disabled in this measured profile.

Send writes four DNS counts, rereading dnsHeader at each store, then reads buffer, offset and length. The candidate requires initialized writable counts separated from the six reread control locations, and read-only zero chunkCount/maxChunkCount with a positive unsigned offset+length sum, including wrap. Header-in-payload layouts remain allowed. Generic resize requires stronger writable-buffer storage, and its return/frame/termination closure remains open. On resize success, actual UDP errors are discarded by Send; its return is the resize status. UDP port narrowing, header writes before address-family checks and later interface/callback reads remain explicit.

Worker Init exported6/17 with4/6 runtime checks. Send announced124 and timed out at90seconds without JSON. Ordinary netConfigInterface/mdnsClientSendQuery requirements announced15/53 and timed out; the Send fixture failed on Typed unsized-array modeling before goals. IPv4 source selection165/165 has a stronger domain and does not validate sparse zero-interface callers. Multicast, IGMP, UDP, allocation and buffer helper gaps remain. Original nonexistent swap16 selectors failed without goals; separate corrected swapInt16 exported2/2 while the corrected combined438-goal schedule timed out. The ten view hashes are identical, but schedules are never aggregated. False Init0/1 and false Send0/5 remain unproved and are rejected by actual-body Eva controls.

Of23 finite Eva contexts, only original/init-result initFull have positive selected rows without specification fallback, each with two helper From checks. Sparse and zero-interface callers are pruned by stronger existing helper requirements. Send-resize and Send-wrap have four Valid count From checks and one Valid frame, but Unknown return/helper checks prevent positive caller validation. The false-Send context also contains Valid count dependencies; those do not validate its false return post. Default NIC specifications, memcmp abstraction, initialization losses and all warnings remain visible.

Each original/candidate native view executes24 Init cases,269 Send cases and two actual mdnsClientSendQuery calls in plain and ASan/UBSan builds, with nine separate abort controls. Actual multicast, IGMP, NIC/socket, UDP, endian, encoding and allocation/free bodies are linked. The registered mdnsProcessMessage symbol is explicitly rebound to an abort function: only address registration is tested, and invocation through the stored pointer aborts. This is not production callback identity or end-to-end reception. Three lower network/filter boundaries abort; a UDP observer delegates to the real body and returns its real result. No successful provider is fabricated.

Seventy-two native unit/view strict checks retain twelve sign-compare failures in exactly four helper units. All144 optimized builds retain Werror, except that single warning category in those four helpers; target and caller remain fully strict. All72 preprocessing comparisons match. MDNS/DNS trace macros are undefined/off; no enabled-logging claim is made. Historical native01–04 compilation/link failures and corrected-selector attempts remain preserved.

All captured source/header views, helper contracts and loops, generated profiles, selected tools and751 installed Frama-C/Why3 share files are checked. Dynamic runtime libraries/plugins and every compiler subprogram are not exhaustively frozen. Two small adapters capture the actual coordinator baseline-selection path without changing proof commands. No production C/H or installed model changes are made. Integration requires31 policy and15 feature tests. See [worker handoff](parallel-mdns-init-send/WORKER_HANDOFF.md), [coordinator audit](parallel-mdns-init-send/coordinator-review.json) and [machine record](parallel-mdns-init-send-results.json).

| Schedule | Coordinator result | Runtime checks Valid/total |
|---|---:|---:|
| formal/independent-init-result | 6/17 | 4/6 |
| formal/independent-send-resize | No JSON; announced 124 | Unavailable |
| formal/helper-ipv4JoinMulticastGroup | 12/15 | 7/8 |
| formal/helper-ipv4FindMulticastFilterEntry | 26/26 | 9/9 |
| formal/helper-ipv4CreateMulticastFilterEntry | 67/67 | 19/19 |
| formal/helper-ipv4UpdateMulticastFilter | No JSON; announced 134 | Unavailable |
| formal/helper-ipv6JoinMulticastGroup | 11/22 | 5/10 |
| formal/helper-ipv6FindMulticastFilterEntry | 28/32 | 7/7 |
| formal/helper-ipv6CreateMulticastFilterEntry | 47/52 | 18/18 |
| formal/helper-ipv6UpdateMulticastFilter | No JSON; announced 150 | Unavailable |
| formal/helper-udpRegisterRxCallback | 70/71 | 21/22 |
| formal/helper-udpSendBuffer | No JSON; announced 122 | Unavailable |
| formal/helper-netBufferSetLength | No JSON; announced 127 | Unavailable |
| formal/helper-netBufferGetLength | 24/24 | 9/9 |
| formal/helper-netBufferAt | 25/39 | 13/19 |
| formal/helper-ipv4SelectSourceAddr | 165/165 | 115/115 |
| formal/helper-ipv6SelectSourceAddr | No JSON; announced 179 | Unavailable |
| formal/helper-igmpHostStateChangeEvent | No JSON; announced 107 | Unavailable |
| formal/helper-igmpHostFindGroup | 31/31 | 13/13 |
| formal/helper-igmpHostCreateGroup | 13/24 | 11/20 |
| formal/false-init-posts | 0/1 | 0/0 |
| formal/false-send-posts | 0/5 | 0/0 |
| formal/fixture-init-full | 3/8 | 3/4 |
| formal/general-targets | No JSON; announced 91 | Unavailable |
| formal/affected-init-requirements | No JSON; announced 15 | Unavailable |
| formal/affected-send-requirements | No JSON; announced 53 | Unavailable |
| endian/helper-swapInt16 | 2/2 | 0/0 |
| endian/combined-send-actual-helpers-corrected | No JSON; announced 438 | Unavailable |

Init return-only and Send zero-capacity resize-failure scopes remain separate. Missing reports, stronger helper requirements, default specifications and caller gaps supply no general API certificate. Wrong/corrected selector schedules are not aggregated.

Goal outcome differences: {}

Stage status differences: {"formal/helper-netBufferSetLength": {"coordinator": {"returncode": null, "schedules": ["127"], "timeout": 90}, "worker": {"returncode": 0, "schedules": ["127"], "timeout": null}}}

Warning differences: {"formal/helper-netBufferSetLength": {"coordinator": {"Cast with incompatible pointers types": 0, "Using specification of function mdnsCompareName": 0, "\\aligned not supported": 1, "\\valid_function not supported": 1, "\\valid_function not yet implemented": 0, "incomplete": 0, "might be unsound": 0, "unbound variable in of_term": 0, "unsupported logic": 0}, "worker": {"Cast with incompatible pointers types": 0, "Using specification of function mdnsCompareName": 0, "\\aligned not supported": 1, "\\valid_function not supported": 1, "\\valid_function not yet implemented": 0, "incomplete": 4, "might be unsound": 0, "unbound variable in of_term": 0, "unsupported logic": 0}}, "formal/helper-udpSendBuffer": {"coordinator": {"Cast with incompatible pointers types": 16, "Using specification of function mdnsCompareName": 0, "\\aligned not supported": 1, "\\valid_function not supported": 1, "\\valid_function not yet implemented": 0, "incomplete": 0, "might be unsound": 25, "unbound variable in of_term": 171, "unsupported logic": 0}, "worker": {"Cast with incompatible pointers types": 16, "Using specification of function mdnsCompareName": 0, "\\aligned not supported": 1, "\\valid_function not supported": 1, "\\valid_function not yet implemented": 0, "incomplete": 0, "might be unsound": 25, "unbound variable in of_term": 182, "unsupported logic": 0}}}

Registered callback is rebound to abort; actual UDP observer delegates its result. Four helper sign-compare build qualifications retained.
