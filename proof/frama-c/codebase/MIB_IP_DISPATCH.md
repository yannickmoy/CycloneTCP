# MIB IP address dispatch: scoped proofs

The general `mibEncodeIpAddr` and `mibDecodeIpAddr` contracts remain unproved and unchanged. Annotation-only views establish the following paths with actual OID helper bodies; native preprocessing and executable tokens match production.

| Scope | Independent WP | Direct RTE goals | Combined caller WP |
| --- | ---: | ---: | ---: |
| Encoder rejects first header byte | 362/362 | 199 | 24/24 |
| Decoder starts at or beyond input length | 164/164 | 100 | 7/7 |
| Encoder succeeds for unknown family | 558/558 | 217 | 14/14 |

The first two scopes guarantee no writes and the actual error result. Encoder rejection uses the actual modular capacity expression, requires only initialized readable address length and cursor, and permits unused NULL output. Empty decoding permits unused NULL input/output and a read-only cursor, including `SIZE_MAX`. Unknown-family success covers every initial length other than 4 and 16, sufficient nonwrapping capacity, and two writable output bytes separated from the writable cursor. It writes two zero bytes and advances the cursor by two. Source metadata may alias the cursor or output; payload bytes need not be initialized.

All 11 genuine caller assertions and 66 caller/builtin precondition rows pass. Three deliberately false caller assertions are rejected, and three independently wrong result postconditions remain unproved. The selected combined properties are 263 Valid, 536 Dead, and three deliberately false Invalid/unreachable. Unknown success has three Valid From clauses. Its first mixed and four partitioned callers retained an erroneous possible SELF dependency on output bytes; unfolding each one-iteration loop with `-ulevel 1` closes From with the same callers and contract. The original failed checks and dependency output remain available.

The initial successful-path candidate was 532/534: initialization of the helper's temporary byte was lost at the count loop. An independently checked initialization invariant carries it through and closes all 558 goals. The default Typed decoder introduced implicit separation from `IP_ADDR_ANY`, excluding legitimate unused/global aliases. `-wp-alias-vars IP_ADDR_ANY` removes those hypotheses; the final independent and caller replays cover those aliases. Typed union warnings from unreachable IPv4/IPv6 paths remain recorded. No byte-model repair or global model acceptance is claimed.

General source baselines remain 15/51 encoder and 19/48 decoder. Original strategy runs timed out at 120 seconds; the direct one-second portfolio produced these reports. Eva encoder baseline has 177 Valid, 12 Unknown and 65 Dead selected properties. Decoder's initial unfolded caller timed out; the same caller with folded loops completed at 160 Valid and 66 Unknown. These are investigations, not general certificates.

ASan/UBSan passes **15,554,575 actual calls**: 12,364,808 encodes and 3,189,767 decodes. An arithmetic OID oracle models branch selection before prefix writes, the IPv4 payload snapshot after prefixes, and current-byte reads for IPv6 and decoding. Cases include exhaustive initial byte pairs, capacities, malformed/valid prefixes, truncated payloads, complete 192-byte frames, overlapping address/output objects, cursor/address overlap, partially initialized unused payload, read-only errors and the actual `IP_ADDR_ANY` definition in `core/ip.c`. Native checks are finite evidence. Three exact caller files also pass strict native type checks; their final versions are byte-identical to those checked.

All 31 proof-policy and 15 feature tests pass. Tool versions match the pinned profile. [Structured results](mib-ip-dispatch-results.json) bind raw commands, reports, source/configuration hashes, diagnostics and the [replay-tool patch](mib-ip-dispatch-proof.patch).

Replay from `CycloneTCP`, using `PROFILE=proof/frama-c/codebase/out-mib-oid-decode-closure` and fresh output directories:

~~~sh
python3 proof/frama-c/codebase/verify_mib_ip_dispatch_early.py --run PROFILE --out FRESH_EARLY
python3 proof/frama-c/codebase/verify_mib_ip_dispatch_unknown.py --run PROFILE --out FRESH_UNKNOWN
python3 proof/frama-c/codebase/verify_mib_ip_dispatch_context.py --run PROFILE --proof-run FRESH_EARLY --out FRESH_EARLY_CALLERS
python3 proof/frama-c/codebase/verify_mib_ip_dispatch_context.py --run PROFILE --proof-run FRESH_UNKNOWN --out FRESH_UNKNOWN_CALLERS --unknown
python3 proof/frama-c/codebase/verify_mib_ip_dispatch_native.py --run PROFILE --out FRESH_NATIVE
~~~
