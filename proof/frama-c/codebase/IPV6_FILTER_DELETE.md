# IPv6 filter deletion: proof remains open

[Evidence index](ipv6-delete-results.json), [annotation patch](ipv6-delete-annotations.patch), [copy-model review](COPY_MODEL_REVIEW.md).

`ipv6DeleteMulticastFilterEntry` remains unproved and is explicitly `reviewed: false` in the target registry. The warning-free primary attempt passes **2/4 independent goals**; address initialization and all-zero byte contents remain open. No completed proof is claimed.

The revised candidate contract requires valid entry storage, allows the old address and every unrelated field to be unwritten, and gives an address-only frame with exact zero bytes and initialization. The actual `IPV6_UNSPECIFIED_ADDR` definition from `ipv6/ipv6.c` is linked. Its old caller-supplied initialization and broad separation requirements are removed; the initializer is part of the proof input. No executable C changed.

The first attempt exposed Hoare-model union warnings for five other address constants initialized by that unit. Explicit byte storage for all six named constants removes those warnings but leaves both postconditions unresolved. The printed goals show the aggregate-copy operation. A checked finite-byte case-split attempt reaches its 120-second wall limit; incomplete schedules are not accepted. Region aborts with `Attempt to load int without region` in an existing libc logic term.

Review of the installed Bytes aggregate-copy definition found a discrepancy reproduced by direct evaluation and native C controls. That model limitation blocks acceptance of copy-dependent proof results even if a future solver run reports success. The installed model remains unchanged; see the linked review for scope and replay.

Eva validates the dependency clause, both caller requirements and **eight of nine controls**. The contexts cover a wholly unwritten entry and arbitrary address bytes/reference count, checking zeroing, initialization and preservation of unrelated storage. Reference-count preservation remains Unknown. The combined run reports six Valid body properties; a supplemental attempt has four of five goals and 38 of 39 properties Valid. These WP-containing results are retained as diagnostics, not accepted copy-model certificates.

Native preprocessing matches the saved pre-annotation source, and the actual constant unit passes native syntax checking. Input freezes are retained for completed runs. The 29 policy tests and nine feature tests pass. Other configurations remain outside this investigation.

Replay the primary diagnostic:

```sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/ipv6-delete-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
```

It is expected to report the unresolved obligations. Exact alternate-model, context and dependency commands are indexed above.
