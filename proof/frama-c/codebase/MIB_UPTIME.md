# MIB uptime getters

[Evidence](mib-uptime-results.json), [annotation patch](mib-uptime-annotations.patch).

`mib2GetSysUpTime` and `snmpMibGetSysUpTime` each pass **12/12 independent modular WP goals** and **9/9 with the actual clock body inlined**. The clock helper passes 2/2 in each profile. **Unrestricted independent acceptance remains false** because Typed reports potentially unsound packed-union accesses. Both registry flags remain unreviewed.

The contracts require only a writable `timeTicks` member and initialized clock storage. They return NO_ERROR, initialize the uint32 output, bound it by 429,496,729, and describe its exact field frame and dependencies. There is no separation requirement, prior output initialization requirement, or requirement on the ignored object, OID, length and valueLen arguments. The ordinary no-RTOS backend maps the 64-bit clock API name to the actual uint32 clock function. Other backends retain an unresolved contract branch. No postcondition equates the output with a later read of a volatile clock.

The final actual-body callers pass **8/8 supplemental WP goals and 4,162 selected properties**, including **2,576 assertions**. All four target From clauses validate. They retain the full uint32 volatile-clock domain, fresh output and unwritten union tail, ignored unwritten/read-only/NULL length outputs, all 256 byte-fill patterns and repeated calls. The initial symbolic-pattern suffix equality remained Unknown; explicitly enumerating all 256 patterns closes it without narrowing the pattern domain. These are stated caller-context results, not universal proofs for arbitrary mixed-member storage or aliases.

ASan/UBSan pass **786,558 calls** using actual getters and the actual Common no-RTOS clock implementation. Checks cover 65,536 uint32 patterns, ten boundaries, packed offsets 0/1/3, NULL/read-only ignored length, an ignored length/output alias, fresh output, exact four-byte member storage and complete byte frames. Deterministic native quotient checks run without an asynchronous clock writer. Two negative proof controls validate success, initialization and the real bound, and reject a deliberately false bound.

For actual-body WP, a pinned temporary header removes only the clock declaration contract before inlining; no replacement clock implementation or inline statement assumption is used. Normalized-body checks confirm the call is replaced by the real body, and native preprocessing is identical. The existing clock model has no exact-return-time postcondition and was not changed.

Only the caller and companion drivers changed after the main run. The independent target C/H, contracts, model and command are unchanged; final companion commands explicitly select and hash the maintained partitioned callers. Original callers, failed suffix proof and equality-domain diagnostic are retained. Native caller typing, executable-token/preprocessing checks, frozen-input checks, 31 policy tests and 15 feature tests pass. No executable source, library model or axiom changed.

Replay from CycloneTCP into fresh directories, completing the main run before companions:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/mib-uptime-selection.json --out FRESH --jobs 2 --prover-jobs 2 --timeout 1 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_mib_uptime_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_mib_uptime_body.py --run FRESH --out FRESH_BODY
python3 proof/frama-c/codebase/verify_mib_uptime_helpers.py --run FRESH --out FRESH_HELPERS
python3 proof/frama-c/codebase/verify_mib_uptime_dependencies.py --run FRESH --out FRESH_DEPS
python3 proof/frama-c/codebase/verify_mib_uptime_native_contexts.py --run FRESH --out FRESH_TYPES
python3 proof/frama-c/codebase/verify_mib_uptime_native.py --run FRESH --out FRESH_NATIVE
~~~

The main runner still classifies both functions as unproved pending union-model review.
