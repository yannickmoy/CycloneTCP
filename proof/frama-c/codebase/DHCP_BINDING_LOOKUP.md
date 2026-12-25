# DHCP binding lookup by IPv4 address

[Evidence](dhcp-binding-lookup-results.json), [annotation patch](dhcp-binding-lookup-annotations.patch), [caller replay](verify_dhcp_binding_lookup_context.py), [dependency replay](verify_dhcp_binding_lookup_dependencies.py), [native comparison](verify_dhcp_binding_lookup_native.py).

`dhcpServerFindBindingByIpAddr` passes **27/27 independent WP goals** and is registered as proved. It returns the first table entry whose state is not NONE and whose IPv4 address equals the argument, or NULL exactly when no such entry exists. Non-NULL results point to readable binding storage with state and address initialized. The scan terminates and writes no memory. No callee is involved.

The contract requires readable server storage, initialized states, and initialized addresses only for entries whose state is nonzero. Unused addresses and unrelated MAC, timestamp, network-parent and callback fields may remain unwritten. It retains all uint32 addresses and all uint32 state representations, including DECLINED and unnamed nonzero states; it does not restrict states to RESERVED or COMMITTED. No uniqueness or input/output separation assumption is added. Two invariants track the index and absence of an earlier match; a precise local frame and remaining-count variant prove the loop.

The complete caller replay passes **25/25 supplemental goals and all 61 selected properties**. All **13 controls** validate, with 6 proved directly by Eva and 7 closed by WP. Ordinary merged caller requirements left Unknown are included in this replay. The single From property validates. Controls cover an entirely unused table with addresses unwritten, a last-slot match, first duplicate precedence, arbitrary state/address values, unnamed states, a distinct-address miss, preservation of fields and unused storage, and the harness initialization loop. The configured table has sixteen entries.

Native GCC/UBSan checks execute **2,304 actual calls**, with **1,056 hits and 1,248 misses**, against a reverse-order first-match oracle. They vary six address patterns, six states, every table position, duplicate placement and mismatches, and compare the entire context representation before/after. This is finite corroboration; universal coverage comes from the independent contract proof.

An optional first harness assertion inspected a MAC union member and triggered a Typed-model unsoundness warning despite green goals. A whole-union initialization assertion retained that warning. Both attempts are diagnostic evidence only. The final harness leaves the MAC storage unwritten but omits that unnecessary inspection, and the accepted replay has no union warning. No production RTE check or source requirement was removed. The production function never accesses the MAC union, and its independent no-write proof is unchanged. All intermediate solver failures remain indexed in the evidence.

Native caller type checks, production preprocessing equivalence, unchanged-input checks, 29 policy tests and nine feature tests pass. No executable C or installed model changed. The result is bound to the recorded x86_64, IPv4/DHCP-server-enabled profile and table capacity. Generic unsupported WP alignment/function-call guard classes remain visible; the function has no indirect calls, selected caller properties all validate, and no Dead/unreachable property is accepted as positive evidence. Unrelated generated interface contract-merge warnings are retained; they do not supply a callee to this lookup.

Replay from the CycloneTCP root into fresh directories:

```sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/dhcp-binding-lookup-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_dhcp_binding_lookup_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_dhcp_binding_lookup_dependencies.py --run FRESH --out FRESH_DEPENDENCIES
python3 proof/frama-c/codebase/verify_dhcp_binding_lookup_native_context.py --run FRESH --out FRESH_NATIVE_CONTEXT
python3 proof/frama-c/codebase/verify_dhcp_binding_lookup_native.py --run FRESH --out FRESH_NATIVE
```
