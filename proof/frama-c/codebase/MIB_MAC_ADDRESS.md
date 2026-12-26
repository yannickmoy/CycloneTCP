# MIB MAC and physical-address serialization

[Evidence](mib-mac-address-results.json), [proof-tooling patch](mib-mac-address-proof.patch).

The four general functions remain **unproved**. This investigation establishes their early-error branches under the recorded Typed model, preserves their production C and general contracts, and adds replayable checks.

| Function | General independent baseline | Specialized early-error WP |
|---|---:|---:|
| mibEncodeMacAddr | 6/16 | 95/95 |
| mibDecodeMacAddr | 120-second timeout; no final report | 93/93 |
| mibEncodePhysAddr | 2/10 | 82/82 |
| mibDecodePhysAddr | 6/21 | 81/81 |

The **351 specialized obligations** include runtime and initialization checks. Encoding is specialized to rejection of its first sub-identifier; decoding is specialized to an exhausted input cursor. The exact error code, termination and no-write frame are proved in generated annotation views with actual OID helper bodies inlined. The MAC encoder requires only its first source byte initialized; the physical-address encoder can reject its length prefix with a NULL source. Both decoders permit NULL input/output storage on the empty path. Cursors may be read-only. Rejected size_t wrapping arithmetic is retained; write-admitting wrap is not claimed safe.

These are restricted-domain results, not replacements for the general contracts. Typed union warnings remain visible, including syntactically present accesses on paths excluded by the early-error preconditions. Active serialization and general union/alias correctness remain open. No model or executable code was changed. Token checks and full native preprocessing agree for both wrapper and helper views.

The direct MAC proofs became tractable with intact loops and checked first-iteration invariants. The encoder uses an annotation-only ghost snapshot and accumulator bounds. Two remaining bit obligations are discharged by complete ranges0..1and0..255, including the out-of-range branches; all generated children are audited. Increasing resources was unnecessary. Failed parser, unfolding, ghost-only, bounds-only and mask-option attempts are retained.

Four early-error caller checks validate all39 call preconditions, ten genuine assertions and four assigns-nothing clauses. They reject four false success assertions. Separate independent checks also reject four deliberately false success postconditions. A previous symbolic equal-length caller retained an Unknown precondition; the final caller explicitly covers arbitrary cursors with zero length and SIZE_MAX equality. No claim is made that this finite caller covers the entire independently specified domain.

ASan/UBSan pass **8,122,375 general-behavior calls** against an arithmetic oracle. The cases include exhaustive first-byte pairs, capacities and offsets, successful and truncated encodings, full byte frames, overlapping input/output buffers, partial initialization on early rejection, and unused NULL/read-only arguments. The oracle observes current bytes after overlap writes, rather than assuming an unchanged source. Native testing does not close the general proof gaps.

Four strict native caller checks, frozen-input checks,31 policy tests and15 feature tests pass. No general target is registered as reviewed.

Replay from CycloneTCP with a compatible MIB/OID profile (the recorded profile is `proof/frama-c/codebase/out-mib-oid-decode-closure`):

~~~sh
python3 proof/frama-c/codebase/verify_mib_mac_address_early.py --run PROFILE --out FRESH_EARLY
python3 proof/frama-c/codebase/verify_mib_mac_address_early_context.py --run PROFILE --proof-run FRESH_EARLY --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_mib_mac_address_native.py --run PROFILE --out FRESH_NATIVE
~~~

The first command reports the specialized WP results; the general-function acceptance flag stays false. Exact negative/type-check commands and diagnostic drivers are included in the evidence.
