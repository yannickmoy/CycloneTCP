# MIB IP-address comparison

[Evidence](mib-ip-compare-results.json), [annotation and replay patch](mib-ip-compare-annotations.patch).

`mibCompIpAddr` remains **unproved generally: 43/51 independent WP goals**. A separate length-only specialization passes **28/28**, covering all unequal `size_t` lengths and equal zero lengths. Production executable C is unchanged.

The general contract requires readable, initialized length fields. Only equal nonzero lengths require the exact byte ranges read by the implementation, beginning at `sizeof(size_t)`. No IPv4/IPv6 size bound, writable-input requirement or separation requirement is introduced. Self comparisons and read-only inputs are retained; unequal and zero-length comparisons need no initialized payload. Both declaration and definition specify exact length-order results and payload zero-equivalence. The existing external `memcmp` specification remains an assumption; its implementation and generated termination/no-exit clauses are not independently certified.

The eight open goals comprise two pointer-value checks, return initialization, four `memcmp` validity/initialization preconditions and payload zero-equivalence. Printed obligations show that Typed hides the unsupported structure/byte casts as unrelated values. The recorded caller proves **6/11** supplemental goals, with **112 Valid, 5 Unknown and 2 Partially proven** properties. Its four From clauses validate after replacing indirect-only payload dependencies with the direct byte dependencies reported by From. General acceptance remains false.

The length-only specialization uses annotation views with identical executable tokens and full native preprocessing. It passes 28 goals including runtime checks. Its caller preserves full-width unequal lengths, zero/self/read-only cases and uninitialized payload; six genuine assertions, 25 caller preconditions and its From clause validate. A deliberately false result assertion is rejected, and an independently false result-17 postcondition remains unproved. Warnings from the unreachable payload branch remain in raw logs; this specialization does not certify active byte casts.

**3,342,398 ASan/UBSan calls** pass an unsigned-byte ordering oracle and whole-object frame checks. Coverage includes exhaustive byte pairs, lengths 0–16, full-width unequal length boundaries, read-only and self inputs, and partly initialized payload. Two strict native caller checks and the 31 policy/15 feature tests pass. Native ordering evidence does not establish a general formal sign theorem for `memcmp`.

Replay from CycloneTCP using `PROFILE=proof/frama-c/codebase/out-mib-ip-compare-second`, with fresh output directories:

~~~sh
python3 proof/frama-c/codebase/verify_mib_ip_compare_context.py --run PROFILE --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_mib_ip_compare_lengths.py --run PROFILE --out FRESH_LENGTHS
python3 proof/frama-c/codebase/verify_mib_ip_compare_native.py --run PROFILE --out FRESH_NATIVE
python3 proof/frama-c/codebase/verify_mib_ip_compare_native_contexts.py --run PROFILE --out FRESH_TYPES
~~~

Independent runner selection: `mib-ip-compare-selection.json`. Exact commands, tool versions, frozen hashes, earlier attempts and negative controls are retained in the evidence. Each of the two matching contracts has eight requires clauses, four behaviors/assumes/From/ensures clauses, and termination, no-exit, completeness and disjointness clauses.
