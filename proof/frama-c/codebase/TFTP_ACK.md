# TFTP ACK state transitions

`tftpClientProcessAckPacket` is now reviewed: **74/74 independent goals**, including **29 runtime checks**, with the actual byte-swap helper separately proved2/2. Including the helper body closes **78/78**, including **32 runtime checks**. The production runner confirms74/74 and a valid canonical caller. Executable C is unchanged.

The contract preserves the full argument domains and conditional reads: short packets accept NULL context/packet pointers; inactive states and wrong ports avoid packet reads; ignored paths may use read-only contexts; accepted paths require only the written fields. Only the packet's block field must be initialized when inspected. Exact WRQ/DATA/LAST_DATA transitions, buffer-length clearing, chosen server port, preserved data-path server port and output initialization are proved. No separation requirement is added.

The source guard binds this proof to the reviewed little-endian profile with `TFTP_TRACE_LEVEL` undefined, where debug macros expand to nothing. Other explicit tracing or byte-order configurations retain conservative unproved clauses. The pure fixed-shift helper has no direct RTE-generating operations; its source and bounded arithmetic were reviewed explicitly.

The full concrete callers close **6/6 modular** and **4/4 with the helper body**, each with110Valid properties and one deliberate false assertion. All nine genuine assertions, five target dependencies and40target call preconditions validate. Their matching block17 and port123 are concrete dependency checks; the independent theorem is unrestricted. A separate caller with symbolic block/port values remains28/29 and is retained with its raw Unknown/Partially proven statuses. The standard canonical context has41Valid target properties and40Valid call preconditions.

**1,310,723 native handler calls** and **65,536 actual helper calls** pass ASan/UBSan and an independent transition/byte-order oracle. Tests include every16-bit block pattern, full-width state samples, 131,072 union-backed packet-field aliases, short NULL inputs, read-only contexts, partially initialized fields and whole-object frames. The helper is exhaustively checked against a separate division/modulo byte-swap calculation.

Fourteen strict caller compilations, three rejected false postconditions, exact source/preprocessing/body audits, stable hashes,31policy tests and15feature tests pass. Earlier expression-automation failures, trace-macro-check failure, assertion-type parse errors and control-checker failure are preserved. No new axiom or installed library-model change was introduced.

[Evidence](tftp-ack-results.json); [annotation and replay patch](tftp-ack-proof.patch).

Replay the adopted source:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/tftp-ack-selection.json --out FRESH_MAIN --jobs 2 --prover-jobs 2 --timeout 1 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
~~~

Replay preserved candidate views (modular or inlined; mixed or partitioned caller):

~~~sh
python3 proof/frama-c/codebase/verify_tftp_ack.py --run proof/frama-c/codebase/out-tftp-ack-baseline --baseline-tree proof/frama-c/codebase/out-tftp-ack-next/before --implementation inlined --context partitioned --out FRESH_BODY
python3 proof/frama-c/codebase/verify_tftp_ack_native.py --run proof/frama-c/codebase/out-tftp-ack-baseline --out FRESH_NATIVE
~~~
