# IPv4 decimal string parsing

`ipv4StringToAddr` remains open: **73/81 independent Typed goals**, including 28/32 runtime checks. Production C and headers are unchanged. Its historical Bytes registration was untrusted; the registry now selects Typed and marks the function unreviewed. A fresh main replay of the original contract passes 123/132 goals, including 28/32 runtime checks, and is recorded separately from the isolated candidates.

The general candidate retains a readable initialized NUL-terminated source, writable IPv4 destination and source/output separation. It promises only the two actual result codes and initialized output bytes on success. Dependencies include prior destination contents because errors can leave bytes unchanged; both target dependency clauses validate. Destination initialization is not required.

The cursor/base relation, terminator invariant and checked increment bounds now validate. Eight goals remain open around casting the IPv4 word to bytes, initialized output prefixes, and frames. An explicit byte-view contract passes 71/81 and leaves the representation problem unresolved. The intermediate refinements and their open assertions remain preserved.

The bounded caller validates all 52 general or 65 byte-view call preconditions. Its interval-valued last digit retains an unresolved relational assertion; a separate caller enumerates all ten values without shrinking that digit domain, validates all 28 genuine assertions and both dependency clauses, and passes 12/13 goals with the loop frame still open. Caller evidence does not close the independent memory-model gaps.

**A nondigit first-byte scope passes 63/63**, including all 32 runtime checks, and its full caller passes 15/15. It needs only one readable initialized byte outside ASCII 48..57. The source need not be NUL-terminated and the output may be NULL or read-only. The checked branch exclusion is specific to this scope; its zero loop variant is vacuous because the loop always breaks immediately.

**532,751 original-parser calls pass ASan/UBSan**, checking error codes, partial writes, complete initialized output frames and input preservation. Cases include large component values, every byte value at 13 positions, malformed strings and up to 1,024 leading zeros. A further 738 calls exhaust all 246 nondigit first bytes with one-byte heap sources and unused outputs.

Eight strict callers, three false postconditions, a removed-guard control, a negative loop variant, actual-body/token/preprocessing checks, 31 policy tests and 15 feature tests complete the recorded checks. All frozen input hashes are unchanged; installed models were not edited.

[Evidence](ipv4-string-parse-results.json), [registry patch](ipv4-string-parse-registry.patch). Candidate annotation patches describe isolated views and were not applied to production.

~~~sh
python3 proof/frama-c/codebase/verify_ipv4_string_parse.py --run proof/frama-c/codebase/out-ipv4-string-parse-baseline --mode word --out FRESH_WORD
python3 proof/frama-c/codebase/verify_ipv4_string_parse.py --run proof/frama-c/codebase/out-ipv4-string-parse-baseline --mode bytes --out FRESH_BYTES
python3 proof/frama-c/codebase/verify_ipv4_string_guard.py --run proof/frama-c/codebase/out-ipv4-string-parse-baseline --mode guarded --out FRESH_GUARD
python3 proof/frama-c/codebase/verify_ipv4_string_parse_native.py --run proof/frama-c/codebase/out-ipv4-string-parse-baseline --out FRESH_NATIVE
python3 proof/frama-c/codebase/verify_ipv4_string_guard_native.py --run proof/frama-c/codebase/out-ipv4-string-parse-baseline --out FRESH_GUARD_NATIVE
~~~
