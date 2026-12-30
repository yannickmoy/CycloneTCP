# Parallel mDNS client resolution and answer parsing

Both targets remain reviewed=false, accepted=false and certified=false. Resolve's candidate covers only a readable initialized terminated name longer than 63 characters: it returns ERROR_INVALID_LENGTH without accessing interface/output. The installed strlen model remains an assumption. Parse's candidate covers readable initialized cache states and only foreign protocols for pending entries, leaving message/record/offset unused. General cached resolution, active answers and ordinary caller compatibility remain unresolved. Fresh coordinator outcomes appear below.

The worker's Resolve schedule is 132/132 with 51/51 runtime checks. Parse initially announced 146 goals and timed out at 90 seconds without JSON; the single refinement adds checked loop invariants carrying unchanged entry facts and context identity. Entire function contracts, helpers and executable bodies remain identical. The refined Parse announces 152 and again times out; neither announcement is an exported inventory. Finite inactive/foreign Eva contexts validate four invariant rows and the frame, without universal establishment/preservation/loop-frame/termination closure.

Historical helpers remain separate: Encode79/83, Compare55/78, Find22/41, Delete36/36, ClientSendQuery14/39, CreateMessage23/85, DeleteMessage4/14, Lock/Unlock4/5 each, clock1/1 initialization-only, endian2/2 each. CreateEntry40, SendMessage75, general171 and combined343/235 schedules time out without JSON. The two ordinary caller stages are6/13 and0/7, each proving0/3 target requirement cuts with zero RTE. False Resolve1/2 leaves its added false post unproved; false Parse0/1 is unproved. Missing/empty reports and pruned or Dead properties supply no certificate.

All 26 finite contexts retain every selected property and dependency status. Positive accounting requires a successful stage, an actually reached primary target, no selected nonpositive rows and no specification fallback. Library-model assumptions remain even without fallback warnings. Resolve's bounded context has one Valid target From/frame; inactive/foreign Parse contexts have Valid frames but no target From. Missing name/state/protocol, NULL context/interface, overlap and false-post controls remain separate. Helper-only cache fixtures are not counted as primary coverage.

Each original/resolve-long/parse-inactive view runs 20 Resolve,26 Parse,4 cache-create and3 ordinary-caller cases in plain and ASan/UBSan builds, with157 actual clock and6 actual UDP calls. Native candidate views include cases outside the bounded formal preconditions; executable identity and finite behavior do not extend those contracts. All eight matching cache entries, both families and nine TTL values are exercised. Six sanitizer and four explicit backend abort controls per view remain visible. Real32MiB child allocation failure is environment-specific; observed retained counts need not match on replay.

Actual dnsCreateEntry selects and clears a borrowed cache slot, including referenced/permanent victims; it is not a nullable heap allocator. A victim-name alias can change the later source string into a disjoint single-NUL copy. Actual timestamp writes can change an aliased TTL before its reread, and timeout writes can change the next record length. Output over interface->netContext can produce a later NULL unlock access; memcpy overlap is a separate negative control. These overlays are compiler/ABI observations, without portable effective-type/provenance closure. TTL uint32 multiplication precedes MIN60000:4294968 becomes704 and536870912 becomes0. Truncated compression yields equality from direct Compare/Parse, while actual name-parser rejection and inspected Response guards prevent that callback; the full truncated Response path was not separately executed. No network acceptance or delivery claim is made.

Native clock/UDP observers delegate to actual bodies and do not supply results. Four excluded services abort. Nineteen native units are checked, with only socket_misc sign-comparison diagnostics permitted; no format warnings are suppressed. All751 installed share files,8 executable inputs and actual re-enumerated native header dependencies are captured. This is not exhaustive SDK, dynamic-library, plugin or compiler-subprogram capture. All2,282 transitive project C/H identities are compared, with four historical SNTP annotation differences retained separately.

A SHA-bound documentation supplement corrects sealed SOURCE_SCOPE.md: exactly two strategy units were omitted, proof/frama-c/strategies.c and proof/frama-c/core/strategies.c. No generated callee-interface argument was present or removed. The source-scope file's three-unit wording and removal rationale are inaccurate; sealed bytes remain unchanged and the correction is bundled. Actual helper definitions/declarations/annotations are retained, including existing C/H differences. No successful provider or initialization bridge is introduced.

Validator01 rejected four literal complete/disjoint-behavior continuation lines. Final03 preserves all seven fields, newlines and duplicate multiplicity, binds corrections to raw hashes, and passes eight reader controls. No solver or native output was rewritten. The coordinator independently checks full property reports, four-field goal identities, Valid passed verdicts, exact argv, generated sources, private contracts, native symbols and finite-context classifications. Prior42,203 addressable hashes and8,130 current inputs are preserved.

No executable production or installed-model changes. Integration requires31 policy and15 feature tests. See the [worker handoff](parallel-mdns-client-receive/WORKER_HANDOFF.md), [documentation correction](parallel-mdns-client-receive/SUPPLEMENT_MDNS_CLIENT_RECEIVE_OMISSIONS.md), [coordinator review](parallel-mdns-client-receive/coordinator-review.json) and [machine record](parallel-mdns-client-receive-results.json).

Fresh coordinator replay matches all 466 recorded command arguments and all exported goal outcomes, stage statuses and tracked warning counts. Across 45 raw property reports, the only differences are 630 generated builtin-directory pairs (540 autoIpChangeState, 90 ethUpdateErrorStats); all other six fields, statuses, continuation text and duplicate multiplicities match. Raw differences remain in the coordinator review. Actual allocation-pressure counts match at 18,463 retained allocations in each of the three views; this remains environment-specific.

| Schedule | Coordinator result | Runtime checks Valid/total |
|---|---:|---:|
| formal/independent-resolve-long | 132/132 | 51/51 |
| formal/independent-parse-inactive | No JSON; announced 152 | Unavailable |
| formal/helper-dnsEncodeName | 79/83 | 37/37 |
| formal/helper-dnsCompareName | 55/78 | 26/41 |
| formal/helper-dnsFindEntry | 22/41 | 10/24 |
| formal/helper-dnsCreateEntry | No JSON; announced 40 | Unavailable |
| formal/helper-dnsDeleteEntry | 36/36 | 11/11 |
| formal/helper-mdnsClientSendQuery | 14/39 | 12/31 |
| formal/helper-mdnsCreateMessage | 23/85 | 21/77 |
| formal/helper-mdnsDeleteMessage | 4/14 | 2/8 |
| formal/helper-mdnsSendMessage | No JSON; announced 75 | Unavailable |
| formal/helper-netLock | 4/5 | 1/1 |
| formal/helper-netUnlock | 4/5 | 1/1 |
| formal/helper-osGetSystemTime | 1/1 | 1/1 |
| formal/helper-swapInt16 | 2/2 | 0/0 |
| formal/helper-swapInt32 | 2/2 | 0/0 |
| formal/false-resolve-post | 1/2 | 0/0 |
| formal/false-parse-post | 0/1 | 0/0 |
| formal/fixture-resolve-long | 6/11 | 3/4 |
| formal/fixture-parse-inactive | 12/24 | 8/10 |
| formal/general-targets | No JSON; announced 171 | Unavailable |
| formal/affected-resolve-requirements | 6/13 | 0/0 |
| formal/affected-parse-requirements | 0/7 | 0/0 |
| formal/combined-resolve-helpers | No JSON; announced 343 | Unavailable |
| formal/combined-parse-helpers | No JSON; announced 235 | Unavailable |

Overlong-name Resolve and inactive-cache Parse scopes remain separate. Parse and general/combined reports are missing; ordinary caller requirements remain open. Native outside-domain cases do not extend the bounded contracts. Library, alias and environment-specific allocation-failure qualifications remain explicit.

Goal outcome differences: {}

Stage status differences: {}

Warning differences: {}

Native allocation-failure count variance (environment-dependent): {"original": {"coordinator_retained": 18463, "limit_bytes": 33554432, "qualification": "Actual libc failure; environmental counts need not match and are not a resource theorem.", "worker_retained": 18463}, "parse-inactive": {"coordinator_retained": 18463, "limit_bytes": 33554432, "qualification": "Actual libc failure; environmental counts need not match and are not a resource theorem.", "worker_retained": 18463}, "resolve-long": {"coordinator_retained": 18463, "limit_bytes": 33554432, "qualification": "Actual libc failure; environmental counts need not match and are not a resource theorem.", "worker_retained": 18463}}
