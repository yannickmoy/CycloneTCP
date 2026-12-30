# Router Advertisement Tick / LinkChangeEvent — local unreviewed handoff

Original-body ACSL Importer investigation on frozen private sources. reviewed=false, accepted=false, certified=false.

| Phase | Selection | Valid / scheduled | Classification |
|---|---|---:|---|
| assess1 | context-osGetSystemTime | 0 / 0 | empty_not_certificate |
| assess1 | independent-osGetSystemTime | 2 / 2 | completed_nonempty |
| assess1 | context-ipv6GetLinkLocalAddrState | 4 / 4 | completed_nonempty |
| assess1 | independent-ipv6GetLinkLocalAddrState | 14 / 14 | completed_nonempty |
| assess1 | context-ndpRouterAdvTick | 6 / 6 | completed_nonempty |
| assess1 | independent-ndpRouterAdvTick | 71 / 71 | completed_nonempty |
| assess1 | context-ndpRouterAdvLinkChangeEvent | 4 / 4 | completed_nonempty |
| assess1 | independent-ndpRouterAdvLinkChangeEvent | 131 / 140 | completed_nonempty |
| final1 | context-osGetSystemTime | 0 / 0 | empty_not_certificate |
| final1 | independent-osGetSystemTime | 2 / 2 | completed_nonempty |
| final1 | context-ipv6GetLinkLocalAddrState | 4 / 4 | completed_nonempty |
| final1 | independent-ipv6GetLinkLocalAddrState | 14 / 14 | completed_nonempty |
| final1 | context-ndpRouterAdvTick | 6 / 6 | completed_nonempty |
| final1 | independent-ndpRouterAdvTick | 71 / 71 | completed_nonempty |
| final1 | context-ndpRouterAdvLinkChangeEvent | 4 / 4 | completed_nonempty |
| final1 | independent-ndpRouterAdvLinkChangeEvent | 131 / 140 | completed_nonempty |
| final2 | context-osGetSystemTime | 0 / 0 | empty_not_certificate |
| final2 | independent-osGetSystemTime | 2 / 2 | completed_nonempty |
| final2 | context-ipv6GetLinkLocalAddrState | 4 / 4 | completed_nonempty |
| final2 | independent-ipv6GetLinkLocalAddrState | 14 / 14 | completed_nonempty |
| final2 | context-ndpRouterAdvTick | 6 / 6 | completed_nonempty |
| final2 | independent-ndpRouterAdvTick | 71 / 71 | completed_nonempty |
| final2 | context-ndpRouterAdvLinkChangeEvent | 4 / 4 | completed_nonempty |
| final2 | independent-ndpRouterAdvLinkChangeEvent | 131 / 140 | completed_nonempty |
| final3 | context-osGetSystemTime | 0 / 0 | empty_not_certificate |
| final3 | independent-osGetSystemTime | 2 / 2 | completed_nonempty |
| final3 | context-ipv6GetLinkLocalAddrState | 4 / 4 | completed_nonempty |
| final3 | independent-ipv6GetLinkLocalAddrState | 14 / 14 | completed_nonempty |
| final3 | context-ndpRouterAdvTick | 6 / 6 | completed_nonempty |
| final3 | independent-ndpRouterAdvTick | 71 / 71 | completed_nonempty |
| final3 | context-ndpRouterAdvLinkChangeEvent | 4 / 4 | completed_nonempty |
| final3 | independent-ndpRouterAdvLinkChangeEvent | 131 / 140 | completed_nonempty |
| callers1 | modular-proofTick | 61 / 61 | completed_nonempty |
| callers1 | modular-proofLink | 235 / 235 | completed_nonempty |
| callers1 | modular-proofGetter | 9 / 9 | completed_nonempty |
| callers1 | ordinary-ipv6LinkChangeEvent | None / None | missing_export |
| callers1 | ordinary-netTick | None / None | missing_export |

## Scope and limitations

- Read-only audit1 failed on the recorded argv object schema; audit2 then failed on an incorrect assumption that the advertised helper-tools directory was nonexistent. Audit3 preserves the corrected argv schema and records the actual directory existence without that false assumption. All failed audit captures are retained; no proof/native/test/reader rerun.
- Final3 all-declared-SDK outer freeze FAILED when four unused Linux/RDMA headers changed. Exact actual dependency intersection is empty, all other declared inputs and all inner actual-input freezes are unchanged. The final independent/combined results remain provenance-qualified; no fully unchanged all-declared-input final capture is claimed.
- Tick theorem is NULL or link down or not running or non-preferred link-local state only. It excludes legitimate preferred, not-expired inputs as well as sends. No general Tick/API closure.
- Link admits partial fields and conditional separation; it retains eight output-initialization and one cached-interface pointer-value obligation in the original/final schedules when present. Exact raw final schedule determines the count.
- Clock uses real volatile systemTicks and actual no-RTOS body. Its interface has only return dependencies; no initialized-result bridge or prestate clock-value guarantee. Getter helper is independently scheduled.
- Eva and Eva-to-WP are finite fixture contexts. Independent modular WP and actual ordinary caller schedules are separate. No sum of goals across modes is an API certificate; empty clock JSON is not a certificate.
- Modular proofLink uses the candidate Link interface despite the primary open obligations. Its successful caller schedule is conditional, not independent closure of Link.
- Actual preferred expiry/send, callbacks, network effects and random-delay paths remain outside Tick candidate. Native reaches an abort-only send boundary, never a successful substitute.
- Typed union/Hoare/pointer/initialization and unsupported checks remain in logs and seven-field properties. From statuses are retained individually, not inferred from other successful goals.
- Initial/final1/control/caller captures omitted actual WP/Eva/From dynamic binaries because discovery searched the advertised helper-tools directory and its parent rather than the actual native plugin siblings. Outer pinned importer and all shares/source/SDK/tool executables. final2 captures real Frama-C plugin roots but omits separate Why3/Qed libraries. final3 captures the complete installation, Opam libraries and resolved ELF dependencies; older capture coverage is not repaired retroactively.
- No-variadic-translation is explicit in every candidate analysis; chosen actual call chain has no variadic call. Unrelated whole-TU variadic code is retained. Optional SOCKET_DEFAULT_MSG binding attempt rejected strict anonymous-member projection and is unused.
- Native original/candidate extracted definitions retain full original prefixes once per translation unit, with exact full preprocessing tokens and body hashes; finite UBSan/GCC observations are not arbitrary pointer/provenance, asynchronous-clock or universal execution proofs.
- Lane-private catalog includes explicit historical private-baseline differences from canonical main plus candidate overrides; it is not shared canonical reuse. Templates are pending root integration and consumer invalidation; all review/acceptance/certification flags remain false.

## Replays and provenance

Raw commands, actual statuses, full property rows and exact goal keys remain in the external phase directories. Baseline is diagnostic only. The reader validates successful nonempty schedules and named false goals; missing/empty reports and ineffective controls remain explicit.

Native observations: 47 restricted primary calls, one broader preferred-not-expired call, nine helper calls, and seven abort controls per original/candidate view. Four selected definitions is a selection/linkage count, not universal execution coverage.

Tests: policy 31, features 15, and seven adapter boundary tests; contemporaneous full source/share/header/plugin capture. See tests1 logs for actual counts.

Source candidates and runners: /home/moy/framac_by_llm_project/CycloneTCP/proof/frama-c/specs/contracts/packages/router-advertisement-lifecycle and /home/moy/framac_by_llm_project/CycloneTCP/proof/frama-c/specs/runners/packages/router-advertisement-lifecycle. Candidate publication/consumer mapping is pending root integration; no central registry or production source changed.

Final reader: tick-link-report-v5; corrected audit/finalizer: tick-link-report-v7; corrected capture: tick-link-provenance-v2. Exact final replay: run_final_capture.py --evidence <task> after historical fixed phases; controls/callers/native run through tick-link-final-plan-v2/run_final.py. Both enforce fresh output paths. For a new task, prepare a source-bound catalog from the chosen canonical revision before replay.

No confirmed new implementation repair. Next reserved targets: slaacStart and slaacDeinit.
