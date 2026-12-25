# IPv4 subnet-mask, gateway and DNS setters

[Evidence index](ipv4-setters-results.json), [annotation patch](ipv4-setters-annotations.patch), [context replay](verify_ipv4_setters_context.py), [lock replay](verify_ipv4_lock_helpers.py).

`ipv4SetSubnetMaskEx` passes **40/40 independent WP goals**; `ipv4SetDefaultGatewayEx` and `ipv4SetDnsServer` each pass **52/52**, totaling **144/144**. All three are registered as proved. The ordinary combined runs contain **71 Valid body properties** and **51 Valid caller requirements**. Actual `netLock`, `netUnlock`, `osAcquireMutex` and `osReleaseMutex` bodies pass **12/12 closure goals**. The two empty no-RTOS mutex bodies are dependency checks, not new meaningful function successes.

The contracts preserve NULL-interface, out-of-range-index and multicast-address error paths. A non-NULL unreadable/one-past interface is permitted when the function returns before dereferencing it. Successful calls require valid interface storage and an initialized, valid network-context pointer; they change and initialize only the selected field. No previous target initialization or separation is required. Gateway and DNS setters reject multicast addresses, but the implementation accepts both zero and all-ones addresses. The subnet-mask setter accepts every 32-bit mask.

All **38 caller controls** are validated by the complete same-process replay, including arbitrary values, boundary values, every configured slot, unwritten old fields, unrelated metadata preservation and unwritten mutex storage. Return-path/history partitioning preserves the rejected-write initialization facts. Original unpartitioned attempts are retained.

From validates **14 dependency clauses** across the original and supplemental contexts. Gateway and DNS values are both data and control dependencies, recorded explicitly. One gateway clause remains Unknown in the merged arbitrary-address context because the analysis retains the no-store path. A separate context splits all 256 possible first IPv4 octets while keeping the other 24 bits arbitrary; all five gateway From clauses and all **774 caller requirements** pass there. This is separate context-scoped dependency evidence, not a claim that the original Unknown disappeared. The arbitrary stored-value postcondition can remain Unknown in that supplemental Eva run and is proved by independent and original-context WP.

This checkpoint uses the actual no-RTOS backend, x86_64 machine model, IPv4 address-list capacity **1** and DNS-list capacity **2**. It does not certify an arbitrary RTOS implementation or other capacity/machine profiles. Setters' contracts live on their definitions: `ipv4.h` is parsed before the full `NetInterface` definition, so field-based declaration contracts cannot be parsed there. The proof runner links actual source definitions and exports callee interfaces after type completion. Core lock declaration and definition contracts match.

Native preprocessing matches the saved pre-annotation IPv4 and core sources. Accepted runs retain unchanged input hashes. The 29 policy tests and nine feature tests pass. No executable C changed. The unrelated `netStart` callback-type conversion warning and merged duplicate endian declarations do not occur in the selected call chain. Generic unsupported WP guards remain outside this checkpoint. The separately recorded [Bytes aggregate-copy limitation](COPY_MODEL_REVIEW.md) remains open; these setter proofs use Typed scalar stores.

Replay from the CycloneTCP root:

```sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/ipv4-setters-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_ipv4_lock_helpers.py --run FRESH --out FRESH_LOCKS
python3 proof/frama-c/codebase/verify_ipv4_setters_context.py --run FRESH --out FRESH_CONTEXT
```

Exact original dependency and native commands, schedules, hashes and diagnostics are indexed above.
