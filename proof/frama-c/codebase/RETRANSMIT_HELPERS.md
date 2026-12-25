# IGMP and MLD retransmission predicates

Follow-up to [IGMP_SELECTORS.md](IGMP_SELECTORS.md). [Evidence index](retransmit-helpers-results.json), [annotation patch](retransmit-helpers-annotations.patch).

`igmpHostGetGroupRetransmitStatus` and `mldNodeGetGroupRetransmitStatus` each pass **10/10 independent WP goals**, **11 Valid combined body properties**, **20 Valid caller requirements**, **one Valid From clause**, and **11 Valid controls**. Both are registered as proved.

The result is exactly TRUE when the group retransmission counter, ALLOW count or BLOCK count is nonzero, and FALSE otherwise. Each function reads the latter counts only when the earlier values are zero. The contracts therefore require initialization of ALLOW only if retransmitCount is zero, and BLOCK only if both preceding values are zero. All unsigned values are retained, including counts beyond array capacity: these functions read counts but never source-array elements. They neither validate the group state/address nor modify storage.

Contexts exercise arbitrary initialized counters/counts, then positive retransmit with both later counts unwritten, positive ALLOW with BLOCK unwritten, positive BLOCK, and all-zero values. Unrelated group state, address and source arrays remain unwritten. Every control and caller requirement is Valid using the actual bodies; there are no production callees or assumed effects. Standard nondeterministic interval built-ins supply harness inputs.

When multicast source capacity is zero, each function reads only the group retransmission counter. Each zero-capacity branch passes **6/6 independent goals**, separately from the enabled totals. These runs use temporary analysis views that preserve all executable C and the target contract but remove unrelated ACSL comments and an unused generated interface unit. Token and native preprocessing equality are checked. The public header and definition use matching guarded contracts; no production implementation is changed.

Native preprocessing equals the saved pre-annotation sources for enabled and zero-capacity profiles; accepted runs retain stable input hashes. The main profile is x86_64 with IGMP/MLD enabled and positive source capacity. Other machine/feature profiles and generic unsupported WP guards are excluded. Existing historical proofs are not recertified. The calling group-table scans are the next investigation.

Replay the enabled batch from the CycloneTCP root:

```sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/retransmit-helpers-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
```

Exact dependency and disabled-profile commands are indexed above.
