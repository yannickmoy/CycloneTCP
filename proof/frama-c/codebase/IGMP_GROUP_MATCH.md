# IGMP group matching

Follow-up to [IGMP_PORT_MAPS.md](IGMP_PORT_MAPS.md). [Evidence index](igmp-match-results.json), [annotation and registry patch](igmp-match-annotations.patch).

`igmpHostMatchGroup` is registered as `proved`: **8/8 independent goals**, **9 Valid context properties**, **15 Valid caller requirements**, **1 Valid From clause**, and **8 Valid controls**.

The contract proves the exact Boolean result: nonmembers never match; other states match a wildcard address or an equal stored address. Every enum representation and IPv4 address bit pattern in the selected ABI is retained. The group must be readable and its state initialized. Its stored address need be initialized only when the state is nonmember-excluding and the requested address is not the wildcard. The function changes no storage and has no callees.

The five-call context covers nonmember and wildcard cases with unwritten stored addresses, arbitrary states and addresses, explicit equal/different addresses, and untouched flag/timer storage. All eight controls are Valid. These cases supplement the independent contract; they do not enumerate every heap. No null input case is promised because the implementation reads the state directly.

Native preprocessing equals the saved pre-annotation source, input hashes stayed frozen, and no executable C changed. Other configurations, asynchronous mutation and generic unsupported WP alignment/function-pointer checks remain outside this checkpoint. The router-port shift defect documented in the preceding checkpoint remains unresolved.

Replay from the CycloneTCP root with `python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/igmp-match-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp`. Exact dependency commands and hashes are indexed above.
