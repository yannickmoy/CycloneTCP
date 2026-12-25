# UDP callback table operations

[Evidence](udp-callbacks-results.json), [annotation patch](udp-callbacks-annotations.patch).

Both functions remain unreviewed. Registration closes70/71 independent WP goals; removal closes62/64. Callback comparisons encounter the installed WP limitation for valid_function. Removal also retains a stored-interface pointer comparison obligation. All nine From clauses validate.

udpRegisterRxCallback context: 32/35 supplemental goals; selected properties {'Valid': 103, 'Unknown': 4, 'Partially proven': 2}.
udpRegisterRxCallback plain_portfolio_context: 32/35 supplemental goals; selected properties {'Valid': 103, 'Unknown': 4, 'Partially proven': 2}.
udpUnregisterRxCallback context: incomplete at120-second wall limit; exact command and error retained in evidence.
udpUnregisterRxCallback plain_portfolio_context: 25/31 supplemental goals; selected properties {'Valid': 91, 'Partially proven': 12, 'Unknown': 6}.

Registration admits NULL interface/callback errors without reading pointees; a NULL callback permits an unwritten interface context pointer. Active scans require initialized callback fields only through the first free slot and writable storage only for that slot. It writes exactly interface,port,callback,param there, returns NO_ERROR, or returns OUT_OF_RESOURCES for a full table. Live and one-past opaque pointers are stored without reading their pointees. Removal admits NULL, empty, miss and duplicate-match cases; only active metadata needed by short-circuit comparisons must be initialized, and only matching callback fields must be writable. Every matching entry is cleared. Other fields and all opaque data are unchanged. Neither function invokes a callback.

Both contracts retain full uint16 ports and context/interface aliases. Old context pointers anchor posts and loop frames. The definitions carry the full contracts; the header includes before NetContext is complete, so generated interfaces import the definition contracts after the type is complete.

The registration search-prefix initialization invariant proves in an isolated71/70 run and is adopted. Repeating active behavior conditions inside exact write sets preserves semantics while making the fallback union frame empty for invalid calls; this resolves some caller obligations. An isolated removal control adds object-pointer status for stored interfaces and reaches63/64, but that restriction is not adopted. The remaining callback check is unsupported, so no complete independent proof is claimed.

ASan/UBSan pass524,970 actual calls:262,486 registrations and262,484 removals. Each covers all65,536 ports in four state/error modes, four boundary ports across every slot/full-table state, and fresh partial-initialization calls. Two additional successful registrations store live and one-past opaque pointers. The main matrix checks complete context/interface byte snapshots and opaque-byte frames against separate first-free/all-match oracles; callbacks are never invoked. The older524,968-call run did not exercise successful non-NULL opaque stores, and is retained with that limitation.

Negative controls claiming an untouched context field becomes initialized are rejected; assertions after the intentionally false assertion become Dead and are not counted as evidence. Earlier parser failures from callback/NULL ternaries, an unexecuted native fixture correction, pre-refinement caller failures and caller timeouts are preserved. No production executable C or installed memory model changed. Frozen hashes, native caller type checks, executable preprocessing equality,31 policy tests and14 feature tests pass.

Replay from CycloneTCP into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/udp-callbacks-selection.json --out FRESH --jobs 2 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
~~~

Companions: verify_udp_callbacks_{context,dependencies,native,native_contexts}.py with --run FRESH --out FRESH_MODE. Exact diagnostic and saved-Eva plain-portfolio commands remain under out-udp-callbacks-next.
