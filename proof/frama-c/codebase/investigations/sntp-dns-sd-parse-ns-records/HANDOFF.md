# DNS-SD authority-record parsing: bounded investigation

Primary: `dns_sd/dns_sd_responder_misc.c:dnsSdResponderParseNsRecords:1`. Source C SHA256 `9cd13d3b05d34504ab5f3eb811453ac27e7028798cc2b5497ae69605b979e1ae`; header SHA256 `8a032e4938d31e127901867ca401c1c7976221a4dde06e4c1b5733d055b56d10`. The captured profile is x86_64 little-endian, DNS-SD/mDNS and IPv4/IPv6 enabled, no RTOS; native and formal libc boundaries remain explicit. Worker self-review only; reviewed/accepted/certified=false. No general theorem or accepted helper closure is claimed. The appended final schedules and external read-only reports give actual outcomes; failed exports and model limitations remain explicit.

The original-body ACSL Importer candidate retains actual source ordering and all helper interfaces. It requires a readable initialized DNS-SD context pointer; non-NULL contexts conditionally need an initialized readable service count, and positive counts need an initialized readable list pointer. No global whole-service, string, packet, output, separation or ownership assumption is introduced. Absent-context, empty-list and checked quiet-service behaviors have no writes/exits. Quiet means each traversed slot's first instance character is readable/initialized, and if nonzero its first service character is likewise readable/initialized and zero. These no-write behaviors overlap legitimately. General active-path memory, termination, writes and dependencies remain incomplete. The void no-write interface has no invented output From clause.

Source order matters: a NULL context returns before count/query reads; an empty count returns before list/query reads. Within each live slot, the first instance character short-circuits the service-name character. The function never filters responder state. Active paths choose the first remote tiebreaker through actual GetNext, compare local TXT then SRV, and write tieBreakLost=TRUE only on a later remote record or an extra third remote record. Earlier/equal/exhausted lists preserve existing flag values, including nonboolean 7. Both branches at j>=3 break; no invented counter-overflow defect. The count/list and subsequent records remain live rereads, so arbitrary aliases and callbacks are not proven preserved.

Canonical resolution/publication/materialization checks bind actual declarations and definitions plus 763 merged interfaces. Helpers remain original candidates, not accepted providers. The target sidecar is imported into an original executable-body view with only its interface replaced. The two normalized compounds checked by the importer diagnostic are declaration-free loop scopes; exact remaining tokens and negative recognizer controls are retained. The analysis uses original bodies, not reparsed normalized code. Model/libc paths stay original. Source selection and actual omitted generated strategy units are audited from the actual baseline WP argv; printed output operands are excluded from that inventory.

Formal fixtures distinguish sparse absent/empty/first-character/no-record contexts from fully initialized finite packet contexts and actual mdnsResponderProcessQuery callers. A non-final embedded flexible-array UdpHeader was rejected by the formal frontend; the final fixture uses checked 8-byte storage and an owned writable initialization cast. The native fixture retains the separately measured GNU layout. Neither is a portable effective-type, alignment or lifetime theorem. Memset-induced pointer initialization, Typed/packed/union properties, string semantics and recursive compressed-name helpers remain model boundaries. No omitted helper requirements are silently removed.

The fixed formal schedule separates eight independent helpers, selected absent/empty and quiet behaviors, 45 actual-body Eva/From entries, six fresh Eva→WP contexts and seven independent target/caller/false-control schedules. A complete proof export requires rc0, no timeout, a nonempty actual report, exact announced inventory, unique four-part and goal/behavior identities and passed/Valid agreement. Missing/model-error/partial reports remain diagnostics. Literal seven-column property bytes, continuation lines, duplicates and statuses are retained. False-post efficacy requires that control's named property and target non-bottom exit, without earlier invalid helper/loop cuts; unrecognized void end states stay nonpositive.

The native matrix contains 677 cases per original/candidate plain/sanitized program (660 ordered-record matrix, eight read-only cases, six malformed cases, one actual ordinary caller and two multi-service cases), with26 negative executions. Actual completion/counts and fault categories are appended from the validated report; these source-defined scenarios alone are not outcomes. The independent oracle sorts/deduplicates actual record bytes and checks TXT/SRV prefix order. All SRV names are the same host.local, so this is not a general compressed-name oracle. Read-only and whole-fixture frame comparisons remain finite C/ABI observations. Four exactly typed wrappers delegate to actual target/Create/Delete/Free bodies; the sole excluded IP send abort is controlled directly. No successful allocation/network provider exists. Direct target has no allocation; the ordinary caller's real allocation success is finite, not a resource guarantee. Native poison is not Eva-uninitialized memory. There is no positive general alias scenario and no network-delivery/authenticity/security claim.

Memory controls are classified from the actual first reported frame, file/hash/line, printed width and allocation bounds. This is the first sanitizer-reported fault, not a proof of the first C undefined operation. NULL/undersized/freed active-path controls are finite invalid-memory observations; the candidate does not globally exclude every active invalid input. Exact strict sign-compare exceptions, actual 92 before/after compiler dependency sets, 46 original/candidate preprocessing pairs, full runtime inputs and actual binary ldd coverage are required. Full runtime coverage includes Frama/Opam plugins/Qed/Why3, GCC children/startfiles, Python bytecode/extensions and ELF dependencies; historical narrower captures are not extended retroactively.

No new production repair is proposed from these fixtures. Earlier DNS-SD formatter/comparator repairs are source-bound dependencies, not inherited proof acceptance. All preparation failures, unexecuted drafts/maps, original fixed limits and old evidence remain intact. The31 policy+15feature tests receive a first contemporaneous capture after substantive closure. Appended counts come only from the read-only validated reports; the exact property formulas/source locations and raw four-part identities remain in those reports.

The sparse no-record context reaches its own target exit without initializing query.length or unrelated service fields. Its reached target RTE rows are Valid while unreached rows remain Dead; this is a finite storage/entry observation. Active TXT contexts use strncasecmp/memcmp specifications and log unsupported logic memchr/memcmp evaluation plus inability to split result==0. Their selected memory checks do not establish exact record choice or comparison result. Four false controls have reached void end-state blocks; the final reader additionally binds named assertion/source, CSV and earlier cuts before classifying efficacy. The active false-win control remains separate.

Selected absent/empty and quiet WP schedules contain zero RTE goals and retain open exit/frame obligations. The unannotated loops and live-field aliases are source-level reasons to investigate checked invariants/frames next, not a verified explanation of every failed VC. No additional entry/helper assumptions or loop hints were added, and no substantive refinement was executed. The full target's active input contract remains incomplete by design, so this is not a general safety result.

Publication is a reusable specs source candidate with source-bound local interface metadata; central catalog publication/review and affected-caller invalidation remain coordinator-owned. The metadata ordinary_source_call_sites/function field names the referenced callee at an original call location, not the enclosing caller. consumer-audit01.json supplies the independently parsed containing caller (mdnsResponderProcessQuery) and the broader selected-unit direct-call census, without claiming repository-wide callback completeness. The only modified interface is the primary target; unchanged helper contracts remain hypotheses.

Preparation chronology includes an unexecuted malformed generator draft repaired before parsing; a normalized uint_t cast reader failure; the exact two-loop-compound reader correction; a copied error_t signature regex rejected before compiler execution; then the embedded flexible-array fixture failure and const-view initializer failure. Final formal readiness uses byte-backed storage and owned writable initialization. PREPARATION_HISTORY.json and complete source deltas bind every retained success/failure. NATIVE_MAP01 was unexecuted; MAP02 only added the already-bound plan array for the reader before native execution. No old counts substitute for current reports.


| Final schedule | Passed/total | RTE passed/total | Completed nonempty export |
|---|---:|---:|---|
| wp-swapInt16 | 2/2 | 0/0 | True |
| wp-dnsParseName | 60/72 | 24/30 | True |
| wp-dnsCompareEncodedName | None/None | None/None | False |
| wp-mdnsCompareName | None/None | None/None | False |
| wp-mdnsCompareRecord | None/None | None/None | False |
| wp-dnsSdResponderGetNextTiebreakerRecord | None/None | None/None | False |
| wp-dnsSdResponderCompareTxtRecord | None/None | None/None | False |
| wp-dnsSdResponderCompareSrvRecord | None/None | None/None | False |
| wp-early-ns | 20/28 | 0/0 | True |
| wp-quiet-ns | 6/14 | 0/0 | True |
| combined-absentNs | None/None | None/None | False |
| combined-emptyNs | None/None | None/None | False |
| combined-firstEmpty | None/None | None/None | False |
| combined-noNs | None/None | None/None | False |
| combined-txtLater | None/None | None/None | False |
| combined-ordinaryEmptyAuthority | None/None | None/None | False |
| wp-dnsSdResponderParseNsRecords | None/None | None/None | False |
| wp-mdnsResponderProcessQuery | None/None | None/None | False |
| wp-falseAbsent | 9/10 | 0/0 | True |
| wp-falseEmpty | 9/10 | 0/0 | True |
| wp-falseQuiet | 8/10 | 0/0 | True |
| wp-falseNoRecords | 2/3 | 0/0 | True |
| wp-falseWin | 2/3 | 0/0 | True |

Native original/candidate plain/sanitized programs: 4; cases per program: [677, 677, 677, 677]; negative executions: 26; exact commands: 318; actual header dependency sets: 92. These finite observations are separate from formal closure.

| Negative execution | Observed category | Printed access widths | Spatial region offsets |
|---|---|---|---|
| control-original-san-1 | UBSan runtime diagnostic | not printed | not printed |
| control-original-san-2 | heap-buffer-overflow | READ8 | not printed |
| control-original-san-3 | UBSan runtime diagnostic | not printed | not printed |
| control-original-san-4 | UBSan runtime diagnostic | not printed | not printed |
| control-original-san-5 | heap-use-after-free | READ1 | offset 16; extent 248 |
| control-original-san-6 | heap-buffer-overflow | READ1 | offset 22; extent 13 |
| control-original-san-7 | SEGV | not printed | not printed |
| control-original-san-8 | UBSan runtime diagnostic | not printed | not printed |
| control-original-san-9 | UBSan runtime diagnostic | not printed | not printed |
| control-original-san-10 | deliberately false functional assertion | not printed | not printed |
| control-original-san-11 | deliberately false functional assertion | not printed | not printed |
| control-original-san-12 | deliberately false functional assertion | not printed | not printed |
| control-original-san-13 | direct abort-only IP boundary | not printed | not printed |
| control-candidate-san-1 | UBSan runtime diagnostic | not printed | not printed |
| control-candidate-san-2 | heap-buffer-overflow | READ8 | not printed |
| control-candidate-san-3 | UBSan runtime diagnostic | not printed | not printed |
| control-candidate-san-4 | UBSan runtime diagnostic | not printed | not printed |
| control-candidate-san-5 | heap-use-after-free | READ1 | offset 16; extent 248 |
| control-candidate-san-6 | heap-buffer-overflow | READ1 | offset 22; extent 13 |
| control-candidate-san-7 | SEGV | not printed | not printed |
| control-candidate-san-8 | UBSan runtime diagnostic | not printed | not printed |
| control-candidate-san-9 | UBSan runtime diagnostic | not printed | not printed |
| control-candidate-san-10 | deliberately false functional assertion | not printed | not printed |
| control-candidate-san-11 | deliberately false functional assertion | not printed | not printed |
| control-candidate-san-12 | deliberately false functional assertion | not printed | not printed |
| control-candidate-san-13 | direct abort-only IP boundary | not printed | not printed |

Exact first reported frames, source/hash/line, addresses and geometry are in native-audit01/result.json. A UAF remains temporally invalid even when spatial bounds are in range; signal/null-member widths are not inferred. These are local invalid-memory controls, not network reachability findings.


Schedules overlap and are not added. Full four-part goal identities, seven-field literal CSV, controls, failed exports and exact argv remain in the external read-only reports. The unchanged candidate received actual-body Eva/From, fresh finite combined and independent modular schedules; no prior result fills an open obligation.

Evidence: /home/moy/framac-proof-evidence/dns-sd-lifecycle-20261230/parse-ns-records
Result SHA256: 6c356d26c0af476bc25584019dd1557e937879696503946c4a86308d9a531c6a
Assets: 111; raw files: 9564; closed stable captures: 18. Captured31 policy+15feature tests passed. Worker self-review only; reviewed/accepted/certified=false.
