# Repaired IGMP/MLD name lookups

Local self-reviewed investigation; reviewed/accepted/certified=false. No main integration or source modification.

Both actual repaired size_t loops have unconditional termination under the unchanged public C/H contracts. Independent primary WP: IGMP26/26 and MLD26/26. The loop bound is size_t, with no UINT_MAX precondition and no variant-with-terminates option.

Scope: readable full table, initialized value fields, and only the earliest matching name pointer initialized as NULL/object pointer. Returned pointee need not be readable. Empty NULL/one-past/unwritten tables, duplicate later uninitialized name pointers, readonly tables and object aliases remain admitted. Suffix value initialization is still a stronger-than-minimal public requirement.

Actual schedules (no merged total):

- primary/igmp-independent: 26/26, RTE 11/11
- primary/mld-independent: 26/26, RTE 11/11
- evidence/igmp-caller-wp: incomplete/missing; raw diagnostics retained
- evidence/igmp-combined: 14/14, RTE 0/0
- evidence/igmp-false-wp: 26/27, RTE 11/11
- evidence/mld-caller-wp: incomplete/missing; raw diagnostics retained
- evidence/mld-combined: 11/14, RTE 0/0
- evidence/mld-false-wp: 26/27, RTE 11/11

Control outcomes, source/exit/alarm bindings and ineffective cases are in control-review.json. False WP is classified only by the named false_control goal. Native empty-return assertions provide finite witnesses, not a proof of all permitted heaps.

Native: 528 actual calls per family per original/candidate view (2,112 total), including real static tables, first duplicate, NULL, one-past, unread pointee, self-alias and readonly cases; four expected assertion aborts. Whole included translation units compile strictly and run under ASan+UBSan. Full native preprocessing is byte-identical between original and candidate views and independently token-checked. No backend or logger substitute. Unused logging services are discarded by the linker.

The caller fixtures are constructed finite callers; they do not prove actual logging APIs. Eva, modular caller WP, saved-Eva combined WP and finite From are separate records. Full seven-column CSV rows/status/multiplicity and every raw argv/report remain available.

Primary/evidence/native captures include generated config and Why3 configuration, actual argv and full source/models/header roots. Baseline command.txt/native-command.txt templates were not individually listed as extra inputs in these three historical captures; their generated original bytes and actual executed argv are retained in the sealed baseline and phase logs. They are explicitly captured in final reader/audit phases. No retroactive template freeze claim. Static fallback model uses wp-init-const; no runtime/library/compiler binary trust theorem.

All installed Frama-C/Why3 share files, native compiler/system headers and resolved tools are frozen; this is not a complete OS/shared-library image. Policy31 and feature15 tests passed under a contemporaneous capture. Historical setup driver version and its explicit Why3-load command correction are retained byte-for-byte.

Portable replay and strict read-only fresh-output validator are in tmp/repaired-name-lookups. New template inputs should all be passed explicitly to the outer wrapper; old capture omission is not erased. No new code finding; existing repair: fixes/igmp-mld-multicast-boundaries.
