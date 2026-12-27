# Ethernet VLAN decoding

`ethDecodeVlanTag` remains unreviewed at **27/31 independent goals**. Four packed-field validity/initialization checks remain open. Explicit packed-field preconditions did not resolve the byte-pointer conversion in Typed. Production files and models are unchanged.

The **short-frame scope passes22/22**, including all10scheduled runtime checks. Lengths0..3 permit null input/output pointers and return `ERROR_INVALID_LENGTH` without writes. A checked assertion excludes the retained decoding branch.

The general candidate requires only four readable initialized frame bytes for lengths>=4, plus writable outputs; unused tail bytes and initial output values are unrestricted. A separate exact-value candidate passes27/33. It separates outputs from the frame, while permitting both outputs to be the same object. The last write then leaves the protocol value. This narrower candidate is not a general replacement.

All three full caller replays pass4/4. General and separated callers validate18/30preconditions, four target dependency properties each, and8/7genuine assertions. The short caller validates both preconditions, one dependency and two assertions. These finite contexts do not close the independent packed-memory gaps.

**1,638,401 actual decoder calls** and **65,536 standalone byte-swap calls** pass ASan/UBSan against an independent ordered byte oracle. Tests cover all16-bit field samples, four packed-frame alignments, read-only and partial inputs, same/overlapping outputs, size_t endpoints and complete initialized-object frames. In262144overlap fixtures, writing the VLAN ID changes the protocol bytes before their read. These GCC union-layout diagnostics establish the tested write order, not portable alias guarantees or a production defect.

Six strict callers, four rejected false postconditions, parsed-body/source audits and31policy/15feature tests complete the controls. Both original bodies are retained; only helper contracts are omitted in the inlined proof view. The baseline timed out. WP's skipped alignment notices and unrelated contract-merge warnings are retained in the logs.

[Evidence](ethernet-vlan-decode-results.json); candidates: [general](ethernet-vlan-decode-general-proof.patch), [separate frame](ethernet-vlan-decode-separate-frame-proof.patch), [short](ethernet-vlan-decode-short-proof.patch).

~~~sh
python3 proof/frama-c/codebase/verify_ethernet_vlan_decode.py --run proof/frama-c/codebase/out-ethernet-vlan-decode-baseline --mode general --out FRESH_GENERAL
python3 proof/frama-c/codebase/verify_ethernet_vlan_decode.py --run proof/frama-c/codebase/out-ethernet-vlan-decode-baseline --mode short --out FRESH_SHORT
python3 proof/frama-c/codebase/verify_ethernet_vlan_decode_native.py --run proof/frama-c/codebase/out-ethernet-vlan-decode-baseline --out FRESH_NATIVE
~~~
