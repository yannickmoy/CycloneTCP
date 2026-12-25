# MQTT fixed-header serialization

[Evidence](mqtt-header-encode-results.json), [annotation patch](mqtt-header-encode-annotations.patch).

**mqttSerializeHeader remains unproved at101/116 independent goals, with24/29 runtime/initialization checks Valid.** The15 open obligations concern five packed-header accesses, five byte/bit-field frame effects and five initialization/wire invariants. Typed hides the byte-pointer-to-packed-header mapping; Region aborts in existing string logic. No alternate memory model is adopted.

The contract describes prepending a2–5byte header before the incoming position. Remaining lengths0..268435455 select1–4 length bytes; all larger size_t values return ERROR_INVALID_LENGTH before touching output. A short prefix returns ERROR_BUFFER_OVERFLOW. Both errors accept NULL buffers and read-only position objects, retaining the full size_t domains. Success requires only the actual written prefix and writable position metadata, not payload storage or previously initialized output bytes. Flags retain their full underlying integer domains and truncate to their actual1/2/4bit fields; nonzero bool_t values are not silently normalized to1.

Legal position/output aliases remain allowed. The final position store may overwrite serialized bytes, so exact wire-byte postconditions are conditional on separation; success, final position, initialization and frame guarantees remain unconditional. The output-byte dependency includes the old position value because its last store can overlap the output. No separation precondition was added.

The four error/result/position From clauses validate; the output-byte clause remains Unknown. Even a constant two-byte continuation control reports a direct old-byte dependency around the compound OR update, despite the preceding write. Four separate width-range calls and explicit equality/unrolling settings do not resolve it. No fictitious old-byte dependency or initialization requirement was added to obtain acceptance.

The actual-body caller passes18/22 supplemental goals with83Valid,6Partially proven and4Unknown selected properties. Six of seven caller assertions pass; the general length-byte assertion remains Unknown. Eight constant boundary callers validate their genuine status/header checks but retain the same output dependency limitation. A negative caller validates three genuine status/header/prefix assertions and rejects a deliberately wrong flag byte, with all preconditions Valid. None of these contexts is claimed as a complete combined certificate.

The remaining-length loop invariant originally used division by a piecewise power of128. A range/filter tactic failed and is preserved, not accepted. The equivalent right-shift form proves both establishment and preservation in isolation and in the complete final source replay. The remaining byte-loop invariants still need the missing memory correspondence. There are no new axioms or admitted goals. The final strategy only sets the existing prover portfolio to one second; it contains no custom tactics.

ASan/UBSan pass **1,108,524 actual calls** against an independent byte encoder plus a final position-store overlay oracle. Cases cover every wire flag byte with high enum and negative bool bits, all length thresholds,65536 repeated-halfword integer patterns over four length partitions and three packed offsets, complete byte frames, malloc-backed metadata/output aliases, full-width invalid-length position frames, NULL-buffer errors, fresh output and actual static read-only metadata. These finite checks preserve aliases and do not replace the missing universal proof.

Declaration and definition contracts match: each has4requires,3behaviors,3assumes,5assigns/from clauses and10ensures, plus termination/exit and complete/disjoint clauses. Four defined logic functions describe width, factors, flags and digits. The body adds9loop invariants, one loop frame and one variant. Native caller types, source/preprocessing equality, frozen input checks,31 policy tests and15 feature tests pass. No executable C, installed model or proof axiom changed; the reviewed flag remains false.

Replay from CycloneTCP into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/mqtt-header-encode-selection.json --out FRESH --jobs 2 --prover-jobs 2 --timeout 1 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
~~~

Companions: verify_mqtt_header_encode_{context,dependencies,native,native_contexts}.py with --run FRESH --out FRESH_MODE. Earlier timeouts, failed tactics, arithmetic views and positive/negative controls remain under out-mqtt-header-encode-next.
