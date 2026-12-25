# SNTP/TFTP field functions

[Evidence](sntp-tftp-fields-results.json), [annotation patch](sntp-tftp-fields-annotations.patch).

Five functions pass **70/70 independent WP goals** and are registered: sntpClientSetVersion (20), sntpClientSetTimeout (13), sntpClientBindToInterface (13), sntpClientGetKissCode (11), and tftpClientBindToInterface (13). Caller replays close **29/29 supplemental goals and all 167 selected properties**, with no Dead properties. All fifteen From locations validate. Eva proves 40 of 46 caller assertions directly and WP closes six more.

The version setter accepts the implemented NTP versions 3 and 4, stores/initializes the selected version and rejects all other uint32 enum values without writes. The source's older descriptive comment mentions 2 or 3; the proof follows the actual comparisons. Unsupported versions do not dereference the context and permit a one-past context pointer. NULL context returns ERROR_INVALID_PARAMETER before version validation.

The timeout setter stores every uint32 timeout value, including zero and UINT32_MAX. Both interface binders store the supplied pointer, including NULL, live objects or one-past addresses, without reading or writing an interface. The kiss-code getter returns zero for NULL and otherwise returns the exact initialized uint32 field. Each setter initializes only its selected field; the getter writes nothing. Unrelated network/socket/payload fields may remain unwritten.

Native ASan/UBSan checks execute **1183744 actual calls**. Version, timeout and getter controls cover three partitions of 65536 uint32 values plus NULL companions; invalid-version controls also use a one-past context. The two binders each cover 256 object-byte patterns, four pointer choices and NULL-context companions. Complete contexts and pointed-to interface objects are compared. Formal callers additionally check initially unwritten destinations and interface objects.

Stable input hashes, executable-token/native-preprocessing equality, strict native caller checks, 30 policy tests and twelve feature tests pass. No callee, installed-model, feature-profile or executable C change was required. No selected incompatible-cast, union or implicit memory-model hypothesis warning is reported; the selected functions contain no packed access or indirect call.

Replay from CycloneTCP into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/sntp-tftp-fields-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_sntp_tftp_fields_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_sntp_tftp_fields_dependencies.py --run FRESH --out FRESH_FROM
python3 proof/frama-c/codebase/verify_sntp_tftp_fields_native.py --run FRESH --out FRESH_NATIVE
python3 proof/frama-c/codebase/verify_sntp_tftp_fields_native_contexts.py --run FRESH --out FRESH_TYPES
~~~
