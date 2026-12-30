# Parallel IGMP host message and report processing

Both targets remain reviewed=false, accepted=false and certified=false. The Report candidate covers guarded mode/address/table paths; the dispatcher covers Reports, ignored types/lengths and explicitly narrow Query early returns. The general APIs and Query providers remain unproved. Fresh coordinator schedules and differences appear below.

Report reads compatibility mode before message. Mode above V2 permits NULL message; pseudoHeader and length are unused. At earlier modes, nonmulticast addresses return before scanning. The first active matching row wins, so an IDLE match blocks a later DELAYING duplicate. Only a selected DELAYING row writes flag=FALSE then state=IDLE, leaving its timer unchanged. The candidate conservatively requires all four state fields and active addresses initialized on a scan, even if an earlier match would suffice. Only the selected state/flag fields must be writable. Inactive addresses and irrelevant flags/timers/interface/netContext need not be initialized.

There is no explicit separation requirement. Postcondition selectors use the prestate, including dispatcher message.type, because writes may overlap already-consumed message fields. The updated behavior conservatively permits writes to all table state/flag fields; posts constrain states and initialized nonselected flags. This is not an exact write-set or padding-initialization theorem. Dispatcher reads type even at length zero; Query length exactly 8 selects legacy, length at least 12 selects V3, and lengths 0–7 or 9–11 are ignored. Reports dispatch regardless of length. Legacy invalid-group/wrong-general-destination and V3 compatibility/short-header/invalid-group/wrong-destination returns are the only admitted Query helper domains.

Worker modular Report is 39/46 with 13/14 runtime checks, dispatcher 55/62 with 6/6, Find 46/46 with 15/15, and endian 2/2. Legacy Query announces 1,195 and V3 990 goals, both timing out at 100 seconds without JSON. The sole follow-up removes attached Find C/H contracts and inlines its actual body without changing the target contract/domain. Report becomes 95/101 with all 41 runtime goals and 14 loop goals Valid, but six update/state/other-flag/frame goals remain. Parsed code contains 31 physical RTE assertion blocks and one actual loop annotation, with no residual Find call or statement contract. The initial audit confused physical blocks with generated goals; its failed script/output remain archived. The corrected audit changes no proof input or result. Modular and inline results are separate.

Caller results remain conditional: Report 90/93, dispatcher 65/67, early dispatch 127/128, partial/readonly 24/28, alias 11/14, and true/false separation 9/10. Actual-body Eva retains Unknown/Dead properties; finite selected From results are 3/5/0/3/3 for those five callers. Sixteen missing-requirement controls reject the intended clauses. False Report is 0/5, false Message 0/6, and inline false Report 3/8 with false branches unproved; actual Eva also rejects both reachable primary false posts. No missing report, imported property or Dead successor counts as independent proof.

Each original/candidate native binary passes 368,640 initialized Report frame comparisons, 2,536 ignored-dispatch cases, 16 early Queries, five partial cases, two readonly cases and eight alias cases. The eight casts into context fields are captured GCC/ABI observations, without a portable effective-type/provenance claim. Four additional accepted legacy Queries use actual timer/clock/MatchGroup bodies with all groups NON_MEMBER; they lie outside the formal early-return helper domain. Ten selected actual definitions are copied verbatim with full declaration prefixes; selection/linkage is not universal execution coverage. Full preprocessing is independently raw-byte-identical and token-identical. Whole-TU syntax permits the recorded sign-compare/incompatible-pointer exceptions; selected-definition builds retain strict Werror without those exceptions. Twenty direct/reached backend and false-return aborts plus two trace-profile compile rejections are preserved. No successful backend replacement, Init execution or network/RNG closure is claimed.

All 37 historical CSV reports retain seven fields, literal recognized behavior continuations and duplicate multiplicities. Reader failures on continuations and repeated properties remain archived. Fresh results compare actual command vectors, complete property identities and exported unique goal/behavior/property/function keys. Every substantive phase captures all 751 installed share files and 27,856 native system/compiler headers; 14 actual native dependency units are checked against the manifest. Earlier baseline and two parse failures did not enumerate native system headers and are not retroactively covered. The failed range-token and missing-visibility parse attempts, failed 31-versus-41 audit, prior 866-file ReportV3 seal, dirty-original patch lineage and all model warnings remain visible. No executable production or installed-model changes are made. Integration requires 31 policy and 15 feature tests.

See the [worker handoff](parallel-igmp-host-receive/WORKER_HANDOFF.md), [coordinator review](parallel-igmp-host-receive/coordinator-review.json) and [machine record](parallel-igmp-host-receive-results.json).

Portable-reader qualification: the first read-only validation rejected a raw native dependency hash. In ten dependency commands, generated net_config.h differs only in its absolute include path to the snapshot configuration; that included file has the same hash and every other byte/dependency agrees. A separate read-only adapter preserves both raw hashes and verifies the exact relocation. The initial failed validation remains archived. No proof or native phase was rerun.

| Schedule | Coordinator result | Runtime checks Valid/total |
|---|---:|---:|
| independent/igmpHostFindGroup | 46/46 | 15/15 |
| independent/igmpHostProcessMembershipQuery | No JSON; announced 1195 | Unavailable |
| independent/igmpHostProcessMembershipQueryV3 | No JSON; announced 990 | Unavailable |
| independent/igmpHostProcessMembershipReport | 39/46 | 13/14 |
| independent/igmpHostProcessMessage | 55/62 | 6/6 |
| independent/swapInt16 | 2/2 | 0/0 |
| followup/report-actual-find-inline | 95/101 | 41/41 |
| evidence/false-igmpHostProcessMembershipReport | 0/5 | 0/0 |
| evidence/false-igmpHostProcessMessage | 0/6 | 0/0 |
| evidence/false-inline-report | 3/8 | 0/0 |
| evidence/proofAliasCaller | 11/14 | 4/5 |
| evidence/proofDispatchCaller | 65/67 | 2/2 |
| evidence/proofEarlyDispatch | 127/128 | 0/0 |
| evidence/proofPartial | 24/28 | 0/0 |
| evidence/proofReportCaller | 90/93 | 4/4 |
| evidence/proofSeparation | 9/10 | 0/0 |

Report modular and actual-Find inline schedules remain separate. Both narrow Query helper reports are missing, so dispatcher goals remain conditional. No complete inventory, partition union, whole API or caller closure is claimed.

Goal outcome differences: {}

Stage status differences: {}

Warning differences: {}
