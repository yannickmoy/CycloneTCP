# MIB octet-string and string encoding

[Evidence](mib-string-encode-results.json), [annotation patch](mib-string-encode-annotations.patch).

General proofs remain incomplete: **mibEncodeOctetString47/61 (5/10RTE)** and **mibEncodeString22/22modular goals**. Both remain unreviewed because actual callee closure is incomplete. The string wrapper only calls strlen and forwards to the octet encoder, so it has a reviewed no-direct-RTE exception; library preconditions and actual octet/OID helper checks remain required. Existing strlen specification and its generated default exits/terminates are explicit library assumptions, not an actual-body strlen proof.

The octet loop bounds, frame and conditional variant all pass. Termination covers dataLen at most UINT_MAX or a rejected explicit length prefix. The corresponding string condition uses strlen. Full64-bit size_t lengths/capacities and the actual32-bit index/prefix conversion remain present; no blanket upper bound excludes error paths. A rejected prefix can leave source bytes unused even for huge lengths. Implied nonempty calls evaluate a source byte before checking output capacity, so an exhausted output buffer does not itself permit an unreadable source.

Final actual-body callers, using six-iteration kernel unfolding with residual loops retained:

- mibEncodeOctetString: 7/8 supplemental goals; 135 Valid, 51 Dead, 1 Unknown.
- mibEncodeString: 21/22 supplemental goals; 172 Valid, 51 Dead, 2 Unknown.

All64 caller assertions pass. 10 general From instances validate; any remaining dependency/termination properties stay explicit in the JSON record. The helper's exact encoded-byte postcondition remains a closure gap. Dead residual-loop properties are not positive evidence. The final string companion enables C constant-initializer facts after printed goals showed a zero rewritten through a static array byte; this changes only companion proof configuration, not the independent theorem or C program.

The **implied-empty specialization proves all57 goals**:46octet and11string. It retains full production bodies and original loop annotations; directly redirected C/H overlays have identical executable tokens and native preprocessed output. Octet source, output and cursor are unused and may be NULL, read-only or initially unwritten. The string wrapper still requires a readable initialized empty string for strlen. Empty callers validate65properties,14assertions and both From clauses;22Dead properties are unreachable bodies, not proofs of active work. Full capacities and positive/negative nonzero bool_t intervals are covered.

The initial From-nothing clauses were too narrow for the dependency analysis even on empty paths. Printed dependencies identify real control inputs: dataLen/implied for octets and string bytes read by strlen/implied for strings. The clauses now explicitly include those controls and the string pointer used for reading; this is a documented weakening of the dependency contract. The exact constant-success postcondition and no-write frame are retained. Empty-only validation is distinct from general caller validation.

ASan/UBSan pass **9,575,688 actual calls**:4,787,845octet and4,787,843string. Arithmetic power/division digits and whole-object byte comparisons cover every byte pair with lengths0..2/capacities0..7, explicit/implied modes, overlapping source/output at several offsets, source bytes in the cursor object, full capacities, read-only rejected-prefix cursors, NULL unused empty pointers and fresh output. String length is sampled before any output; overlapping writes can change source bytes later consumed. Additional safe one-byte output/cursor alias cases are explicitly outside the existing helper's separation contract and are diagnostic observations, not proof that its contract admits them. Earlier [OID integer encoder](MIB_OID_ENCODE.md) alias/wrapped-capacity counterexamples remain source-bound; no executable fix or new vulnerability claim is made here.

Two negative controls prove real success, unwritten-cursor and preserved-byte facts, then reject false output initialization. Strict native caller typing, executable-token/preprocessing checks, frozen-input checks,31policy tests and15feature tests pass. No executable C, library model or axiom changed. General input-safety requirements and helper functional closure remain to be completed.

Replay from CycloneTCP into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/mib-string-encode-selection.json --out FRESH --jobs 2 --prover-jobs 2 --timeout 1 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_mib_string_encode_context.py --run FRESH --out FRESH_CONTEXT --unfold
python3 proof/frama-c/codebase/verify_mib_string_encode_native.py --run FRESH --out FRESH_NATIVE
python3 proof/frama-c/codebase/verify_mib_string_encode_native_contexts.py --run FRESH --out FRESH_TYPES
python3 proof/frama-c/codebase/verify_mib_string_encode_empty.py --run FRESH --out FRESH_EMPTY
python3 proof/frama-c/codebase/verify_mib_string_encode_empty_context.py --run FRESH_EMPTY --out FRESH_EMPTY_CONTEXT
~~~

The main runner and general caller checker report unresolved goals; the empty specialization is separately accepted under its stated scope and library model.
