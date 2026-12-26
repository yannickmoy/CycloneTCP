# Duplicate SYN lookup

The single-item, non-IPv6-comparison scope closes **82/82 goals**, including51 runtime checks, **with explicit Typed union-model warnings**. It is not accepted as a general proof. The empty-queue prefix closes80/80 and its full caller9/9. Production sources remain unchanged.

The single-item contract permits an empty queue or one node whose next pointer isNULL. It requires only fields read by each short-circuit branch: unsupported source lengths may leave destination lengths unwritten, and unused pseudo-header/segment pointers may beNULL. Full-width address lengths,IPv4 values and ports remain available, with no blanket separation. The exact IPv4 match result and one-step termination are checked; actual IPv6 comparisons remain behind a proved exclusion. Arbitrary queues are not assumed acyclic or proved terminating.

Typed warns about active address-union accesses. Region aborts in the existing string logic without a report. The empty prefix executes no union/address reads; its retained excluded body still produces model warnings. Neither scope validates the memory model globally. The15/61 baseline is Qed-only.

Full single-item caller WP aborts on flexible-array translation. An identical target-only replay closes10/10 but leaves the caller's dynamic-match assertion Unknown. A fixed-address/port caller closes7/7 and validates allseven genuine assertions. Both validate125 call preconditions and the dependency clause. The empty full caller reports23Valid56Dead1deliberateFalse. Raw statuses and context limits remain preserved.

**1,638,403 ASan/UBSan scoped calls** pass, including65,536 cases sharing the same unsigned16-bit source-port storage between node and header. Tests cover full-width patterns,all16-bit ports,packed offsets0/1/3,partial/readonly/NULL inputs and complete containing-object frames. Another262,144 IPv6 calls pass with actual libc memcmp; these are separate diagnostics, not proof closure. No functions are omitted or trapped.

Two false posts, four strict caller units, parsed-body/source audits, stable hashes and31policy/15feature tests pass. Unsupported alignment/function-pointer checks remain documented. The candidate is unregistered. [Evidence](tcp-duplicate-syn-results.json); [candidate/replay patch](tcp-duplicate-syn-proof.patch).

Replay from `CycloneTCP`, using fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_tcp_duplicate_syn.py --run proof/frama-c/codebase/out-net-mac-third --scope single --out FRESH_SINGLE
python3 proof/frama-c/codebase/verify_tcp_duplicate_syn.py --run proof/frama-c/codebase/out-net-mac-third --scope empty --out FRESH_EMPTY
python3 proof/frama-c/codebase/verify_tcp_duplicate_syn_context.py --proof-run FRESH_SINGLE --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_tcp_duplicate_syn_native.py --run proof/frama-c/codebase/out-net-mac-third --out FRESH_NATIVE
~~~
