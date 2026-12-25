# HTTP filename-extension comparison

[Evidence](http-extension-results.json), [annotation patch](http-extension-annotations.patch).

**httpCompExtension passes all 28 scheduled independent WP goals, including six runtime obligations, but remains unregistered:** its From clause and one caller assertion are unresolved. The contract proves runtime safety, termination/no exit, no memory writes, a boolean result and rejection when the uint_t-truncated filename length is smaller than the truncated extension length. It does not claim complete case-insensitive comparison correctness.

Both strings must be readable, terminated and initialized through their terminators. Empty strings, read-only strings, self-aliasing and partial overlap are allowed. There is no strlen<=UINT_MAX restriction or separation requirement. The actual conversion from size_t strlen results to 32-bit uint_t is retained; giant strings can therefore select an earlier segment or take a different length branch than a full-width suffix test.

The existing strlen and strncasecmp specifications remain external assumptions, including generated default termination/no-exit clauses; actual libc bodies are not proved. The installed strncasecmp contract states readable input spans and dependencies but has no case-folding result postcondition. A separate independent replay passes all28 goals while explicitly hashing the installed strings.h and local string-model headers before and after. No library specification or axiom is strengthened. An unselected variadic-format warning at httpSendErrorResponse is outside this call chain.

The retained caller replay passes **9/10 supplemental goals**, with 57 Valid, two Unknown and three Partially proven selected properties. The remaining goal is `typed_proofEvaGeneratedEntry_assert_pair_short`: a zero first filename byte should force FALSE against a nonempty one-byte extension, but the concrete string-length relation remains unresolved. The From clause is the other Unknown. Thirteen assertions exercise empty and arbitrary byte strings, shorter names, self/suffix overlap, read-only case variants, frames and unread allocation suffixes. Eva proves nine directly. A checked assertion that converting 1..255 to signed char remains nonzero is proved by WP and closes the initial shorter-name control. Two additional caller length hints failed to close the remaining goal; their third-run artifacts are retained and the caller file was restored byte-for-byte to the second-run version. No target precondition changed.

Matched dependency controls preserve all nonzero-octet combinations for a two-character filename and one-character extension. Direct signed-char conversion loses the zero exclusion in Eva's interval join, so eight separate sign-partition call sites preserve the same 255^3 content domain. **Tightly sized arrays validate From; arrays with unused trailing capacity remain Unknown.** Both controls pass four supplemental goals and eight Eva domain assertions. This isolates an existing strlen allocated-suffix dependency-model limitation. Earlier unpartitioned controls remain visible, including the version whose nonzero assertions were WP-proved without making Eva's interval representation precise enough.

ASan/UBSan tests execute **2097156 actual calls in the C locale**, with a separate ASCII-folding/length oracle: all65536 byte pairs, four prefixes and eight extension/overlap modes (2097152), plus four read-only controls. Complete input frames are checked. The function accepts a matching suffix without requiring a dot; the native controls preserve that behavior. Other locales and arbitrary long strings are not exhaustively tested. Three additional length-only controls demonstrate the uint32 projections around2^32; they are not executions on giant strings and are counted separately.

One strict native caller check, token/preprocessing equality, frozen hashes, 31 policy tests and twelve feature tests pass. No executable C or installed model changed.

Replay from CycloneTCP into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/http-extension-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_http_extension_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_http_extension_dependencies.py --run FRESH --out FRESH_DEPENDENCIES
python3 proof/frama-c/codebase/verify_http_extension_native.py --run FRESH --out FRESH_NATIVE
python3 proof/frama-c/codebase/verify_http_extension_native_contexts.py --run FRESH --out FRESH_NATIVE_CONTEXTS
~~~
