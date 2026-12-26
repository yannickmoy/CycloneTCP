# MIB OID integer decoders

**Later result:** [OID decoder closure](OID_DECODE_CLOSURE.md) proves the actual helper136/136. Wrapper initialization and variable read-prefix dependencies remain open. The following preserves the earlier checkpoint.

[Evidence](mib-oid-decode-results.json), [annotation patch](mib-oid-decode-annotations.patch).

The three decoders remain **unproved overall**. Independent modular WP gives Index44/45, Unsigned32 40/40 and Port64/65. The Index and Port failures concern initialization of the local scalar error returned by the helper: printed goals retain an unconstrained Init_error despite complete status postconditions. No extra input assumption was introduced. The pure-forwarding Unsigned32 wrapper has an explicit no-direct-RTE exception; its actual helper is checked separately.

The actual oidDecodeSubIdentifier helper passes **101/108 goals**, including all30 generated runtime/initialization checks. Open goals are recorded by exact identity in the evidence. Two body assertions expose the continuation-bit equivalence and exact stop position. The continuation-bit assertion uses a checked complete uint8 case split:258/258 subgoals, including both out-of-range branches. No supplied verdict, new axiom or installed-model modification is used; this is replay evidence, not an independently checked certificate.

| Function | Modular caller WP | Actual-helper caller WP | Target/helper From |
|---|---:|---:|---|
| mibDecodeIndex | 24/24 | 123/127 | {'Valid': 6, 'Unknown': 6} |
| mibDecodeUnsigned32 | 21/21 | 120/124 | {'Valid': 6, 'Unknown': 8} |
| mibDecodePort | 39/39 | 138/142 | {'Valid': 7, 'Unknown': 7} |

The maintained callers cover arbitrary five-byte inputs at distinct lengths0..5, fresh outputs, NULL empty inputs, read-only malformed/overflow cursors, and NULL Index/Port error outputs. All73 explicit caller assertions validate with full return-state partitions. Actual helper checks before Eva retain open helper postconditions/assertions and partially proven properties; Dead unfolded tails are reported separately. Both independent and context acceptance remain false.

The specification requires only the bytes actually read, at most five; no unread suffix validity or initialization is imposed even when the advertised length is SIZE_MAX. The helper always initializes its uint32 output, including errors. Index writes its output only on success. Port can advance the cursor and then reject a decoded value above65535 without writing its output. Successful cursors are writable; error cursors can be read-only. Index/Port input-output overlap remains admitted because their writes follow all reads. Raw uint32 output overlap with read bytes is excluded for the original-input decoding guarantee: a legal native word/byte alias control shows that the helper's initial zero write changes the input and result, while Index/Port safely decode the original bytes. These are isolated API semantics, not production reachability claims.

Fixed two-byte controls validate all18 repeated target/helper dependency clauses, validate decoding129 and reject a deliberately false zero result. The contract now includes indirect accumulator-pointer dependencies where actual helper overflow decisions read through that pointer. Redundant indirect cursor/data sources are also recorded; the direct sources already allowed them. Variable read-prefix dependencies remain Unknown on arbitrary inputs. An initial overlay experiment inadvertently selected the original wrapper; it is retained as a helper-only diagnostic. The corrected experiment uses explicit absolute overlay C/H includes. A separate bounded-accumulator candidate passes113/120 but merely moves unresolved arithmetic obligations; it is not adopted.

ASan/UBSan pass **6,488,910 actual native calls**:2162970 Index,2162969 Unsigned32,2162971 Port. Coverage includes exhaustive first-byte pairs, valid/truncated integer patterns, boundaries, offsets, full input/output/cursor frames, fresh output, read-only error cursors, legal wrapper aliases and exact1/4/5byte input allocations with advertisedSIZE_MAX length. The independent oracle uses multiplication and remainder. Strict native caller checks, token/preprocessing comparisons, frozen-input checks,31 policy tests and14 feature tests pass. Executable production C is unchanged.

The first attempt's ACSL parser rejection of const-qualified logical pointer parameters is preserved. Logical parameters were corrected without changing C signatures. All earlier source runs, incomplete contexts, tactic diagnostics and isolated controls remain available. The final source replay is out-mib-oid-decode-fourth; all three registry entries remain unreviewed.

Replay from CycloneTCP into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/mib-oid-decode-selection.json --out FRESH --jobs 2 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_mib_oid_decode_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_mib_oid_decode_dependencies.py --run FRESH --out FRESH_DEPENDENCIES
python3 proof/frama-c/codebase/verify_mib_oid_decode_helpers.py --run FRESH --out FRESH_HELPERS
python3 proof/frama-c/codebase/verify_mib_oid_decode_native.py --run FRESH --out FRESH_NATIVE
python3 proof/frama-c/codebase/verify_mib_oid_decode_native_contexts.py --run FRESH --out FRESH_NATIVE_CONTEXTS
python3 proof/frama-c/codebase/verify_mib_oid_decode_context.py --run FRESH --out FRESH_ACTUAL_CONTEXT --actual-helper
~~~
