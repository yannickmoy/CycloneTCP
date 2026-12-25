# IGMP and MLD retransmission scans

Follow-up to [RETRANSMIT_HELPERS.md](RETRANSMIT_HELPERS.md). [Evidence index](retransmit-scans-results.json), [annotation patch](retransmit-scans-annotations.patch), [caller replay](verify_retransmit_scan_callers.py).

`igmpHostGetRetransmitStatus` and `mldNodeGetRetransmitStatus` each pass **38/38 independent WP goals**, **21 Valid combined body properties**, **35 Valid caller requirements**, **four Valid requirements on the group-helper call**, and **11 Valid controls**. Both are registered as proved. The two helper bodies are independently rechecked at **10/10 goals each**; these repeated helper goals are not counted as new functions. From validates one result-dependency clause per scan and per helper (four total).

The exact result is TRUE iff an active group has a nonzero retransmission counter, ALLOW count or BLOCK count. The scans cover the configured four IGMP rows and eight MLD rows. Every state representation and unsigned counter/count remains allowed. They read no source-array elements and require no capacity bound on those counts. The table states are initialized; active entries require initialized retransmission counters; ALLOW and BLOCK initialization follows the helper's short-circuit conditions. Inactive and skipped fields may remain unwritten. No storage is modified and no separation is required.

Each loop has bounds, FALSE status before selection, a scanned-prefix exclusion invariant, a frame and a decreasing variant. The independently proved helper contract establishes each call's effects and result. Actual-body Eva contexts confirm the helper requirements and exercise arbitrary row data, all inactive rows with unwritten counters, last-row retransmission, first-row ALLOW/BLOCK, and the final all-zero active case. Unrelated addresses remain unwritten.

Eva leaves 15 quantified conditional-initialization requirements per wrapper unresolved. The focused saved-state replay closes **30/30 supplemental goals**, bringing all 70 caller requirements to Valid. It selects caller requirements and assertions; harness termination is not claimed. Production termination is part of the independent proofs. All 22 controls are Valid in Eva. No unresolved helper contract or required call condition is used as an accepted assumption.

Zero multicast-source capacity is checked separately using both actual scan and helper bodies. Each scan/helper pair passes 42/42 goals (84 total). Those contracts reduce the condition to a nonzero retransmission counter in an active row. Temporary analysis views remove only unrelated ACSL comments and an unused generated interface unit; target/helper specifications and executable C are preserved. Exact goal counts and commands are in the evidence record.

Native preprocessing equals the saved pre-annotation sources for enabled and zero-capacity profiles, token checks preserve the analysis views, and accepted runs retain stable input hashes. No executable C changed. The 29 policy tests and nine feature tests pass. The profile is x86_64 with IGMP/MLD enabled; other table capacities, machine/feature profiles and generic unsupported WP guards are excluded. Earlier function proofs remain historical, source-bound evidence.

Replay from the CycloneTCP root:

```sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/retransmit-scans-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_retransmit_scan_callers.py --run FRESH --out FRESH_CALLERS
```

Exact helper, dependency and disabled-profile commands are indexed above.
