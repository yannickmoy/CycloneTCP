# LLDP management-address TLV decoding

[Evidence](lldp-mgmt-decode-results.json), [annotation patch](lldp-mgmt-decode-annotations.patch).

**lldpDecodeMgmtAddrTlv remains unproved and unregistered.** Independent WP passes28/40 goals, including20/27 runtime checks. The original combined caller passes10/20, with123Valid,12Unknown and2partially proven selected properties; all3 From clauses remain Unknown there. A separate, more precise **Eva/From caller validates all2148 selected properties**, including895caller assertions and all3 From clauses. That bounded result is explicitly separate from the independent theorem.

The contract requires only bytes actually read: byte0 when length>=2, then bytevalue[0]+6 when the management-address length is1..31 and the second header fits. No other header or payload bytes need initialization. Fullsize_t lengths, includingSIZE_MAX, remain allowed. Short input may beNULL. Either output may beNULL even on success; outputs need be writable only on success, so read-only error outputs remain valid. There is no input/output separation requirement and no new length/capacity bound. The decoder only checks advertised length; returned pointers do not establish that an OID payload allocation exists.

Both output stores occur after parsing. If output objects overlap, the second store wins; the first-output exact-pointer post therefore applies only when the second output isNULL or separate. Input bytes may also overlap pointer output storage, so decoding and offsets use the original input. The byte-array framing is not falsely promised to remain unchanged under those aliases.

A native legal unsigned-byte view of a pointer output object starts with byte1 and a zero OID length. Successful decoding writes the returned pointer over that object, changing its first byte. An isolated extra postcondition falsely promises preservation of that byte, yet Typed proves it1/1 withQed. The false property is never adopted. This exposes the model's inability to cover the contract-admitted byte/pointer alias; independent acceptance would remain false even if ordinary goal counters closed. Packed byte-to-structure casts also hide address relations, leaving status, exact pointers, initialization, access and conditional frames open. No alternate model or axiom is adopted.

The original caller ranges over both length bytes and separate advertised lengths0,1,2,7,8,9,38,166,SIZE_MAX. Its joins lose variable-offset relations. The expanded caller has separate first-byte cases0..31 plus the full invalid32..255 range, retaining every OID length byte and all nine advertised length sites. Only the two actually read bytes are initialized. All895 assertions validate in Eva, including exact statuses/pointers and unchanged error outputs. Additional controls cover fresh outputs, optionalNULL outputs and read-only short errors. The input/output blocks in this caller are separate, so its successful result does not cover general aliases.

WP generation over the large expanded caller timed out before producing a report. A target-only diagnostic then generated zeroJSONgoals because Eva had already validated the selected target properties; its console2/2 bookkeeping is not counted as a proof schedule. The maintained partitioned replay intentionally runs only fresh Eva/From, audits every selected property and separately type-checks its native caller. It reports no independent or combined WP theorem. The original combined replay and its unresolved goals remain available.

ASan/UBSan pass **2,625,671 actual calls**, including the separate model counterexample. An arithmetic byte oracle covers all65536 pairs of length octets, ten length choices and all four optional-output combinations. Additional cases use3999 allocations ending exactly after the second read byte with intervening bytes unwritten and no OID payload,225 one-byte malformed inputs, read-only errors, an input/output byte alias and overlapping union pointer outputs. The reviewed native profile is x86_64, with packed header sizes2and6. Sanitizers do not prove initialization; the fresh Eva caller checks it.

Positive controls validate real decoding and reject an incorrect returned pointer with all call preconditions Valid. Native caller types, source/preprocessing equivalence, frozen input checks,31 policy tests and14 feature tests pass. The first attempt failed parsing because an obsolete declaration contract preceded the inserted global logic block; it was removed before proof. No executable C changed, and C/header contract copies are checked equal.

Replay from CycloneTCP into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/lldp-mgmt-decode-selection.json --out FRESH --jobs 2 --prover-jobs 2 --timeout 1 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_lldp_mgmt_decode_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_lldp_mgmt_decode_dependencies.py --run FRESH --out FRESH_DEPENDENCIES
python3 proof/frama-c/codebase/verify_lldp_mgmt_decode_eva_context.py --run FRESH --out FRESH_EVA_CONTEXT
python3 proof/frama-c/codebase/verify_lldp_mgmt_decode_native.py --run FRESH --out FRESH_NATIVE
python3 proof/frama-c/codebase/verify_lldp_mgmt_decode_native_contexts.py --run FRESH --out FRESH_NATIVE_CONTEXTS
~~~

Independent/original combined failures remain expected; the separate partitioned Eva replay succeeds.
