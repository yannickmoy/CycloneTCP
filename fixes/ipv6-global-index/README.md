# IPv6 global-address index wrap — applied

`ipv6SetGlobalAddr`, `ipv6GetGlobalAddr` and `ipv6GetGlobalAddrState` previously added one to a uint_t index before validating the global slot. `UINT_MAX + 1` wrapped to zero, exposing or overwriting the link-local slot as a global address. They now test `index < IPV6_ADDR_LIST_SIZE - 1` before addition. The configuration already requires at least two slots.

NULL parameter precedence is unchanged. An invalid getter index still returns `ERROR_OUT_OF_RANGE` and the unspecified address; an invalid state query returns `IPV6_ADDR_STATE_INVALID`. The setter returns `ERROR_OUT_OF_RANGE` before locking or reading either pointed object. Ordinary indices still map to slots 1..N-1, and both DAD-enabled tentative and DAD-disabled preferred setter paths retain actual helper behavior.

`original/` independently archives the immediate current C/H originals. `implementation.patch` includes the guards, implementation ACSL domain/frame/error-branch updates, and matching public documentation. The header uses the project's existing detailed-contract import convention because NetInterface is incomplete at those declarations. The setter's old unconditional generic header candidate is replaced by that same convention; no competing wrapped declaration contract remains. State contracts no longer cast a wrapped `index+1`. Getter field/lock requirements apply only to valid indices; its existing conservative output/initialization/separation restrictions remain otherwise. Active setter helper effects remain unresolved. These specifications parsed successfully but have not been independently proved after this repair.

## Validation

```sh
python3 /home/moy/framac_by_llm_project/CycloneTCP/fixes/ipv6-global-index/run_regression.py --out /absolute/fresh/output
```

Both original/fixed strict ASan/UBSan builds pass. Original ordinary mode passes; original `state-wrap`, `get-wrap`, and `set-wrap` fail their expected-invalid assertions. All five fixed modes pass, including invalid-index unused interface/address pointers. Ordinary coverage includes every valid slot, preferred/tentative states, zero returned address for tentative state, the first invalid index, an adjacent invalid index, UINT_MAX-1, and NULL/error precedence. Link-local bytes remain unchanged on valid global writes and rejected UINT_MAX writes.

The extraction retains complete actual target bodies and real `ipv6SetAddr`, `nicGetPhysicalInterface`, `ipv6ChangeAddrState`, solicited-address computation, netLock/netUnlock and no-RTOS clock/mutex bodies. The finite profile has IPv6/NDP enabled, mDNS responder disabled, no NIC driver, and zero parent-interface count. Multicast join/leave are explicitly abort-only excluded backends; they were not reached and provide no success guarantee. This is not a full network, callback or arbitrary-interface theorem. Each variant captures its actual compiler-reported dependencies before/after.

A separate original-profile full-source strict native syntax check and zero-goal Frama-C parse both pass for the repaired ipv6.c. `evidence/ipv6-global-index-parse-01/` records exact commands and its limited C/H/generated-profile capture; it is not a WP proof or full SDK/model freeze. No central baseline/registry changes or commits. The old state lookup evidence expecting wrapped UINT_MAX behavior remains immutable and historical.
