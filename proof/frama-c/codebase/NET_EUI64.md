# EUI-64 setter

[Evidence](net-eui64-results.json), [annotation and replay patch](net-eui64-annotations.patch).

`netSetEui64` remains **unproved independently: 29/30 goals**. Its exact return and byte-copy postconditions pass, but `typed_netSetEui64_copy_ensures_2`, whole-object initialization after structure assignment, remains open. The actual no-RTOS lock and mutex bodies pass **12/12** helper goals. Typed union warnings remain visible; no memory-model acceptance is inferred from these counts.

The contract now guards requirements by both arguments being non-NULL, allows exact self-copy, permits a read-only context and requires only fields actually accessed. Invalid paths preserve unused/unwritten and one-past arguments. Active structure assignment requires exact source/target equality or disjoint objects; no arbitrary partial-overlap guarantee is added. Declaration and definition match. Executable C is unchanged.

The maintained mixed caller retains **19/20** WP goals and **104 Valid, 5 Partially proven, 1 Unknown** properties. Separating invalid arguments, ordinary copy, self-copy and read-only-context cases gives **91/91** WP goals, **259 Valid and 14 Dead** properties, **21 genuine assertions Valid**, and **7 repeated From instances Valid** across those cases. These are stated constructed contexts, not a proof over all permitted heaps. A negative control validates three genuine copy/frame assertions and rejects a deliberately false byte value; all fourteen caller preconditions are Valid.

A minimal Eui64 structure-copy control reproduces the independent initialization gap at 4/5. Disabling initialization filtering does not close it; havoc and unfolded-assigns alternatives do not improve the complete result. Region aborts in unsupported string-logic regions. No model or installed library was changed. Raw failures, printed goals and commands are retained.

**524,295 ASan/UBSan calls** pass: byte copies, exact self-copy, constant and embedded sources, read-only context, NULL and unused one-past arguments, and complete interface/context/source frames. Five caller variants pass strict native typechecks. The 31 policy and 15 feature regression tests pass. Native checks supplement the remaining formal gap.

Replay from CycloneTCP using `PROFILE=proof/frama-c/codebase/out-net-eui64-second`, with a fresh output directory for each command:

~~~sh
python3 proof/frama-c/codebase/verify_net_eui64_helpers.py --run PROFILE --out FRESH_HELPERS
python3 proof/frama-c/codebase/verify_net_eui64_context.py --run PROFILE --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_net_eui64_partitioned.py --run PROFILE --out FRESH_PARTITIONED
python3 proof/frama-c/codebase/verify_net_eui64_native.py --run PROFILE --out FRESH_NATIVE
python3 proof/frama-c/codebase/verify_net_eui64_native_contexts.py --run PROFILE --out FRESH_TYPES
~~~

Independent runner selection: `net-eui64-selection.json`; exact arguments, tool versions, frozen input hashes and diagnostic commands are linked in the evidence. The target remains `reviewed: false`.
