# Interface and host name setters

[Evidence](net-name-setters-results.json), [annotation patch](net-name-setters-annotations.patch).

**netSetInterfaceName remains open at48/50 independent goals; netSetHostname at47/50.** Each includes seven runtime/initialization checks. The missing obligations concern copied-byte initialization/equality, with the hostname terminator also open. Final caller replays reach21/27 and20/27 goals respectively; each has two valid and two Unknown From clauses. Both functions remain unreviewed and unaccepted. The actual netLock/netUnlock/no-RTOS mutex chain independently passes12/12 closure goals; its two empty mutex bodies are dependency checks, not new meaningful production-function successes.

NULL interface or name returns INVALID_PARAMETER without pointee reads. A non-NULL input name must be an initialized readable string; an overlong name returns INVALID_LENGTH before reading the interface, so a one-past/unreadable interface is retained on that path. Success requires writable interface storage and an initialized valid context pointer, writes exactly the source prefix including NUL, and leaves the suffix/other objects unchanged. Source/destination separation is required only for the actual strcpy region; same-container inputs in a different member remain allowed. Capacities are8 and24 in the reviewed profile. Contracts retain full size_t string lengths and all byte values; no executable code changed.

The local strcpy contract promises strcmp equality but lacks an initialized-output guarantee and explicit byte correspondence. With an ordinary one-second portfolio both targets reach47/50. An isolated extra initialization postcondition yields48/50; adding explicit copied-byte equality yields50/50 for each. Those added libc postconditions are assumed diagnostic contracts, not proved implementations, and are not adopted. The maintained model remains unchanged. Standard strlen/strcpy models and Frama-C-generated exits/termination clauses remain external assumptions.

Default Eva integer-set precision loses the nonzero hole when values1..255 are cast to signed char. It consequently invents an early NUL in the overlong input and reaches an invalid one-past-interface path. Ilevel256 retains all255 nonzero values without narrowing input data and removes that spurious invalid path. Two initial Memory caller runs time out at120 seconds and are preserved. The maintained companions use ilevel256 and an ordinary two-second portfolio, explicitly substituting and hashing the maintained callers. A one-past char array replaces an unnecessary ignored struct-to-byte pointer cast on the NULL-interface test. The independent source/header/model inputs are unchanged.

The remaining success-path From clauses are obstructed by strlen's unbounded source-region summary. Callwise dependencies include the rest of the interface object when the name comes from its other member. An isolated clone changes only strlen's indirect source range from s[0..] to s[0..strlen(s)]; all four From clauses then validate for each setter. This stronger library summary is not adopted or treated as a proved strlen implementation. Companion string axioms in the clone are byte-identical to the original.

ASan/UBSan pass56,840 actual calls:20,228 interface-name and36,612 host-name operations. Controls cover every byte value, lengths0..capacity+2, every NUL position, NULL errors, unreadable interfaces on length errors, fresh output, and disjoint source/destination members within the same interface. Complete interface/context/source snapshots match the separate copying oracle. Native calls use the actual pinned no-RTOS lock bodies. Separate formal negative controls reach a successful copy then reject the false claim that the untouched interface ID changes; no earlier unproved ID assertion is used.

The29 maintained caller assertions per function cover NULL/length paths, copied prefix/initialization/NUL at lengths0,1,capacity-1,capacity, unwritten suffixes, other-member source, arbitrary ID and context/mutex frames. Remaining Unknown and Partially proven properties are retained in the evidence instead of equating partial caller success with a complete proof. RTOS implementations outside the no-RTOS guard are not certified.

Native caller type checks, executable preprocessing equality, frozen hashes,31 policy tests,14 feature tests and exact helper/diagnostic schedule integrity pass. No installed or maintained libc model, executable C or feature selector changed. Historical evidence remains bound to its original inputs.

Replay from CycloneTCP into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/net-name-setters-selection.json --out FRESH --jobs 2 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
~~~

Companions: verify_net_name_setters_{context,dependencies,native,native_contexts,helpers}.py with --run FRESH --out FRESH_MODE. Exact failed, precision, negative and isolated-library commands remain under out-net-name-setters-next.
