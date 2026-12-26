# TCP ACK early returns

Missing-ACK and old-ACK paths close **237/237 independent goals**, including135 runtime checks, with the actual enabled keepalive reset. Production sources remain unchanged; active ACK processing remains open.

Without the ACK bit, only the header flags must be readable/initialized: the socket may beNULL and unused fields unwritten. For old ACKs, the contract retains full32-bit wrapping sequence arithmetic and full signed keepalive values. The probe counter needs writable storage only when reset. That write requires separation from the input ACK field, without blanket Socket/header separation. The contract checks exact return status, conditional counter-zero/initialization and frame properties.

The initial attempt assumed disabled keepalive; its harness guard failed preprocessing and its independent report remained228/235. The corrected contract follows the actual enabled profile. The56/151 baseline is Qed-only. All failed attempts remain preserved.

Full caller WP aborts on flexible-array translation. An identical target-only replay closes85/85 selected goals but retains an Unknown call precondition, partial statuses and an abstract uninitialized-next-sequence path; **it is not caller closure**. Eva loses the relation in the caller's full-width modular subtraction.

Three simpler callers anchor `sndUna=0`, span every negative32-bit difference, and partition keepalive into zero,negative and positive values. Each closes9/9 target goals and validates22 call preconditions,seven genuine assertions andboth dependency clauses. These explicit contexts do not enumerate all sequence pairs or narrow the independent contract. Raw statuses remain in the evidence.

**786,435 ASan/UBSan calls** pass, including294,913 actual keepalive resets, full-width arithmetic patterns, all six-bit flag combinations, packed offsets0/1/3, partial/readonly/NULL inputs and complete containing-object frames. Nine excluded callees are replaced by typed abort traps only in the native test view. Active send and update controls both reach their traps; the selected ACK function remains identical to its original preprocessed body.

False normal and counter-preservation posts are rejected. Four strict callers, parsed-body/source audits, stable hashes and31policy/15feature tests pass. Missing assigns for excluded callees and unsupported alignment/function-pointer checks remain documented. The candidate is unregistered. [Evidence](tcp-check-ack-results.json); [candidate/replay patch](tcp-check-ack-proof.patch).

Replay from `CycloneTCP`, using fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_tcp_check_ack.py --run proof/frama-c/codebase/out-net-mac-third --scope early --out FRESH_EARLY
python3 proof/frama-c/codebase/verify_tcp_check_ack_context.py --proof-run FRESH_EARLY --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_tcp_check_ack_native.py --run proof/frama-c/codebase/out-net-mac-third --out FRESH_NATIVE
~~~
