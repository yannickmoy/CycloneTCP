# Multipart IP checksum

`ipCalcChecksumEx` remains unreviewed. The general modular proof passes **84/89 goals**, including33/34runtime checks. Pointer conversion, payload-range readability/initialization and two flat-helper preconditions remain open. The candidate conservatively requires full positive-chunk payloads to be readable and initialized; the existing requested-slice contract is unchanged.

The **no-data scope passes94/94**, including34runtime checks. Zero length, zero descriptors, or an offset beyond every descriptor prefix sum yields `0xffff`, no writes and termination. Payload pointers, sizes and maximum-count metadata need not be initialized. The narrower **empty scope passes73/73**. Both retain the original payload branch and prove a checked assertion that excludes it.

Inlining the actual flat checksum yields **145/162**, with byte/word validity and initialization gaps. This view removes helper-only entry-state hints that become misinterpreted on inlining and uses local invariants. It retains all executable loads, omits only the helper function contracts, and enables no byte/word ghost proofs. WP skips alignment guards; Eva still reports unknown alignment checks. These are not completed safety proofs.

The general target-only combined replay passes9/9, but two checksum assertions and the general dependency clause remain unknown. The no-data replay passes12/12 with both dependencies valid but two caller prefix preconditions unknown. Empty and no-data/empty target replays pass6/6 and25/25, with all6/10respective caller preconditions and one dependency each valid. Full caller WP aborts on the flexible descriptor array. The final inlined replay passes28/31; its three alignment checks remain open, together with two caller checksum assertions and the general dependency clause.

**1,220,898 actual multipart calls** and **262,144 direct helper calls** pass ASan/UBSan against an independent arithmetic oracle. Coverage includes all two-byte patterns, multipart boundaries, offsets, maximum chunk length, read-only and partial objects, descriptor/payload aliases and four pointer alignments. Native tests do not establish equivalence for totals above4GiB: the32-bit position can wrap, although descriptor count still bounds termination.

Eight strict callers, four rejected false postconditions, an incorrect-variant control, source audits and31policy/15feature tests complete the controls. Production files and installed models are unchanged. The baseline uses the previously selected Bytes model and is not accepted; these new independent runs use Typed.

[Evidence](ip-checksum-buffer-results.json); candidates: [general](ip-checksum-buffer-general-proof.patch), [no data](ip-checksum-buffer-no-data-proof.patch), [empty](ip-checksum-buffer-empty-proof.patch), [actual helper](ip-checksum-buffer-inlined-proof.patch).

~~~sh
python3 proof/frama-c/codebase/verify_ip_checksum_buffer.py --run proof/frama-c/codebase/out-ip-checksum-buffer-baseline --mode general --context target --out FRESH_GENERAL
python3 proof/frama-c/codebase/verify_ip_checksum_buffer.py --run proof/frama-c/codebase/out-ip-checksum-buffer-baseline --mode no-data --context target --out FRESH_NO_DATA
python3 proof/frama-c/codebase/verify_ip_checksum_buffer_inlined.py --run proof/frama-c/codebase/out-ip-checksum-buffer-baseline --helper inlined --context target --out FRESH_ACTUAL
python3 proof/frama-c/codebase/verify_ip_checksum_buffer_native.py --run proof/frama-c/codebase/out-ip-checksum-buffer-baseline --out FRESH_NATIVE
~~~
