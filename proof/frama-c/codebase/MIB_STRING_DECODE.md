# MIB octet-string and string decoding

[Evidence](mib-string-decode-results.json), [annotation patch](mib-string-decode-annotations.patch).

General independent proofs remain incomplete: **mibDecodeOctetString55/83 (12/17RTE)** and **mibDecodeString11/14 (3/5RTE)**. Both remain unreviewed. The octet decoder now proves all loop bounds, frame, and conditional variant obligations. Remaining goals require reached input/output validity and initialization facts; the string wrapper also retains modular returned-length initialization, terminator validity and frame gaps. The two readable/initialized cursor preconditions are necessary entry requirements, not a sufficient complete safety contract.

Termination is claimed only for explicit lengths, implied capacities at most UINT_MAX, or an already-empty cursor. The 32-bit loop index and 64-bit size_t lengths are retained. The first printed variant goal lacked the conditional termination hypothesis; the runner's existing variant_with_terminates option supplies it. The empty-input invariant handles full-capacity empty calls. Larger nonempty implied capacities are not excluded from the input domain, but have no termination guarantee here. No nontermination defect is claimed.

Actual-body general callers prove18/19 and19/20 goals, with230/222Valid properties and one Unknown each. All72 caller assertions and14 existing OID-helper From instances validate. The sole remaining property in each caller is the actual oidDecodeSubIdentifier exact decoded-value postcondition. Complete call-chain acceptance remains false. No target From clause was invented for the variable partial-output region.

The explicitly specialized **empty implied branch** proves79/79octet goals. The string specialization proves18/19modular goals, with only local returned-length initialization open; retaining and inlining the actual octet body proves99/99string goals. These proofs preserve full bodies and runtime checks and require only a readable initialized empty cursor plus writable length/terminator storage. Unused OID/data arguments can be NULL; the cursor can be read-only. Directly redirected C/H overlays have identical executable tokens and native preprocessed output. This is an empty-branch result, not a universal nonempty proof. The retained string-to-byte cast warning is recorded; the empty branch never accesses the octet data pointer.

Empty caller checks pass161Valid properties and18assertions;46Dead properties belong to unreachable body paths and are not counted as positive checks. Signed modes are split into positive/negative intervals. Caller families cover arbitrary cursor with zero bound, arbitrary bound with SIZE_MAX cursor, full capacities, read-only cursors and output/cursor aliases. An earlier fully relational caller was too imprecise in Eva and remains archived; these endpoint families do not claim every relational pair. Independent empty-branch proof supplies the broader contract result.

ASan/UBSan pass **4,028,262 actual calls**,2,014,131 per function. An arithmetic base128 oracle and whole-object byte frames cover every two-byte input, explicit/implied modes, zero/exact/insufficient capacities, malformed/truncated/overflow encodings, cursor and capacity extremes, in-place/offset output, cursor-byte/output-length overlap, pos/dataLen alias, NULL unused outputs, read-only error cursors and fresh outputs. The decoder advances the cursor before checking byte range/capacity; error paths can preserve earlier partial output. Error does not imply an unchanged output-length object when it aliases output storage. The string wrapper writes its terminator only on success, including an empty success with capacity0; callers must provide that terminator byte. Existing sampled MIB callers allocate MAX+1, so no generic caller off-by-one defect is asserted.

Two negative controls prove three real error/cursor/frame assertions each and reject false initialization of untouched output. Strict native caller typing, executable-token/preprocessing checks, frozen-input checks,31policy tests and15feature tests pass. No executable C, library model or axiom changed. The automated first octet attempt timed out; its logs are retained, alongside all corrected parser/checker attempts.

Replay from CycloneTCP into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/mib-string-decode-selection.json --out FRESH --jobs 2 --prover-jobs 2 --timeout 1 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_mib_string_decode_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_mib_string_decode_native.py --run FRESH --out FRESH_NATIVE
python3 proof/frama-c/codebase/verify_mib_string_decode_native_contexts.py --run FRESH --out FRESH_TYPES
python3 proof/frama-c/codebase/verify_mib_string_decode_empty.py --run FRESH --out FRESH_EMPTY
python3 proof/frama-c/codebase/verify_mib_string_decode_empty_body.py --run FRESH_EMPTY --out FRESH_EMPTY_BODY
python3 proof/frama-c/codebase/verify_mib_string_decode_empty_context.py --run FRESH_EMPTY --out FRESH_EMPTY_CONTEXT
~~~

The main runner and general caller checker report the unresolved goals. The empty modular report deliberately retains its one open initialization goal; use the separate actual-body result for the string specialization.
