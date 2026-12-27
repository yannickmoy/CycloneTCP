# Ethernet VLAN encoding

`ethEncodeVlanTag` remains unreviewed. A first-chunk headroom candidate passes **86/94** independent goals; adding exact encoded-word postconditions gives **86/96**. The production files are unchanged. The automatic baseline timed out.

The candidate requires four writable bytes immediately before the input offset in the first chunk, readable initialized lookup fields and separation of the offset from those fields and the destination. Initial destination bytes and unused metadata need not be initialized. The destination itself may overlap descriptor metadata: lookup completes before stores. This is an explicit first-chunk scope, not a general multipart specification.

Two shift identities, two pointer-value checks, two packed writes and two frame obligations remain open. Although 43/47 scheduled runtime checks pass, the signed-overflow checks depend on the unproved shift identities. Checked range splitting proves all128 concrete nonnegative priority cases and its upper branch, but leaves the lower branch open. No arithmetic closure is claimed. The exact-value candidate has two further open postconditions.

The **short-offset scope passes78/78**, including all47scheduled runtime checks. Offsets0..3 permit a null buffer and read-only offset, and return `ERROR_INVALID_PARAMETER` without writes. The full short caller passes4/4 and validates12preconditions, one dependency and four genuine assertions. Both first-chunk target-only replays pass6/7, with the helper's void-pointer return check Unknown;90callerpreconditions, four dependencies and eight genuine assertions validate in each. Full first-chunk caller WP was not attempted.

**852,019 actual encoder calls pass ASan/UBSan** against an independent byte oracle, including signed priority/DEI pairs, uint16 samples, maximum chunk length, read-only short offsets, partially initialized fixtures and destination/descriptor overlaps. Multipart fixtures are supplemental native evidence outside the formal scope. Two invalid-headroom probes fail sanitizers as expected; they are outside the candidate contract.

The actual lookup and byte-swap bodies are retained and inlined. Lookup invariants are call-specific, and helper contracts are omitted only in candidate views. Thirteen strict callers, source/body audits, four false posts, removed short-scope and false-invariant controls,31policy tests and15feature tests complete the recorded checks. A negative-variant control was inconclusive: its two obligations are vacuous because the loop exits on its first iteration. Its original failed control script and logs are preserved. WP's skipped alignment notices remain limitations.

[Evidence](ethernet-vlan-encode-results.json); full candidate views: [first chunk](ethernet-vlan-encode-first-chunk-proof.patch), [exact words](ethernet-vlan-encode-first-chunk-values-proof.patch), [short offset](ethernet-vlan-encode-short-proof.patch).

~~~sh
python3 proof/frama-c/codebase/verify_ethernet_vlan_encode.py --run proof/frama-c/codebase/out-ethernet-vlan-encode-baseline --mode first-chunk --out FRESH_FIRST
python3 proof/frama-c/codebase/verify_ethernet_vlan_encode.py --run proof/frama-c/codebase/out-ethernet-vlan-encode-baseline --mode short --context full --out FRESH_SHORT
python3 proof/frama-c/codebase/verify_ethernet_vlan_encode_native.py --run proof/frama-c/codebase/out-ethernet-vlan-encode-baseline --out FRESH_NATIVE
~~~
