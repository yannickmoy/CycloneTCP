# Socket multicast-entry deletion

[Evidence](socket-group-delete-results.json), [annotation patch](socket-group-delete-annotations.patch).

**socketDeleteMulticastGroupEntry remains open at 4/5 independent goals.** The unresolved goal is `typed_socketDeleteMulticastGroupEntry_ensures_3`, whole-address initialization. Its memory-access, frame, exact aggregate-copy and zero-length obligations pass, but explicit Typed union warnings prevent accepting the partial result as a complete proof. The target remains unreviewed.

The existing requirement of a writable group address is retained. No prior initialization is required, and no restriction is imposed on the old address, length, filter mode, source count or source addresses. The actual `IP_ADDR_UNSPECIFIED` definition in core/ip.c is included with explicit constant initialization and alias configuration; there is no replacement constant or new axiom. The selected dual-stack profile has four source-filter slots.

The printed Qed-only schedule passes 2/5 and exposes the initialization gap: the model initializes the constant length and active IPv4 member, copies the aggregate initialization map, then cannot establish whole union initialization at the destination. The ordinary portfolio proves both value posts, leaving that initialization post. Region aborts in the existing signed-byte string logic before completing a report. The installed Bytes model is not adopted.

Caller replay passes seven supplemental goals and all 25 selected properties, with a union-model warning; combined acceptance remains false. The From clause validates. Ten caller assertions check unwritten destination, exact copy/zero length, initialization, arbitrary old size_t length/address words, guard preservation, arbitrary source count preservation and unrelated unwritten filter mode. Eva proves six directly and WP closes four.

Corrected ASan/UBSan checks pass **2359298 actual calls**: 1179649 each at capacities four and zero. Compile-time assertions confirm the actual capacity in each build. Tests combine three size_t high patterns across all low16 lengths, 256 full byte patterns, three object-array positions, repeated resets and an initially unwritten destination. Complete array frames cover source-filter metadata and addresses in the four-slot profile. All24 address bytes are observed as zero in the compiled native layout; this is not a portable padding theorem or a replacement for the unresolved initialization proof. The zero-slot configuration has native coverage only.

The first native driver accidentally exercised capacity four twice because the project's config already fixes four; its output exposed this. Both runs and that driver are preserved, excluded from the corrected-call count, and not claimed as separate-profile coverage. A separate config header now selects zero after the pinned config, and both actual capacities are asserted. This driver-only correction did not change production C/H, the constant or formal contracts.

One strict native caller check, token/preprocessing equality, frozen hashes, 31 policy tests and twelve feature tests pass. No executable source or installed model changed.

Replay from CycloneTCP into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/socket-group-delete-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_socket_group_delete_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_socket_group_delete_dependencies.py --run FRESH --out FRESH_DEPENDENCIES
python3 proof/frama-c/codebase/verify_socket_group_delete_native.py --run FRESH --out FRESH_NATIVE
python3 proof/frama-c/codebase/verify_socket_group_delete_native_contexts.py --run FRESH --out FRESH_NATIVE_CONTEXTS
~~~
