# Multicast group and source lookup

The group and source lookup wrappers close **35/35 and 36/36 goals**, including eight and nine runtime checks, under the address-comparison contract. They prove termination, no writes, and result membership/index bounds. General callee closure remains open: ipCompAddr is **31/35**, with four IPv6-to-byte memcmp validity/initialization obligations. Typed union and incompatible-pointer-cast warnings remain.

Both IPv4 and IPv6 are enabled. The proof explicitly selects four multicast group slots and inherits four active source-filter slots from the pinned profile. It permits every size_t address length and source counts 0–4. Only compared payloads need initialize, guarded by matching address lengths; unrelated metadata may remain unwritten. Empty source lists accept a NULL query. No blanket separation is imposed.

The ordinary Eva caller has 259 Valid, 20 Unknown and one deliberate false assertion; group dependencies validate but source-prefix dependencies remain Unknown. Separate call sites for all five source counts validate **both dependency clauses**, with 297 Valid, 24 Unknown and one deliberate false assertion. These reports retain caller initialization uncertainties. Full combined attempts: general-first: wall timeout with no completed report; partitioned-first: wall timeout with no completed report. They do not establish caller closure.

**1,048,581 native calls** pass ASan/UBSan: 524,291 source and 524,290 group lookups, including 131,072 query-alias cases. Tests check exact earliest matches, duplicates, full object frames, both IP versions, full-width invalid lengths, readonly queries and partially initialized empty/zero-address inputs. All original bodies and actual libc memcmp remain. These finite checks do not replace the missing proof.

Three strict callers, two rejected false posts, parsed-body/token/preprocessing audits, stable hashes, pinned tools and 31 policy/15 feature tests pass. Production sources, installed models, policy and target registry are unchanged. The 44/58 Qed baseline is diagnostic. An older 35/35 ipCompAddr result used the already excluded Bytes model and is not reused here.

[Evidence](multicast-lookup-results.json); [candidate and replay patch](multicast-lookup-proof.patch).

Replay from CycloneTCP into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_multicast_lookup.py --run proof/frama-c/codebase/out-net-mac-third --scope general --out FRESH_PROOF
python3 proof/frama-c/codebase/verify_multicast_lookup_context.py --proof-run FRESH_PROOF --out FRESH_PARTITIONED
python3 proof/frama-c/codebase/verify_multicast_lookup_native.py --run proof/frama-c/codebase/out-net-mac-third --out FRESH_NATIVE
~~~
