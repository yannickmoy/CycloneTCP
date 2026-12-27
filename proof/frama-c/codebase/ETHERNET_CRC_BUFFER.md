# Multipart Ethernet CRC

`ethCalcCrcEx` remains **unreviewed**: the general independent proof passes **79/83 goals**, including **37/38 runtime checks**. Pointer conversion and byte-range initialization/readability obligations remain open. Production files and installed models are unchanged.

The candidate covers the actual default bitwise implementation, all size_t offsets/request lengths and uint32 descriptor counts, with conditional readable/initialized metadata and full positive-chunk payloads. It proves runtime safety/termination only to the extent of the recorded obligations, plus exact empty results; it is not a universal CRC-equivalence theorem. No separation requirement is added.

A target-only caller replay at Eva slevel200 passes12/12 with125Valid properties, one unknown general dependency clause and one deliberate false assertion. All45call preconditions and eight genuine caller assertions validate. The original slevel60 replay remains16/17. A separate four-descriptor dependency diagnostic passes12/12 with132Valid properties, both dependency clauses valid and all50call preconditions valid. That bounded diagnostic does not establish general dependencies.

The **no-data scope** independently passes88/88, including38runtime checks: zero length, zero descriptors, or offset at/beyond every descriptor prefix sum. It terminates, returns0 and writes nothing. Payload addresses need not be initialized. Its mixed caller retains two unknown prefix preconditions; the empty caller validates all10preconditions. The narrower **empty scope** passes78/78 with all38runtime checks. Checked false assertions exclude the original payload path, which remains in the source. Full caller WP aborts on the flexible descriptor array; all reported combined successes are target-only.

**1,220,898 actual calls** pass ASan/UBSan against an independent arithmetic oracle, with multipart layouts, maximum chunk length, size_t endpoints, read-only and partial objects, payload/descriptor aliases and131072skipped-data cases. Thirteen strict caller compilations, four rejected false postconditions, a rejected incorrect loop variant, source/preprocessing audits and31policy/15feature tests complete the controls. Historical failures and unchanged-input manifests remain archived.

[Evidence](ethernet-crc-buffer-results.json); candidate patches: [general](ethernet-crc-buffer-general-proof.patch), [no data](ethernet-crc-buffer-no-data-proof.patch), [empty](ethernet-crc-buffer-empty-proof.patch).

Replay from CycloneTCP using fresh output directories:

~~~sh
python3 proof/frama-c/codebase/verify_ethernet_crc_buffer.py --run proof/frama-c/codebase/out-ethernet-crc-buffer-baseline --mode general --context target --out FRESH_GENERAL
python3 proof/frama-c/codebase/verify_ethernet_crc_buffer.py --run proof/frama-c/codebase/out-ethernet-crc-buffer-baseline --mode no-data --context target --out FRESH_NO_DATA
python3 proof/frama-c/codebase/verify_ethernet_crc_buffer_native.py --run proof/frama-c/codebase/out-ethernet-crc-buffer-baseline --out FRESH_NATIVE
python3 proof/frama-c/codebase/verify_ethernet_crc_buffer_dependencies.py --parent FRESH_GENERAL --out FRESH_FOUR_DESCRIPTOR
~~~

The precision-only slevel200 command generator and exact commands are archived under out-ethernet-crc-buffer-next/diagnostic-drivers and general-context-slevel200.
