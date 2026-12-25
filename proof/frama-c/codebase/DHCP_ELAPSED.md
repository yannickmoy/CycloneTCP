# DHCP elapsed-time helpers

[Evidence](dhcp-elapsed-results.json), [annotation patch](dhcp-elapsed-annotations.patch).

**dhcpClientComputeElapsedTime passes 19/19 independent goals; dhcpv6ClientComputeElapsedTime passes 24/24.** Both are registered as reviewed. A separate actual-clock-body replay passes 21 and 26 goals (47 total), after removing only the clock declaration contract and inlining its pinned implementation. The actual clock and swapInt16 separately pass four goals in each profile (eight checks across two helpers).

The callers pass 6 and 8 supplemental goals (14 total), and all 26 and 42 selected properties (68 total), with no selected Dead properties. Both target From clauses and both helper From clauses in each profile validate. Eva proves five of eleven caller assertions; WP closes six.

The contracts establish runtime safety, termination and no memory writes. DHCPv6 additionally returns exactly zero when retransmitCount is zero. Contexts are readable; DHCP needs configStartTime and the clock initialized, while DHCPv6 always needs retransmitCount initialized and requires exchangeStartTime/clock initialization only for nonzero counts. Unrelated fields may remain unwritten, and actual read-only contexts are permitted. Full uint32 values and counters are retained. No separation or clock axiom is added. Exact elapsed time against a volatile clock's value at function exit is not claimed.

The implementation computes modular uint32 tick subtraction, divides by 1000 for DHCP seconds or 10 for DHCPv6 hundredths of a second, caps at 65535, and converts the result to network byte order. The selected no-RTOS backend uses identity tick-to-millisecond conversion with host OS paths disabled. Other clock backends and concurrent clock semantics are outside this result. The body replay removes only the clock declaration contract; the verified swapInt16 contract remains modular. Generated configurations, interfaces, commands and clock views are included in stable hashes.

The first independent and actual-clock-body proofs passed. The first dependency checks reported missing indirect dependencies for the clock and start field, both already listed as direct sources. Explicitly listing the same locations as indirect too validates the installed checker; direct dependencies already permit their control use, so this is not a changed theorem. First caller proofs closed all scheduled goals but retained that Unknown From clause; second callers validate it. The first helper integrity check rejected swapInt16 because no RTE goals were generated, despite four passed helper goals. The reviewed exception is explicit: its fixed 8-bit shifts and unsigned masks on a uint16 value have bounded operands (left-shift operand at most 255, shifted value at most 65280), with no pointer operations or variable shifts. Both helper profiles were rerun with the exception; the actual clock still has a required RTE goal.

Native ASan/UBSan checks execute **5898248 actual calls**: DHCP 1179652 and DHCPv6 4718596. Sweeps cover three uint32 start partitions, every uint16 elapsed-value seed, six delta patterns around division/saturation boundaries and wraparound, and DHCPv6 retransmission counts zero/one/seed/UINT32_MAX. A uint64 modular-subtraction/division/saturation oracle and arithmetic little-endian byte swap check exact results. Complete context and clock frames are checked per sweep call; four actual static-const context cases per function are included. Eleven caller assertions also check unread unrelated fields and DHCPv6's initial unread start time. Two strict native caller checks, token/preprocessing equality, stable hashes, 31 policy and twelve feature tests pass. No production executable or installed-model changes.

Replay from CycloneTCP into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/dhcp-elapsed-selection.json --out FRESH --jobs 2 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_dhcp_elapsed_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_dhcp_elapsed_dependencies.py --run FRESH --out FRESH_DEPENDENCIES
python3 proof/frama-c/codebase/verify_dhcp_elapsed_body.py --run FRESH --out FRESH_BODY
python3 proof/frama-c/codebase/verify_dhcp_elapsed_helpers.py --run FRESH --out FRESH_HELPERS
python3 proof/frama-c/codebase/verify_dhcp_elapsed_native.py --run FRESH --out FRESH_NATIVE
python3 proof/frama-c/codebase/verify_dhcp_elapsed_native_contexts.py --run FRESH --out FRESH_NATIVE_CONTEXTS
~~~
