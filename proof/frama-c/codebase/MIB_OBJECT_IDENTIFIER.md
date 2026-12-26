# MIB object-identifier encoding and decoding

[Evidence](mib-object-id-results.json), [annotation patch](mib-object-id-annotations.patch).

**A real round-trip defect remains in mibDecodeObjectIdentifier.** Byte48 encodes to nodes1,8 (explicit representation2,1,8), but decodes to40. The second node is merged with bitwise OR at [mib_common.c:739](../../../mibs/mib_common.c), after the first node was multiplied by40;40 OR8 is40, whereas their sum is48. Native ASan/UBSan controls exercise512one-byte roundtrips across both formats and observe192mismatches. Eva validates the encoded bytes, successful decode and actual40, then rejects the reachable expected48 assertion. All caller inputs in this counterexample satisfy the candidate contracts. Executable C remains unchanged. Addition is a candidate arithmetic repair for this case; it has not been applied or validated for wider OID/range behavior.

General independent results remain incomplete: **encoder104/138 (19/26RTE)** and **decoder74/108 (21/27RTE)**. The encoder's loop bounds/frame/variant pass. The decoder retains its n-initialization invariant preservation gap and runtime/callee precondition gaps. Encoder initialization/memory/memcpy/frame and helper requirements remain open. No input values were excluded to hide the round-trip failure.

Contracts preserve important early paths. A malformed tail can return before the encoder reads either the cursor or the first source byte. A one-byte explicit value can fail its length-prefix write before reading that byte. Implied empty encoding touches no pointer argument. The decoder always zeroes its output-length object before reading the cursor; pos==objectIdLen can therefore initialize an initially unwritten cursor. It can also return a length above the output capacity under that alias without writing output, so no false generic length<=capacity postcondition was added. The general decoder supplies validity requirements but leaves complete reached initialization conditions open. Its termination claim covers explicit mode or oidLen0; nonempty implied mode has no general guarantee here.

Full-body caller replays retain both actual OID helpers and six-iteration unfolding with residual loops. Encoder55/57goals:229Valid,96Dead,2Unknown,2Partially proven; seven caller assertions pass and the arbitrary-first-byte exact encoding assertion remains Unknown. Decoder88/97goals:218Valid,125Dead,3Unknown; all ten caller assertions pass. Outstanding helper encoded-byte postconditions, overflow frames and caller termination/status properties are recorded in the JSON. No stopping-propagation warning was observed in the encoder replay; generated partially proven properties are not complete evidence. All18general From instances validate. Complete caller acceptance remains false.

The **implied-empty specializations prove219/219goals**, with full original bodies and all generated runtime checks. The encoder takes length0 and unused pointers. The decoder takes oidLen0, writable output length and readable cursor initialized on entry or by the output-length alias. Its temporary loop annotations describe the unreachable loop body. The initial216/217attempt retained an initialization-postcondition gap: its printed VC considered a negative size_t cursor. A checked *pos>=0 invariant closes that path, and both added invariant obligations pass. No entry-domain restriction, model change or axiom was introduced. C/H include redirection, executable-token identity and full native preprocessing equality are checked.

Empty callers validate67properties,14assertions and the encoder dependency clause;132Dead properties are unreachable bodies and are not counted as positive checks. Both signed nonzero mode ranges, full capacities, read-only cursors, NULL unused pointers and aliased initialization are retained.

ASan/UBSan pass **10,043,442 current-behavior checks**:4,730,649encoder and5,312,793decoder calls. The arithmetic base128 oracle and whole-object byte frames cover exhaustive two-byte inputs, lengths0..2, capacities0..7, explicit/implied modes, longer malformed/truncated/overflow encodings, full capacities, safe empty/one-byte source-output overlap and decoder cursor/output-length aliases. This oracle deliberately models the current OR operation; it does not certify round-trip correctness. The separate1,024counterexample calls record the192failed inverse properties.

Two additional negative controls prove real success/cursor/frame facts and reject false initialization of untouched output. Strict native caller typing, executable-token/preprocessing checks, frozen-input checks,31policy tests and15feature tests pass. No executable C, library model or axiom changed. Both registry flags remain false.

Replay from CycloneTCP into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/mib-object-id-selection.json --out FRESH --jobs 2 --prover-jobs 2 --timeout 1 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_mib_object_id_context.py --run FRESH --out FRESH_CONTEXT --unfold
python3 proof/frama-c/codebase/verify_mib_object_id_native.py --run FRESH --out FRESH_NATIVE
python3 proof/frama-c/codebase/verify_mib_object_id_native_contexts.py --run FRESH --out FRESH_TYPES
python3 proof/frama-c/codebase/verify_mib_object_id_empty.py --run FRESH --out FRESH_EMPTY
python3 proof/frama-c/codebase/verify_mib_object_id_empty_context.py --run FRESH_EMPTY --out FRESH_EMPTY_CONTEXT
python3 proof/frama-c/codebase/verify_mib_object_id_roundtrip.py --run FRESH --out FRESH_COUNTEREXAMPLE
~~~

The main runner and general caller checker report unresolved goals; the round-trip driver succeeds by reproducing and recording the expected functional failure.
