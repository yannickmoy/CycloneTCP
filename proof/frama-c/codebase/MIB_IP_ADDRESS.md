# MIB IPv4 and IPv6 address serialization

[Evidence](mib-ip-address-results.json), [proof-tooling patch](mib-ip-address-proof.patch).

All four general functions remain **unproved**. This investigation adds scoped error-path proofs and replay tools; production C and general contracts are unchanged.

| Function | General independent baseline | Specialized independent WP |
|---|---:|---:|
| mibEncodeIpv4Addr | 5/17 | 92/95 |
| mibDecodeIpv4Addr | 120-second timeout; no final report | 95/95 |
| mibEncodeIpv6Addr | 6/16 | 95/95 |
| mibDecodeIpv6Addr | 120-second timeout; no final report | 93/93 |

IPv4 encoding is specialized to capacity equal to initial position, with that position at most `SIZE_MAX-2`, for every uint32 input value. Its three remaining runtime goals concern initialization, readable memory and pointer validity after viewing the scalar parameter as bytes. Printed Typed VCs lose that pointer relationship. No initialization assumption or executable rewrite is used to hide the gap. Region aborts in an unsupported string-logic region.

IPv6 encoding is specialized to rejection of its first sub-identifier and requires only its first source byte initialized, including rejecting wraparound values. Both decoders are specialized to an initially exhausted input. Unused NULL input/output and read-only cursor cases remain admissible. Actual OID helper bodies are inlined; checked loop bounds, ghost snapshots and complete small-range tactics establish the scoped arithmetic. Every successful saved tactic branch is audited. Three failed IPv4 scripts remain explicitly open.

The maintained **combined Eva/WP caller replay passes 92/92 supplemental goals**. Its selected statuses are **195 Valid, 134 Dead and four deliberately false assertions Invalid or unreachable**; no other selected property remains Unknown or Partially proven. Twelve genuine assertions, 49 caller/builtin precondition rows and four no-write clauses validate. This covers the stated early-error contexts, including arbitrary uint32 IPv4 values and selected constant cursors, and does not replace the missing independent proof. Typed byte/word/union warnings remain recorded.

Four separately false success postconditions remain unproved. Four strict native caller checks pass; the same caller C is used in the raw and combined replays. Native preprocessing and executable tokens of the specialized wrapper/helper views match production. The 31 policy and 15 feature tests pass; current versions of all six tools match the pinned profile.

**12,419,083 ASan/UBSan calls** pass an arithmetic OID oracle with complete byte frames. Tests cover exhaustive initial byte pairs, capacities and offsets, valid/truncated encodings, input/output overlap, cursor/address overlap, read-only errors and partial IPv6 initialization. The oracle snapshots the IPv4 value at entry and reads current bytes for IPv6 and decoding, preserving their different alias behavior. Native rejecting-wrap cases outside the narrower IPv4 specialization do not extend that theorem.

Replay from CycloneTCP using `PROFILE=proof/frama-c/codebase/out-mib-oid-decode-closure` and fresh output directories:

~~~sh
python3 proof/frama-c/codebase/verify_mib_ip_address_early.py --run PROFILE --out FRESH_PROOF
python3 proof/frama-c/codebase/verify_mib_ip_address_early_context.py --run PROFILE --proof-run FRESH_PROOF --out FRESH_EVA
python3 proof/frama-c/codebase/verify_mib_ip_address_combined.py --run PROFILE --proof-run FRESH_PROOF --out FRESH_COMBINED
python3 proof/frama-c/codebase/verify_mib_ip_address_native.py --run PROFILE --out FRESH_NATIVE
~~~

The first command exits nonzero because the IPv4 encoder remains 92/95. Exact commands, tool versions, frozen source/configuration hashes, setup failures and negative controls are retained. Earlier runs with incomplete configuration manifests are preserved; the maintained proof and caller results cited here use the explicit pinned inputs.
