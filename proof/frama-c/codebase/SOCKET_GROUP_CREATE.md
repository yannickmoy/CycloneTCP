# Socket multicast-group creation

[Evidence](socket-group-create-results.json), [annotation patch](socket-group-create-annotations.patch).

**socketCreateMulticastGroupEntry remains open at51/52 independent goals** in both one- and four-group configurations, each with16 runtime/initialization checks. The remaining goal is whole-address initialization after copying IpAddr. Typed reports union access might be unsound. Region aborts in the string axiomatic model without a report. The target remains unreviewed.

The contract preserves full size_t address lengths, full-table calls with NULL/unwritten source addresses, and exact self-copy. Only a table with a free entry requires a valid initialized source. Structure-copy overlap must be exact or disjoint for the first free destination, as required by C. Old destination address contents, filter metadata, source slots and unrelated socket fields need not be initialized. The contract specifies the first free slot or NULL, exact aggregate copy, initialized output and reset filter mode/count, with bounded frames. Untouched framed locations are included in dependency self-terms without requiring their old initialization.

The first attempt also left the full-table frame open. A generic loop frame allowed writes even under the full-table behavior; adding a second full-only frame while retaining the generic one did not help. Partitioning the loop frames between full and available behaviors closed eight focused Qed frame obligations and the full independent replay. The full behavior now gives the loop only local effects. Function contracts and executable statements were unchanged by this proof refinement. An ACSL caller array-decay error was separately corrected with an explicit first-element address.

The corrected one-group caller closes13/14 supplemental goals, with84 Valid, two Partially proven and one Unknown selected properties. Ten of eleven caller assertions pass; aggregate address equality remains Unknown, making the generated caller termination/exit properties partial. All five target From clauses validate. Four-group independent WP retains the same single initialization gap; its active bound is checked in parsed source. No four-group combined-caller certificate is claimed.

An isolated assertion immediately after the structure copy produces52/53: the original initialization post passes only because the new initialization assertion is assumed, and that assertion remains open. This moves the gap and is not adopted. Printed obligations and the candidate are retained.

ASan/UBSan pass259,081 calls:6,402 each with one group and zero/four source slots;123,138 each with four groups and zero/four source slots; and one disabled-group constant-return control. Tests cover every occupancy mask, all256 old byte patterns, six size_t length partitions, external sources and every existing table entry as source, full-table NULL calls and minimally initialized last-slot creation. They check exact first-free pointers, copied address bytes, metadata and complete socket frames. Disabled-group coverage is identified as a stub. Native layout/union observations do not resolve the formal model limitation.

A negative caller falsely claims socket.type becomes initialized. It is rejected while the ten genuine passing assertions stay Valid and the existing copy assertion stays Unknown. All failed candidates and the initial parser failure remain preserved. Strict native callers, token/preprocessing equality for all native profiles, frozen hashes,31 policy tests and14 feature tests pass. No installed model, shared feature selector or executable statement changed.

Replay from CycloneTCP into a fresh output directory:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/socket-group-create-selection.json --out FRESH --jobs 2 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
~~~

Companion drivers: verify_socket_group_create_{context,dependencies,native,native_contexts}.py with --run FRESH --out FRESH_MODE. Exact four-group, Region, candidate and negative-control commands remain under out-socket-group-create-next. Historical source/profile hashes delimit every result.
