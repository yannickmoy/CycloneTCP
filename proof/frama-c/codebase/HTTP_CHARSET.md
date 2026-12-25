# HTTP charset: WP goals closed, dependency check and semantic defects remain

[Evidence](http-charset-results.json), [annotation patch](http-charset-annotations.patch), [caller replay](verify_http_charset_context.py), [native comparison](verify_http_charset_native.py).

httpCheckCharset closes **81/81 scheduled independent WP goals** and **22/22 supplemental caller goals**. The caller report has 99 Valid properties and one Unknown From clause. The function therefore remains **unregistered as a complete contract proof**. The certified WP properties are runtime safety, termination, no memory writes, the two-result domain, successful empty input and OCTET selection, and rejection of nonempty input with a zero mask. They do not assert correct classification for every HTTP charset.

Two semantic discrepancies are reproduced in the actual body. A one-byte NUL is accepted under HTTP_CHARSET_TCHAR because strchr also finds a string's terminating NUL. A space is accepted under HTTP_CHARSET_VCHAR because isprint includes space. NUL is excluded by the [HTTP token grammar, RFC 9110 section 5.6.2](https://www.rfc-editor.org/rfc/rfc9110.html#section-5.6.2); visible characters start at 0x21 in [RFC 5234 appendix B.1](https://www.rfc-editor.org/rfc/rfc5234.html#appendix-B.1). The two production call sites found in http_client_misc.c use HTTP_CHARSET_TEXT, so these examples do not establish failure of those callers or network reachability.

Native GCC with address/undefined-behavior sanitizers executes **1,310,723 actual calls** in the explicitly selected C locale. It covers every byte and all 1,024 low charset masks with four high-bit patterns (1,048,576 calls), every two-byte sequence with four masks (262,144 calls), and three empty-storage cases. The single-byte RFC comparison records **768 mask-combination mismatches: 512 from NUL/TCHAR and 256 from space/VCHAR**. All cases match the documented current-body behavior, and inputs remain unchanged. This is two discrepancy classes, not 768 distinct defects. Other locales, all high-bit combinations and arbitrary long strings are not exhaustively tested.

The contract retains the full size_t length and uint_t mask domains, requiring a readable initialized input span. Empty NULL, one-past and unwritten inputs are allowed. The source converts each char to uint8_t before passing it to ctype, establishing the allowed argument domain. There is no input-count cap or artificial separation requirement.

Six external specifications remain assumptions: iscntrl, isprint, isalpha, isdigit, isxdigit and strchr. Their actual libc bodies are not proved. The record pins the installed ctype header and existing local string model, and retains warnings about generated default termination/no-exit clauses. No implicit memory-separation, incompatible-cast, union or flexible-array warning is accepted. The proof does not certify locale-specific libc behavior.

Four additional loop invariants preserve initialized input, zero-iteration status and the OCTET/zero-mask properties. One checked body assertion retains the OCTET bit in the computed mask. The remaining preservation goal reduced to a zero bitwise intersection whose operands both have bit zero set. The built-in Wp.bitwised tactic decomposes that equality at the reviewed 32-bit width; both resulting subgoals close with Qed. No axiom or admitted fact was added. A redundant intersection assertion and an unsuccessful seven-cut experiment were not retained.

From analysis reports a dependency on the immutable punctuation literal used by strchr. The declared input-byte, pointer, length and charset dependencies remain Unknown under that analysis. Attempts to express the literal as a dependency location were rejected by the ACSL parser (logic arrays are not C pointer locations); no unsupported syntax or assumed dependency repair was retained. WP does not validate From relations, so green WP counts do not close this issue. The 18 caller assertions have 13 direct Eva successes and five remaining assertions closed by WP; the lone final Unknown property is the From clause.

The annotations add one primary contract and matching header copy with two input requirements, four postconditions, one From clause, unconditional termination and no exit. Existing loop frame/variant annotations are retained. The final function has six loop invariants and one new checked assertion. Native preprocessing equivalence, caller types, exact goal schedules, unchanged-input checks, 29 policy tests and nine feature tests pass. No executable C or installed model changed.

Possible implementation corrections are to exclude NUL before the punctuation lookup and assign VCHAR only to bytes 0x21 through 0x7E while retaining space in TEXT. Neither correction has been applied or certified.

Replay from the CycloneTCP root into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/http-charset-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_http_charset_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_http_charset_dependencies.py --run FRESH --out FRESH_DEPENDENCIES
python3 proof/frama-c/codebase/verify_http_charset_native.py --run FRESH --out FRESH_NATIVE
~~~
