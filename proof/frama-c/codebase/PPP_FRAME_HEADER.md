# PPP frame header parser

[Evidence](ppp-frame-header-results.json), [annotation patch](ppp-frame-header-annotations.patch).

The maintained source replay passes **59/59 WP goals**, including30 runtime/initialization checks. The constructed combined callers pass **17/17 WP goals**, with **637 selected properties Valid**, all156 caller assertions Valid and all3 dependency clauses Valid. Context acceptance is qualified to these callers. **Independent acceptance remains false** because a deliberate memory-model counterexample is accepted by Typed.

The counterexample uses a legal unsigned-byte view of a uint16_t output object. Original bytes2,0 decode to protocol512, changing the first byte to0 on the reviewed x86_64 profile. An isolated extra postcondition falsely promises that this input byte stays2; Typed proves it1/1 with Qed. The actual parser changes2to0 under ASan/UBSan. The same false frame assertion is rejected by Eva in the concrete alias caller, while the genuine decoding/alias assertions validate. No separation requirement was added to exclude the valid alias, and the false postcondition is never adopted. This limits the model-based universal claim; it is not a parser defect or a cryptographic-security finding.

The function is a leaf. Contracts preserve empty/truncated inputs with NULL or read-only output, the complete size_t length domain, and input/output aliases. They require only bytes actually read, at most four, even when length isSIZE_MAX. The initial address/control inspection can read a second byte even when the protocol ultimately occupies one byte; the read-prefix logic accounts for that. A one-byte header beginning with an odd byte other than255 needs no readable suffix. Protocol-byte parity is implemented exactly: the parser accepts an even second byte in an uncompressed field. The protocol is initialized only on success, and untouched on error. Production executable C is unchanged.

The initial source run passed52/54; explicit header-offset and byte-shift facts closed both goals. A complete uint8 range tactic proves the shift fact with258/258 subgoals, including both out-of-range branches. Three more checked facts expose the0or2 offset and promoted-byte bounds needed by the saved-Eva proof. The printed former context obligation lacked an explicit bound for its second protocol byte. All five body assertions are proved. No new axiom or installed-model change is used; tactic logs are tool-generated replay evidence, not an independently checked certificate.

Unpartitioned arbitrary-input callers left all3 From clauses Unknown; increasing branch history alone did not help. Six disjoint caller classes cover every four-byte pattern: first byte even; odd below255;255 with second byte0..2;255 with second byte4..255;255,3 followed by an odd byte;255,3 followed by an even byte. Other bytes remain unrestricted. Separate calls at each length0..4 validate the dependency regions. Specific NULL/readonly errors, a SIZE_MAX one-byte input and a word/byte alias are retained. This bounded entry context does not establish every contract-admitted heap, length or alias. A separate exact-alias context also passes12/12 with62Valid and11Dead properties; Dead branches are not counted as successes.

ASan/UBSan pass **2,490,378 actual calls**, using a multiplication/remainder reference: exhaustive direct and prefixed protocol-byte pairs, lengths0..5, offsets0/1/3,131072 legal alias cases, exact1/2/3/4byte allocations with advertisedSIZE_MAX length, fresh output, read-only errors and full input/output frames. Positive controls validate both disjoint and aliased results; independent negative entries reject a false decoded value and a false alias frame with valid call preconditions. Strict native caller typing, token/preprocessing checks, frozen-input checks,31 policy tests and14 feature tests pass.

The unannotated caller baseline had60Valid properties. Initial failures and later diagnostics are retained: missing explicit array-to-pointer conversion in ACSL caller arguments; an overlay header hidden by an earlier include; a diagnostic expecting command.json where the main runner records command.txt. None is reported as a successful proof. The final source/profile is out-ppp-frame-header-third, PPP enabled on the no-RTOS x86_64 profile. The registry entry remains unreviewed because independent acceptance is false.

Replay from CycloneTCP into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/ppp-frame-header-selection.json --out FRESH --jobs 2 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_ppp_frame_header_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_ppp_frame_header_dependencies.py --run FRESH --out FRESH_DEPENDENCIES
python3 proof/frama-c/codebase/verify_ppp_frame_header_native.py --run FRESH --out FRESH_NATIVE
python3 proof/frama-c/codebase/verify_ppp_frame_header_native_contexts.py --run FRESH --out FRESH_NATIVE_CONTEXTS
~~~
