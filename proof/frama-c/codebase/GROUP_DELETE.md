# IGMP and MLD group deletion

Follow-up to [MLD_SOURCE_LOOKUP.md](MLD_SOURCE_LOOKUP.md). [Evidence index](group-delete-results.json), [annotation patch](group-delete-annotations.patch).

`igmpHostDeleteGroup` and `mldNodeDeleteGroup` each pass **4/4 independent WP goals**, **six Valid combined body properties**, **two Valid caller requirements**, **one Valid From clause**, and **eight Valid controls**. Both are registered as proved in the existing logging profile.

Each clears the group's state to the inactive enum value and establishes its initialization. The contract requires valid group storage; neither the prior state nor any metadata needs initialization. Only the state field may change. Contexts start with an entirely unwritten group, then exercise every prior state representation. Controls establish the inactive state and keep the address, retransmission counter, flag, timer interval and filter count unwritten. There are no callees in this preprocessed profile and no separation or external-effect assumption.

The scope is deliberately explicit: `IGMP_TRACE_LEVEL` / `MLD_TRACE_LEVEL` is undefined in the existing native/proof configurations, so `TRACE_DEBUG` omits its arguments. The proof does not read or format the address. No logging define or executable code is changed to obtain this result. The guarded header/definition contracts apply only to that undefined-macro profile. Other trace configurations retain an unreviewed contract with no termination or bounded-write guarantee. Checking whether the subsystem macro is defined avoids header/include-order ambiguity with the later definition of `TRACE_LEVEL_DEBUG`.

A separate debug-level-5 parse/native control confirms that the address-formatting call remains in the C body and that both declarations and definitions select the unreviewed logging contract. Native preprocessing still matches the original source in that profile. This is a scope/compilation check, not a proof of the logging path. Explicitly defined quieter logging levels are also outside this narrow guarded contract.

Native preprocessing equals the saved pre-annotation sources and accepted runs retain stable input hashes. No executable C changed. The profile uses x86_64 with IGMP/MLD enabled; other machine/feature/logging configurations and generic unsupported WP guards are excluded. The MLD lookup caller-model gap remains open, and historical proofs are not recertified by this batch.

Replay from the CycloneTCP root:

```sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/group-delete-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
```

Exact dependency and trace-scope commands are indexed above.
