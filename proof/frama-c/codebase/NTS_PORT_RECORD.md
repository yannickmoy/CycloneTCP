# NTS port-record parsing

[Evidence](nts-port-record-results.json), [annotation patch](nts-port-record-annotations.patch).

**ntsClientParseNtpv4PortRecord passes 28/28 independent WP goals, including eleven runtime checks, and is registered.** All three From clauses validate. The caller passes 12/12 supplemental goals and all 90 selected properties, but its explicit word-to-byte alias setup triggers a Typed cast warning and unsupported alignment notices; it is not accepted as an unrestricted combined proof. The independent target run has no incompatible-cast, union, implicit-separation or flexible-array warning.

For exactly two input bytes, the contract requires writable storage for the destination port and readable, initialized input bytes. It specifies the original bytes' exact value 256*body[0]+body[1], initialized output, NO_ERROR and a field-only write frame. Every other size_t length returns ERROR_INVALID_SYNTAX without accessing either pointer; NULL, unwritten, one-past and read-only error arguments are permitted. All 65536 port values, including zero, are accepted by the implementation. Input may overlap the destination: both bytes are read before the store, and the postcondition explicitly uses their old values. No separation or protocol-port restriction was added. The selected body invokes no helper or cryptographic operation.

Five checked arithmetic assertions expose the shift, high/low masks, disjoint byte bits and the OR/addition identity. Property-scoped built-in tactics prove them without new axioms: both the shift and high-mask assertions split over every byte value plus both out-of-range branches, and all 258 children of each close with Qed in a separate independent script audit. The low mask uses a checked modulo/mask transformation; the remaining facts use the existing bitwise-integer model. The complete independent replay validates every hint and dependent goal.

The first run left shift overflow and the arithmetic output postcondition open (21/23). Adding checked hints moved those obligations into explicitly unproved arithmetic assertions (23/25); these intermediate results were not accepted. Complete byte splitting closed the shift (24/25). Checked mask/disjointness facts then left only the high mask (27/28), and its finite split completed 28/28. Registration was followed by a fresh successful run. No executable C or installed model changed.

Initially, a caller transformed length 2 into 3 after drawing an unrestricted value; Eva's interval join still included 2, producing a spurious write/SELF dependency on an intended error path. Separate call sites for ranges 0..1 and 3..SIZE_MAX preserve the entire invalid-length domain and validate all three From clauses. Nineteen caller assertions cover unused storage, arbitrary unaligned input bytes, exact values, source/neighbor preservation, actual read-only input, zero/maximum ports and output aliasing. Eva proves fifteen directly; WP closes the remaining four, subject to the caller-model qualification above.

ASan/UBSan tests pass **1310719 calls**. Every port value is tested at eight separate input offsets and three partial/full destination overlaps. Three size_t partitions cover every uint16 low part except length 2, each with NULL, unwritten and one-past argument pairs. Actual read-only error context and success input are included. An arithmetic base-256 oracle and complete context/source byte comparisons validate exact values and write frames. Native tests complement the formal result and do not remove the caller alias-model warning.

One strict native caller check, token/preprocessing equality, stable run hashes, 31 policy tests and twelve feature tests pass. The native run uses the final production C/H and identical generated configuration; subsequent changes affected only proof strategy annotations and registration. Unselected TLS callback-conversion and neighboring contract-merge warnings remain visible and are outside this selected function's closure.

Replay from CycloneTCP into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/nts-port-record-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_nts_port_record_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_nts_port_record_dependencies.py --run FRESH --out FRESH_DEPENDENCIES
python3 proof/frama-c/codebase/verify_nts_port_record_native.py --run FRESH --out FRESH_NATIVE
python3 proof/frama-c/codebase/verify_nts_port_record_native_contexts.py --run FRESH --out FRESH_NATIVE_CONTEXTS
~~~
