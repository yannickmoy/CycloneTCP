# MAC, UDP and DNS table initialization

[Evidence](table-initializers-results.json), [annotation patch](table-initializers-annotations.patch).

**ethInit, udpInit and dnsInit each remain open at 6/10 independent goals.** The four remaining obligations concern the initialized-byte postcondition, zero-byte postcondition, byte frame and memset destination validity. Typed reports incompatible structure-to-byte pointer casts. Region aborts in the string axiomatic model with “Attempt to load int without region”, without a proof report. No alternate model is adopted.

Each contract requires a valid containing object, without requiring any old field or padding to be initialized. It specifies that every byte in the selected table is zero and initialized, that the result is NO_ERROR, and that no other storage changes. Byte frames intentionally include table padding. Header contracts retain only termination/exit clauses because the containing types are incomplete there. Enabled profiles include Ethernet/LLC, UDP, and all DNS-cache consumers selected by the runner.

Each caller performs three calls: on unwritten storage, after filling only the table with arbitrary bytes, and on the already initialized table. All 29 selected properties and four supplemental goals pass per caller, including all 12 assertions. The six target From clauses validate. These stated-context results do not resolve the independent memory-model gap or establish an unrestricted combined certificate.

ASan/UBSan pass 9,219 calls, 3,073 per target. The tests cover all 256 constant and patterned byte seeds, three object-array slots, repeated calls and an unwritten-table call. A byte loop supplies the expected zero table; full-array comparisons check every untouched object byte, table padding and neighboring objects. Native table sizes are 240, 640 and 1,344 bytes respectively.

Three negative controls falsely claim that a neighboring, unwritten field becomes initialized. Each is rejected as Invalid or unreachable, while the other eleven caller assertions remain Valid. The supplemental WP goal reports still show 4/4: acceptance must therefore examine the complete property report, not only WP's goal count. The false assertions are isolated and never adopted.

The existing local memset contract and generated termination/exit defaults remain library assumptions. No actual libc implementation is proved. Generic alignment/function-pointer limitations and structure-to-byte warnings are retained. Native caller builds, token/preprocessing equality, stable hashes, 31 policy tests and 14 feature tests pass. No executable statements or installed models changed; all three reviewed flags remain false.

Replay from CycloneTCP into a fresh output directory:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/table-initializers-selection.json --out FRESH --jobs 2 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
~~~

Companion drivers are verify_table_initializers_{context,dependencies,native,native_contexts}.py with --run FRESH --out FRESH_MODE. Exact Region and negative-control commands are preserved under out-table-initializers-next.
