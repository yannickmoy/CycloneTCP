# NTS negotiation-record parsers

[Evidence](nts-negotiation-records-results.json), [annotation patch](nts-negotiation-records-annotations.patch).

**ntsClientParseNtsNextProtoNegoRecord and ntsClientParseAeadAlgoNegoRecord each pass 32/32 independent goals and are registered.** Nine and ten runtime goals respectively are included; all ten From locations validate. Caller checks pass 11 + 12 supplemental goals and 248 selected properties. Their explicit signed-flag-to-byte alias setup triggers Typed cast and unsupported alignment warnings, so the combined caller result remains model-qualified. Independent target logs contain no incompatible data-pointer cast, union, implicit-separation or flexible-array warning.

Each parser reads an initialized signed flag. Any nonzero value returns ERROR_INVALID_SYNTAX without accessing the payload or changing the flag; read-only duplicate contexts and unused NULL/one-past bodies are supported. A zero flag requires writable storage and is set to TRUE before length/payload validation, including malformed first records. Exactly two bytes encode the identifier: protocol 0 or algorithm 15 succeeds, with ERROR_INVALID_PROTOCOL or ERROR_UNSUPPORTED_ALGO otherwise. Every other size_t length returns that same mismatch error and still consumes the flag. The contract does not restrict signed flags to zero/one or lengths to protocol-sized values.

Two readable, initialized payload bytes are required only for a first two-byte record. This requirement is sufficient but not minimal: C can short-circuit before reading the second byte on a high-byte mismatch. No separation requirement was added. Exact result postconditions intentionally refer to post-state bytes because an aliased flag is stored before payload reads; an old-byte formula would misdescribe the implementation. These functions perform identifier parsing and flag updates only, without invoking cryptographic operations or other callees.

The initial runs already passed all independent goals but each left the record-result From clause Unknown. Computed dependencies classified the payload as a control input. Naming the same two bytes explicitly as indirect as well as direct dependencies closed both clauses without enlarging the input region or changing requirements. Complete independent, dependency, caller and native replays were repeated, followed by a fresh registration replay. No executable C, library model or proof axiom changed.

The formal callers include 36 assertions over arbitrary signed duplicate flags, distinct 0..1 and 3..SIZE_MAX invalid-length ranges, arbitrary identifiers, accepted/mismatching/repeated records, frame preservation and flag-byte aliases. Eva validates 24 assertions directly and WP closes twelve more, subject to the caller-model qualification. Separate call sites retain the invalid-length hole precisely.

ASan/UBSan tests pass **4456450 actual calls**, 2228225 per parser. Each covers all 65536 candidate identifiers at eight independent offsets and three overlaps, both natural overlap-produced flags and forced-zero flags, then a repeated NULL-body record; three size_t partitions of invalid lengths; three signed-flag bit partitions of nonzero duplicates; and actual read-only and one-past controls. Forced-zero overlap setup overwrites source bytes and is not claimed to preserve all candidate pairs as actual aliased payloads. An independent expected context is updated before evaluating payload bytes, with complete context/input byte-frame comparisons. Native finite coverage supplements the proof.

Two strict native caller checks, token/preprocessing equality, stable input hashes, 31 policy tests and twelve feature tests pass. Unselected TLS callback-conversion warnings remain outside these call-free parser closures. Native/companion evidence uses the identical production C/H and generated configuration; only registry flags changed afterward.

Replay from CycloneTCP into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/nts-negotiation-records-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_nts_negotiation_records_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_nts_negotiation_records_dependencies.py --run FRESH --out FRESH_DEPENDENCIES
python3 proof/frama-c/codebase/verify_nts_negotiation_records_native.py --run FRESH --out FRESH_NATIVE
python3 proof/frama-c/codebase/verify_nts_negotiation_records_native_contexts.py --run FRESH --out FRESH_NATIVE_CONTEXTS
~~~
