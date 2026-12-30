# MQTT-SN PINGREQ and CoAP observer input bounds

Applied working-tree repairs, not committed. These records implement the user's direct-fix instruction. No prior formal proof is transferred to the changed bodies; reviewed/accepted/certified remain false pending coordinator review.

## MQTT-SN-PINGREQ-LOG-EXTENT

`mqttSnDumpPingReq` received an explicit payload length but logged its payload with `%s`. A three-byte initialized `abc` allocation without a terminator is a length-valid payload and the actual old DEBUG logger reads past its allocation. The retained original-body ASan report is `run-1/before-ping/stderr.log` (READ of size4).

The logger now uses `%.*s`, caps the precision at `INT_MAX` before converting to `int`, and substitutes the empty string for length0. It therefore neither requires nor scans for a terminator beyond the supplied length. Embedded NUL preserves the original string-display behavior. Payloads larger than `INT_MAX` have their display truncated at that bound; ordinary MQTT-SN packet lengths fit below it. A zero-length NULL message is not passed to `%s`. With DEBUG disabled, the macro still does not evaluate these arguments.

Tests execute the actual selected body with real `fprintf` and original no-RTOS suspend/resume bodies. The old three-byte case fails ASan; the fixed case logs exactly `abc`. Fixed tests also cover zero/NULL, zero/non-NULL, a longer backing string with length3, an embedded NUL, and a first-byte-NUL input with a length above `INT_MAX` to exercise precision conversion. The last case tests safe precision handling/early string termination, not a fully backed huge packet. Separate trace-off original/fixed binaries retain NO_ERROR with NULL and lengths0/SIZE_MAX; this is a distinct compiled profile.

## COAP-OBSERVER-TOKEN-EXTENT

`coapServerCreateObserver` copied an arbitrary `tokenLen` into its fixed eight-byte token array once it found a free slot. It now rejects lengths above `COAP_MAX_TOKEN_LEN`, and rejects a NULL token for nonzero length, **inside the free-slot branch and before clearing or modifying the observer**. If the table has no free slot, token/resource/local-endpoint arguments remain unused as before. The original volatile clock read and scan order remain unchanged. No token truncation or partial observer creation occurs on rejection.

For length0 the copy is omitted, so NULL is safely supported; the observer is still initialized and registered exactly as before. Nonzero valid tokens continue to be copied without modification. Tokens aliasing storage cleared by the function retain the old ordering; this change does not establish a general alias guarantee.

`coap_message.c` already rejects received token lengths above8. Oversized/nonzero-NULL direct calls are therefore **defensive cases outside the normal parsed-message caller domain**, not a claim of remote exploitability through that parser. The actual old body writes beyond a separately allocated observer for an oversized initialized input; `run-1/before-oversized/stderr.log` contains the ASan WRITE256 report. `run-1/before-zero-null/stderr.log` separately records UBSan's nonnull-argument violation for the original zero-length memcpy with NULL.

Before/fixed normal tests cover all token lengths0..8 at each of three first-free positions (27 cases), including preservation of an occupied earlier row. Before/fixed no-slot tests use partially initialized contexts and NULL/SIZE_MAX unused arguments. Fixed extra checks reject9/SIZE_MAX/nonzero-NULL without changing observer bytes, reject the oversized ASan witness, and accept zero/NULL. All actual-body fixed executions succeed with no sanitizer errors. No callback, successful backend, allocator or clock substitute is used.

## Files and validation

Only `mqtt_sn/mqtt_sn_debug.c` and `coap/coap_server_observe.c` change. `before/` preserves their exact dirty-tree originals; `changes.patch` is relative to those bytes, not upstream. Existing public declarations/contracts are unchanged; no new model, caller assumption or global configuration is installed.

`run-1/` contains the source/consumed-header before/after hashes, exact argv, complete preprocessing, selected function/prefix hashes, strict selected builds and actual ASan+UBSan output. Five actual selected functions are linked (the two targets and three no-RTOS helpers); this is not universal execution coverage. Packed/ABI observations use captured GCC and actual local headers. The original and fixed CoAP whole TUs pass strict syntax. MQTT-SN whole-TU syntax retains unrelated native64 `size_t`/embedded `PRIuSIZE="u"` format rejections; those unselected paths are not executed or silenced. The selected PINGREQ definition compiles strictly.

`trace-off-run/` preserves a reader-only failure: it expected preprocessed `return 0`, but NO_ERROR is an enum name and remains literal. No binary ran there. `run_trace_off2.py` corrects that check, reuses successful original dependency/preprocessing outputs, and executes only the unstarted builds/tests in `trace-off-run2/`. No production code change or successful analysis replay was used to accommodate the reader.

`policy-tests/` has contemporaneous input hashes and passing31 policy/15 feature tests. `diff-check.json` records clean whitespace validation. Captures bind consumed source/header inputs, not an entire OS/runtime image or formal model installation. Sanitizer reports and successful finite cases do not constitute a universal memory-safety/termination proof or network test.

Run from an isolated checkout with fresh output directories:

```
python3 fixes/mqtt-sn-coap-bounded-inputs/run_regression.py --out /absolute/fresh/output
```

The trace-off driver is a recorded two-stage reader recovery with fixed historical paths; preserve its original outputs rather than overwriting them. Native tests make no network traffic. No further targets are started after this repair batch.

Final provenance audit: after the native run closed unchanged, the separate DNS comparator repair changed comments in `dns/dns_common.h`. Its exact historical hash is preserved both by that repair and in `historical-dependencies/dns_common.h`; string/comment-aware token comparison with the current header is equal. The initial final-audit rejection and precise resolution are recorded in `final-audit1-failure-and-resolution.json`. No test was rerun and no historical current-byte claim is made.

A second final-audit check found `test_codebase.py` and `inventory.py` changed after the policy-test capture closed (parallel tooling work). The exact captured bytes matched the untouched worker snapshot and are copied into `historical-dependencies/proof/frama-c/codebase/`. The record lists each post-closure divergence separately. No current-source equality, new test result, reconstructed historical bytes or missing-input exemption is inferred.
