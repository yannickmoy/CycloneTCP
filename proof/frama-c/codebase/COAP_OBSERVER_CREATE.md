# CoAP observer creation

[Evidence](coap-observer-create-results.json), [annotation patch](coap-observer-create-annotations.patch).

`coapServerCreateObserver` remains **unproved at 33/62 independent goals**, including 24/49 runtime checks. All six loop-invariant/variant goals pass. The candidate establishes the bounded scan structure but deliberately leaves conditional memory requirements, write effects and dependencies unresolved. No full safety or termination certificate is claimed. The registry remains false.

The actual-body caller has **6/9 supplemental goals**, 94 Valid properties, three Unknown and one Partially proven. Twelve assertions pass; token-byte equality and equality of the two timestamps remain Unknown. The other open goal is the caller's termination obligation. The target's 65 selected properties pass in this specific caller, which includes all eight arbitrary token bytes, a full uint32 clock sample, full uint16 port, second-slot success, no-slot NULL token/SIZE_MAX length, zero count with an unwritten table pointer, and UINT_MAX count with first-slot success and non-NULL empty token. This is not a universal memory theorem.

A separate **zero-observer-count specialization passes 97/97 target goals plus 2/2 actual no-RTOS clock-helper goals**, including 49 target runtime checks and one helper runtime check. It requires only readable initialized count equal to zero and an initialized clock; the table pointer, token arguments and endpoint metadata are unused. The complete original body is retained. An explicit temporary loop frame preserves the zero-count fact. Both C and H contracts are specialized, normalized source selection is checked, and native preprocessing is identical. The initial attempt omitted that loop frame and passed only 53/97; its evidence is retained.

The zero-count caller and From run have **31 Valid properties and 53 Dead properties**, with four assertions and a Valid constant-result dependency. Dead checks in the unreachable allocation branch are not positive caller evidence. Typed union/cast warnings remain visible in the complete specialized body; that branch is unreachable under the specialized zero-count condition. This result is solely about zero-count calls, including a read-only context and an unwritten table pointer.

ASan/UBSan pass **368,643 actual calls**: all 256 token-byte seeds, five counts, 16 state masks, nine token lengths and external/selected-object source aliases. Whole table/context frames, first matching free slot, read-only full tables, UINT_MAX count with immediate success and unused arguments are checked. Aliasing a token source into a distinct byte range of the selected observer is permitted: clearing and metadata writes happen before the copy, so the copied bytes need not equal their entry values. The native oracle accounts for that order. No concurrent clock writer is modeled.

Two separate direct-call probes fail as expected: a valid 1024-byte input copied into one allocated observer triggers ASan heap overflow; NULL source with length zero triggers the native memcpy nonnull UBSan check. Eva likewise rejects `valid_src` for the NULL-zero copy and makes subsequent assertions Dead. This is agreement with the model, not an inconsistency. The existing message parser checks the protocol's eight-byte token limit before normal request dispatch; no complete packet-path reachability or exploitability claim is made. No implementation fix was applied.

Positive/negative Eva controls use a valid non-NULL empty token and a source alias into the observer: the real return/state/length (and alias-byte) assertions pass, and the false length assertion fails. No positive result is taken from the rejected NULL-zero path.

The main proof still lacks a complete conditional memory contract. Independent copy/memset validity, endpoint reads, pointer/byte initialization and Typed union modeling remain open. No libc model, executable code or axiom changed. Frozen-input checks, native source/preprocessing checks, 31 policy tests and 15 feature tests pass.

Replay from CycloneTCP into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/coap-observer-create-selection.json --out FRESH --jobs 2 --prover-jobs 2 --timeout 1 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_coap_observer_create_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_coap_observer_create_empty.py --run FRESH --out FRESH_EMPTY
python3 proof/frama-c/codebase/verify_coap_observer_create_empty_context.py --run FRESH_EMPTY --out FRESH_EMPTY_CONTEXT
python3 proof/frama-c/codebase/verify_coap_observer_create_native.py --run FRESH --out FRESH_NATIVE
~~~

The full main and caller runs are expected to report unresolved goals; the empty specialization is a distinct narrower theorem.
