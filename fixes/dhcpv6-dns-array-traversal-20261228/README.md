# DHCPv6 DNS address traversal — applied

The public `Dhcpv6DnsServersOption` declares `Ipv6Addr address[1]`. A larger packet allocation does not turn that member into a portable larger C array. `dhcpv6ClientParseReply` indexed member 1 and later; `dhcpv6DumpDnsServersOption` advanced a pointer beyond the declared member. This is the same source-level defect as the repaired ORO traversal.

Both consumers now copy each 16-byte address from the actual flexible `option->value` byte payload into an aligned local `Ipv6Addr`. The client then assigns that temporary to its configured DNS slot; the debug function passes it to the real formatter. Public types, layout, minimum-length checks, number/capacity limits, truncation of a residual partial address in the client, output order, and callback order remain unchanged. A temporary avoids introducing a memcpy overlap requirement between the packet and destination interface storage. The next address remains a later live read, so this is not an arbitrary logging-callback lifetime guarantee.

`original/` is the immediate dirty pre-edit snapshot. Its debug source already contains the earlier ORO repair from [the runtime-boundary batch](../dhcp-runtime-boundaries-20261228/README.md). Apply the two patches in that order. The earlier batch's post-edit hashes are historical; this layered change intentionally advances the debug source hash.

## Regression evidence

Run:

```sh
python3 /home/moy/framac_by_llm_project/CycloneTCP/fixes/dhcpv6-dns-array-traversal-20261228/run_regression.py --out /absolute/fresh/output
```

`evidence/dns-array-repairs-02/` preserves exact generated code, argv, logs, status and 145 before/after source/header/config hashes for each variant, unchanged. Both strict sanitizer builds pass. Fixed client, guarded and dump modes pass; original guarded/dump modes pass. The original source-exact client DNS block fails UBSan `index 1 out of bounds for type Ipv6Addr[1]`; fixed fills all three slots with the expected bytes. The dump test checks literal `2001:db8::1`, `::1`, `ff02::1` output using the actual `ipv6AddrToString`, endian and no-RTOS bodies. Original dump's passing native test does not disprove its source-level array-object issue; that pointer form was not diagnosed by this sanitizer.

The client fixture executes the exact automatic-DNS block with the actual getter, not the entire Reply handler. It covers manual-DNS unused pointers, missing option, too-short option, a one-address-plus-residual-byte option, and three addresses. Earlier Reply guards, callbacks, address state and network operations are not claimed covered. There are no fabricated successful backends.

The first test preparation mistakenly extracted an earlier identically named comment outside `dhcpv6ClientParseReply`, so strict compilation failed before runtime. Its source/logs and exact old generator are preserved. The fresh correction anchors extraction to the complete named function before selecting the block. No production change was needed for that harness correction.

Whole-source strict syntax still reports the two pre-existing size_t-format errors in each affected TU. Those original/fixed failures are preserved in `evidence/dns-array-syntax-01`, not suppressed or counted as build success. Its before/after manifest checks the same declared 145 inputs; it is not represented as a new exhaustive whole-TU dependency capture. The successful direct/block regression did capture its compiler-reported dependencies before execution.

No new proof certificate, arbitrary alias/callback theorem, ordinary remote reachability claim, installed model change or commit. `result.json` and `manifest.json` register the applied native-tested change and remaining limits.
