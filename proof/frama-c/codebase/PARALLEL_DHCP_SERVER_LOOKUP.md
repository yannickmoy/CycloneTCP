# Parallel DHCP server MAC lookup and RELEASE parser

The coordinator replayed `dhcpServerFindBindingByMacAddr` and `dhcpServerParseRelease` with private C/H contracts, actual getter and comparison macros, corrected callers and native checks. Both remain reviewed=false, accepted=false and certified=false. Exact fresh outcomes follow below.

Lookup describes the first RESERVED/COMMITTED MAC match, requiring only reached prefix states and active MAC bytes; an unused input MAC may be NULL. It requires no writes or blanket separation. RELEASE always reads context interface-pointer/index values, even on short input. Guarded server-id/lookup/IP predicates impose further storage requirements only when relevant, and its state frame allows the first matching binding to become RESERVED when IP agrees. The positive release post covers a first server-id option. Its possible-byte-offset predicates conservatively include unreachable bytes after END or inside payloads, overrestricting some legitimate early-error paths. The inherited getter still requires the whole options range initialized and length-header<=SIZE_MAX-255. These are candidate domains, not proved general API contracts.

Worker independent results were lookup29/44 (runtime9/13), RELEASE26/50 (runtime10/23), getter59/61 (runtime23/24). All open primary goals have failed Why3 translation verdicts, not merely solver timeouts. Typed incompatible casts and unbound-variable diagnostics remain. Actual MAC/IPv4 macros call unchanged memcmp specifications for6/4 bytes; wrapper posts remain open at7/12 and11/12. Five modular callers each emit two union-unsoundness warnings and are diagnostic rather than sound validation. No installed model changes or Bytes workaround is used.

Fresh coordinator replay preserves all primary outcomes. The matching and different-IP RELEASE callers each prove17/33 rather than the worker18/33: their options_read call requirement remains unproved in the fresh run. Goal identities, stage statuses, warnings and all seven-field property rows otherwise match. These two historical successes are not substituted into the fresh result.

False target posts remain0/1 but encounter the same translation failure, so they are weak negative controls. The ordinary same-field separation control is0/1 without those union/translation warnings. Eva cannot evaluate memcmp logic and explores an infeasible lookup path for wrong server-id, then prunes at an Invalid state precondition. This is neither a runtime-defect claim nor positive coverage. Lookup From remains Unknown in reached fixtures; getter From is contextually Valid in six parser fixtures. RELEASE has no explicit finite From clause and its matching state frame remains Unknown. Public dispatch/callback and other lookup callers remain unproved.

Each original/candidate native executable performs179,212 assertions,21,764 lookup calls,43,528 RELEASE calls and5,120 macro/libc comparisons. Seven invalid-domain sanitizer controls exit with actual diagnostics. Native tests retain first-match precedence, partial and read-only cases, actual memcmp external linkage, and captured nm/ldd/libc identities; they do not prove arbitrary alias safety or detect all uninitialized reads. No production bug or external reachability claim follows from these checks.

All seven original/candidate C/H token comparisons and native preprocessing bytes match. Two consumed common C/H files retain historical worker formatter annotations that differ from main; their executable tokens and selected dhcpGetOption C/H contract match main exactly. Two further historical DHCPv6 annotation differences are captured but unconsumed. Exact differences remain in the bundle; no formatter property is counted.

The fresh unified driver reruns all independent targets and corrected byte-storage callers. Historical complete01 caller fixture parse failures remain diagnostics; callers02 supplies the corrected historical comparison, with explicit phase lineage. Early const-logic parse failure and native01's smaller sample matrix remain archived. Frozen inputs cover source/header/script/config/Why3/tool captures and all751 installed share files; native captures additionally include nm,ldd and libc.so.6. This is not a full host image. All31 policy and15 feature tests pass after import; production C/H stay unchanged.

See the [worker handoff](parallel-dhcp-server-lookup/WORKER_HANDOFF.md), [coordinator audit](parallel-dhcp-server-lookup/coordinator-review.json) and [machine record](parallel-dhcp-server-lookup-results.json). Replay `run_lookup.py` with its default all phase and `run_native.py` into fresh outputs under `model_freeze_all.py`, using the matching feature-enabled baseline. Historical `audit.py` refers to worker-phase history; the coordinator audit retains the fresh unified lineage separately.

| Schedule | Coordinator result | Runtime checks Valid/total |
|---|---:|---:|
| complete/false-separation | 0/1 | 0/0 |
| complete/proofReleaseMatch | 17/33 | 11/19 |
| complete/missing | 18/44 | 0/0 |
| complete/macro-comparisons | 18/24 | 0/0 |
| complete/proofReleaseIdle | 14/27 | 7/13 |
| complete/proofReleaseEmpty | 8/14 | 0/0 |
| complete/proofLookupFirst | 3/7 | 0/0 |
| complete/dhcpServerFindBindingByMacAddr-false-post | 0/1 | 0/0 |
| complete/proofLookupLater | 3/7 | 0/0 |
| complete/proofReleaseWrongId | 15/27 | 7/13 |
| complete/proofLookupAlias | 4/8 | 1/1 |
| complete/proofReleaseShort | 8/14 | 0/0 |
| complete/independent-dhcpServerParseRelease | 26/50 | 10/23 |
| complete/proofLookupIdle | 3/7 | 0/0 |
| complete/option-helper | 59/61 | 23/24 |
| complete/dhcpServerParseRelease-false-post | 0/1 | 0/0 |
| complete/proofReleaseDifferentIp | 17/33 | 11/19 |
| complete/independent-dhcpServerFindBindingByMacAddr | 29/44 | 9/13 |

Only exported JSON schedules count as proof evidence; Historical independent and corrected-caller phase lineage is explicit; no missing report is counted.

Goal outcome differences: {"complete/proofReleaseDifferentIp": [{"behavior": null, "coordinator_passed": false, "goal": "typed_proofReleaseDifferentIp_call_dhcpServerParseRelease_requires_options_read", "worker_passed": true}], "complete/proofReleaseMatch": [{"behavior": null, "coordinator_passed": false, "goal": "typed_proofReleaseMatch_call_dhcpServerParseRelease_requires_options_read", "worker_passed": true}]}

Stage status differences: {}

Warning differences: {}
