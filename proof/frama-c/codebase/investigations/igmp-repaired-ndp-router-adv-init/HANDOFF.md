# Router Advertisement Init/Deinit investigation

Reviewed/accepted/certified: **false**. Source executable bodies unchanged.

| Primary | Initial Eva→WP | Fresh final Eva→WP | Fresh independent WP |
|---|---|---|---|
| ndpRouterAdvInit | 4/4 | 4/4 | missing export |
| ndpRouterAdvDeinit | 4/4 | 4/4 | missing export |

| Final helper/caller stage | Result |
|---|---|
| final1/caller-proofDeinitOrdinary | 17/17 |
| final1/caller-proofInitOrdinary | 79/79 |
| final1/caller-proofLifecycle | 86/86 |
| final1/context-netLock | 2/2 |
| final1/context-netUnlock | 2/2 |
| final1/context-osAcquireMutex | zero goal export |
| final1/context-osReleaseMutex | zero goal export |
| final1/general-original-ndpRouterAdvDeinit | 33/37 |
| final1/general-original-ndpRouterAdvInit | missing export |
| final1/independent-netLock | 5/5 |
| final1/independent-netUnlock | 5/5 |
| final1/independent-osAcquireMutex | 1/1 |
| final1/independent-osReleaseMutex | 1/1 |

Stage inventory (not a synthetic proof aggregate): {'completed_wp': 22, 'incomplete_wp': 7, 'csv_files': 56, 'csv_rows': 115797}
24 effective controls; 0 ineffective: .
Both final modes use one unchanged snapshot. Context/native success does not establish model or full From closure.

## Scope

{
  "Init": {
    "admitted": [
      "NULL context ignores arbitrary settings; NULL settings ignores arbitrary context",
      "NULL settings.interface uses only readable initialized interface field; output need not writable",
      "ordinary nonNULL: field-initialized settings, arbitrary list pointers/lengths and callback copied without traversal/call",
      "partial interface uses only stack pointer and attachment; stack readable without payload initialization",
      "settings may overlap interface storage except exact overwritten output separation obligations"
    ],
    "excluded": [
      "context overlapping copied settings or reached interface stack/attachment fields",
      "invalid reached storage; non-noRTOS or nonzero NDP trace profiles"
    ],
    "postconditions": "Pre-state copies plus field initialization; memset-only counters distinct; no whole-object initialized post or assumed bridge"
  },
  "Deinit": {
    "admitted": [
      "NULL context",
      "ordinary partially initialized context with only interface/netContext initialized; no running state prerequisite",
      "partial interface only attachment writable; existing attachment can be any pointer; stack payload unused"
    ],
    "excluded": [
      "context overlaps interface attachment",
      "invalid reached storage"
    ],
    "postconditions": "zero bytes, individual zero/init fields and detached prestate interface; both original body initialization assertions retained independently"
  },
  "callee_assumptions": "four exact freshly re-proved noRTOS helper bodies, no imported proof; libc memset remains captured model boundary",
  "E_W": "not accepted automatically, model/helper/From closure assessed after final modes",
  "scope_changes": "existing overly broad settings and whole-interface requirements replaced with reached guarded fields; new concrete copying/zero/frame claims; no equivalence claim",
  "profile": "actual automatic enabled profile; no feature override"
}

## Replay

From snapshot CycloneTCP: candidate1/setup.py --run BASELINE --out FRESH; phase_driver.py --run BASELINE --out FRESH --phase assess|controls|final; native1/native_replay.py --run BASELINE --out FRESH. Use full_share_freeze_outputs.py with the generated config, Why3 and every consumed recipe/AST/raw root. final-tools/read_results.py --prefix FRESH_PREFIX --out FRESH --baseline FRESH_BASELINE [--expected ORIGINAL_RESULTS] is read-only and records real variance. Historical finalizer is one-shot.

## Limitations

- Reviewed/accepted/certified=false. Local candidate publication and exact effective C/H/private-provider consumption, including a two-consumer revision/stale/drop fixture, do not implement shared canonical publication or reverse consumer invalidation. Root integration remains pending.
- Actual-body Eva/From→saved-context WP assessment is separate from fresh final Eva→WP and independent modular WP on one unchanged final snapshot. Nonempty successful goal exports carry exact two/four-field identities and strict boolean verdicts; zero/missing/timeouts and selected properties are not whole-contract certificates.
- Init retains NULL-context or NULL-settings early returns without reading unused objects; nonNULL settings with NULL interface need only its readable initialized interface field. Ordinary success requires initialized copied settings fields, writable context, readable interface stack field, writable attachment and exact context-versus-settings/stack-field/attachment separations. List pointers and lengths are arbitrary copied values without list traversal; callback is copied without invocation. No interval/order/lifetime validation is invented.
- Deinit retains NULL and partial context with only netContext/interface initialized. Interface requires only its writable attachment, with context/attachment separation because the stack pointer is reread after attachment write and the context is then cleared. It does not require running, initialized unused payload, previously matching attachment or whole-interface initialization. Actual source clears attachment even if another context was attached; this source behavior is not automatically classified as a defect.
- The candidate is not the entire alias domain: exact output/input separation is explicit. No claim is made for omitted overlapping context/settings or attachment cases. Pointer formation validity is separate from initialization. Readonly stack payload is admitted in actual noRTOS lock bodies; no global blanket initialization or successful provider.
- Fresh mutex and lock contracts are independently checked on actual bodies. Captured memset is an external model; warnings about generated default exits/terminates, Typed byte-to-struct casts, alignment and function-pointer validity remain limitations. Byte clearing, individual field initialization and original Deinit whole-object/byte assertions are reported separately; no assumed initialization bridge, Bytes acceptance or model repair.
- Four helper contracts are directly matched C/H. Init/Deinit use matched private provider declarations after complete types; public-header propagation remains pending. Parsed definition/provider/modular declarations are compared exactly. Existing body statements, including both Deinit initialization assertions, remain unchanged.
- Constructed public-API callers for ordinary Init, partial Deinit and Init→Deinit are separate modular checks. General-original independent runs retain original broad source contracts. No external application or network reachability is inferred from these finite callers.
- Native212 primary calls per variant consist of8 early,192 Init/Deinit matrix calls and12 partial/readonly-stack cases, with5 separate direct actual helper calls and one direct callback sentinel. Six reached false assertions per variant are separate. Seven extracted actual definitions/three original global prefixes are linkage selection, not universal execution. UBSan/GCC captured ABI only; finite native callback-copy and byte/frame observations do not repair formal function-pointer, padding or initialization models.
- Controls bind named source/line/label outcomes. False-WP requires actual named nonvalid goals; false-Eva requires first intended invalid alarm and own nonbottom target exit. Earlier Unknown/pruning is ineffective. Missing-requirement checks can reject the candidate domain rather than prove an actual storage defect; false early-return witnesses do not establish all active-domain consistency.
- All seven CSV fields, literal continuations, duplicates and statuses are retained; From is distinct. Read-only fresh replay comparison retains genuine solver/export/property variance and narrowly normalizes observed builtin temporary directories. No synthetic aggregate is a certificate.
- Both15s original baseline attempts are diagnostic: baseline1 rejected {} overrides before analysis; baseline2 correct [] ran both targets to wall timeouts. All old inputs and captures remain preserved. A companion schedule qualification corrects inherited irrelevant memcmp/send/filter prose without editing the generated schedule or importing earlier proof outcomes.
- Every substantive/native/final reader phase captures751 installed share files plus native SDK header roots, source/header/config/resolved tools and consumed recipes/AST/raw roots. This is not a claim to hash every OS file or dynamic plugin binary. Current Start/Stop superseding seal is preserved; its old active-stdout seal qualification is not rewritten.
- No production/model changes or substantive refinement. Native and formal domains remain explicit; full API acceptance requires resolving all remaining model, initialization, termination, From and caller obligations.
- Resumed after source/evidence separation. All completed formal phases retain the historical inline/private-provider frontend and are not reclassified as importer evidence. Only pending native/tests/readers/seal were executed. New native driver adds an explicit candidate argument; actual fixtures/oracles/bodies unchanged. New raw evidence is external, with compatibility links for historical reader prefix paths. Candidate templates are unresolved .acsl.in; new successor proof recipes must use the original-body importer. Current workflow adoption is recorded in resume-preflight.json; the skill hash below identifies the preserved historical assessment.
- Continuation audit1 wrapper rejected ten file-valued --input-root arguments before capture/analysis. Empty audit1-full, wrapper failure and original plan are preserved. Fresh audit2 passes those exact files as --config; tests, reader, formal and native stages were not rerun. Closing audit path is explicitly audit2-full.

Captured31policy and15feature tests passed. No new concrete implementation defect established. Tick and LinkChangeEvent are deduplicated successor preparations; fresh activation checks still required.
