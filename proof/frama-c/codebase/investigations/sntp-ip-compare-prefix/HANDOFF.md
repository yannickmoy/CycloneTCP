# IP prefix comparator handoff

Guarded readonly prefix dispatcher: unsupported first family leaves second pointer unused, mismatches avoid payloads, matching IPv4 evaluates both scalars before helper zero/oversized checks, matching IPv6 uses prefix bytes only after bounded-length guard. Matched private C/H preserves readonly/self aliases. Measured little-endian explicit mask post; actual prefix/endian helpers retain their original contracts and assertions. General IPv6 functional/helper validity and library/model cuts are independent open boundaries. No ordinary production caller found by recorded search, no native ordinary-caller/network theorem. Exact schedule outcomes below govern claims.

Reviewed, accepted and certified are false. One checked-tactic refinement, with positive contracts/domains unchanged; no production executable/model changes.

Result `/home/moy/framac_parallel_repaired_20261228_082231/worker-sntp/result-ip-compare-prefix.json` SHA256 `03141006fad04484c57e09683147d82056505550b8e2be8f129abf76cef4619e`.
Annotation patch `/home/moy/framac_parallel_repaired_20261228_082231/worker-sntp/candidate-ip-compare-prefix.patch` SHA256 `5d9355586cfeec7ed6a5ccc0a5e3ca0ed46764a6ac5b3962e9f5be9399ec2657`.

| Schedule | Completed | Valid / goals | RTE valid / goals |
|---|---:|---:|---:|
| pilot/wp-original | True | 41 / 42 | 14 / 15 |
| pilot/wp-scoped | True | 46 / 51 | 12 / 15 |
| pilot/wp-false | True | 46 / 52 | 12 / 15 |
| pilot/wp-missing_init | True | 45 / 51 | 11 / 15 |
| pilot/wp-missing_valid | True | 45 / 51 | 11 / 15 |
| pilot/wp-missing_second | True | 44 / 51 | 10 / 15 |
| pilot/wp-missing_v4 | True | 45 / 51 | 11 / 15 |
| pilot/wp-missing_v6 | True | 45 / 51 | 12 / 15 |
| pilot/wp-behavior-ipv4 | True | 9 / 9 | 0 / 0 |
| pilot/wp-behavior-ipv6 | True | 7 / 8 | 0 / 0 |
| pilot/wp-behavior-mismatch | True | 6 / 6 | 0 / 0 |
| pilot/wp-behavior-invalid | True | 6 / 6 | 0 / 0 |
| pilot/wp-posts | True | 9 / 10 | 0 / 0 |
| pilot/wp-frames | True | 20 / 20 | 0 / 0 |
| pilot/wp-rte | True | 12 / 15 | 12 / 15 |
| pilot/wp-target-helper-requirements | True | 1 / 2 | 0 / 0 |
| pilot/wp-fixture-invalidZeroNull | True | 19 / 19 | 0 / 0 |
| pilot/wp-fixture-ipv4Zero | True | 19 / 19 | 0 / 0 |
| pilot/wp-fixture-ipv4PartialEqual | True | 19 / 19 | 0 / 0 |
| pilot/wp-fixture-ipv6Zero | True | 19 / 19 | 0 / 0 |
| pilot/wp-fixture-ipv6BitEqual | True | 19 / 19 | 0 / 0 |
| pilot/wp-fixture-ipv6ByteEqual | True | 19 / 19 | 0 / 0 |
| pilot/wp-helper-ipv4CompPrefix | True | 47 / 48 | 4 / 4 |
| pilot/wp-helper-ipv6CompPrefix | True | 45 / 49 | 18 / 18 |
| pilot/wp-helper-swapInt32 | True | 2 / 2 | 0 / 0 |
| pilot/wp-helper-ipv4-zero | True | 10 / 10 | 0 / 0 |
| pilot/wp-helper-ipv4-partial | True | 10 / 10 | 0 / 0 |
| pilot/wp-helper-ipv4-full | True | 9 / 10 | 0 / 0 |
| pilot/wp-helper-ipv4-oversized | True | 10 / 10 | 0 / 0 |
| pilot/wp-helper-ipv6-posts | True | 3 / 3 | 0 / 0 |
| pilot/wp-helper-ipv6-frames | True | 12 / 12 | 0 / 0 |
| pilot/wp-helper-ipv6-rte-and-assertions | True | 28 / 28 | 18 / 18 |
| pilot/wp-helper-null-fixtures | True | 15 / 15 | 0 / 0 |
| pilot/wp-helper-ipv6-library-requirements | True | 0 / 4 | 0 / 0 |
| pilot/wp-helper-ipv4-assertions | True | 4 / 4 | 4 / 4 |
| combined/invalidZeroNull-target | True | 19 / 19 | 0 / 0 |
| combined/invalidZeroNull-caller | True | 2 / 2 | 0 / 0 |
| combined/ipv4Zero-target | True | 19 / 19 | 0 / 0 |
| combined/ipv4Zero-caller | True | 2 / 2 | 0 / 0 |
| combined/ipv4PartialEqual-target | True | 19 / 19 | 0 / 0 |
| combined/ipv4PartialEqual-caller | True | 2 / 2 | 0 / 0 |
| combined/ipv6Zero-target | True | 19 / 19 | 0 / 0 |
| combined/ipv6Zero-caller | True | 2 / 2 | 0 / 0 |
| combined/ipv6BitEqual-target | True | 19 / 19 | 0 / 0 |
| combined/ipv6BitEqual-caller | True | 2 / 2 | 0 / 0 |
| combined/ipv6ByteEqual-target | True | 19 / 20 | 0 / 0 |
| combined/ipv6ByteEqual-caller | True | 3 / 3 | 0 / 0 |
| strategy/wp-helper | True | 48 / 48 | 4 / 4 |
| strategy/wp-false-helper | True | 47 / 48 | 4 / 4 |
| strategy/wp-target | True | 46 / 51 | 12 / 15 |

Overlapping independent/selected/helper/caller/control/combined schedules are not an aggregate certificate. Inactive/dead/pruned From rows, missing/empty/failed reports and library/model cuts retain their exact qualifications.

Captured policy31/feature15 passed. Counts: {'assets': 2372, 'raw': 1732, 'input_manifests': 24, 'reports': 51, 'prior_verified': 65768}.

Portable replay and exact publication commands: `/home/moy/framac_parallel_repaired_20261228_082231/worker-sntp/tmp/ip-compare-prefix/PUBLICATION_PLAN01.json`. Supply fresh baseline/setup/phase/plan paths to the read-only validator, with explicit path mapping when historical plans are retained. Historical solver verdicts are never substituted.

# Prefix comparison handoff scope

Target core/ip.c:ipCompPrefix:1 uses the captured repaired private source. Reviewed, accepted and certified are false. This is functional return, memory, frame and dependency investigation; no production executable change, installed model repair, successful substitute provider, inherited certificate or network/security claim.

The matched private target C/H has16 guarded requirements,4 complete/disjoint behaviors and10 positive posts. First length is always read. Unsupported first family leaves the second pointer unused; valid first family conditionally reads second length; family mismatch leaves payloads unused. Matching IPv4 evaluates both scalar arguments even for zero/oversized prefixes. Matching IPv6 forms member addresses before helper guards; prefix0 and >128 avoid byte reads, positive bounded prefixes require only reached ceiling(length/8) bytes. Object-pointer formation, field validity, initialization and full-object validity remain different obligations. Readonly and self-aliasing are retained; no separation or padding initialization added.

Initial candidate01 failed seven zero-goal parses because HTONL was unavailable where public ip.h annotations were parsed. Candidate02 expands the captured SWAPINT32 arithmetic in the single partial-IPv4 post, bound to measured little-endian configuration. All requirements, behavior assumptions, From clauses, other posts and helper clauses stayed identical. These preparation versions are not proof certificates. All initial diagnostics remain preserved. A separate initial plan emission rejected the additional baseline ipv4_prefix_compare.c tactic-only unit; tools02 explicitly omit it alongside generic proof strategies and generated interface declarations. Actual helper definition/declaration contracts and statement assertions remain present.

All89 Eva contexts and35 independent WP schedules completed in the fixed initial phase. Original target41/42 with14/15RTE; candidate46/51 with12/15RTE. The five candidate open goals are both IPv6 member-pointer-value checks, return result initialization, the original IPv6 helper whole-object validity requirement, and exact IPv6 bit-prefix equivalence. Original target's single open goal is return initialization. No extra entry requirements were added to assume away these model/call-contract boundaries.

Candidate false-post control46/52; removed first initialization45/51 with11/15RTE, first readability45/51 with11/15RTE, second initialization44/51 with10/15RTE, IPv4 initialization45/51 with11/15RTE, IPv6 prefix initialization45/51 with12/15RTE. Last control loses a helper requirement rather than a runtime assertion. Actual Eva controls retain each Invalid/Unknown/Dead row and exact source-bound alarm; helper-only NULL context leaves primary unreached. Positive false-control attribution additionally needs the target's own non-bottom return, valid actual call requirements and no earlier invalid/unknown helper cut. A failed false WP goal is not a solver Invalid/counterexample certificate.

Initial selected IPv4 behavior9/9, IPv6 behavior7/8, mismatch6/6 and invalid6/6 all have zeroRTE. Posts9/10, frames20/20, runtime12/15 and target-helper requirements1/2 are overlapping selections. Six constructed fixture schedules each19/19 have zeroRTE and depend on the target contract. They do not prove the called target body. No ordinary production caller was found by the recorded exact lexical C/H search; external/dynamic callers are not excluded by that observation.

Actual IPv4/IPv6 prefix and endian bodies were independently scheduled. Initial IPv4 helper47/48 with4/4RTE leaves only prefix_full_exact open. Initial IPv6 helper45/49 with18/18RTE leaves four memcmp validity/initialization call cuts; swapInt32 is2/2. IPv4 selected zero/partial/oversized10/10 and full9/10 are zeroRTE. IPv6 posts3/3, frames12/12, assertions28/28 including18RTE and library requirements0/4 remain separate. Three actual NULL helper fixtures are15/15 with zeroRTE. Source presence alone does not close modular helper assumptions.

One bounded tooling refinement reintroduced the existing checked Wp.modmask strategy through private proof-only units. Both inherited strategy solver timeouts were reduced from5s to the required1s; no positive C/H, domain, body, model or native source changed. Ten actual-M discoveries, ten captured repeats and two zero-goal parses precede three full WP schedules. The real IPv4 helper is48/48 with4/4RTE; its matched C/H false-full-post control is47/48 with4/4RTE; the affected full target remains46/51 with12/15RTE. All exact goal sets and outcome changes are recorded separately from initial plain portfolio results. This closes that helper obligation under the captured model/tactic/prover chain, not the general target or IPv6/libc gaps. No second refinement or native rerun occurred.

Twelve combined runs use fresh source Eva then WP, without saved-state loading. Five target contexts19/19 and the byte-aligned IPv6 target19/20; corresponding fixture results2/2 for the first five and3/3 for byte-aligned IPv6. All have zeroRTE. Eva filtering, inactive behavior frames and modular target post assumptions prevent treating these as independent target/runtime/caller certificates. Byte-aligned/full IPv6 exact post remains Unknown in relevant finite Eva contexts through the memcmp model; per-row status and surviving-path qualifications override misleading console inferences.

Native132 commands completed under the inherited strict flags, with no object-specific warning downgrade. Original/scoped plain/sanitized builds each passed17892 independent per-network-bit comparisons,75family/prefix combinations,9sparse,20readonly,15self and2actual helper NULL cases. Sparse observers avoid padding. Twenty-four abort controls comprise four UBSan NULL-member reports, four ASan READ8 accesses starting at offset0 and straddling a1-byte allocation, four READ8 accesses at offset0 of a freed24-byte IpAddr, and twelve intended false-oracle assertions. ASan's first-invalid-address region line for short allocations is at offset1; it is not the start of the READ8. Exact source/hash/line and geometry are preserved per view. Off-lifetime uintptr_t roundtrips are captured compiler/ABI controls, not portable valid-input defects. No new valid-input production defect was found.

Native uses real target/IPv4/IPv6/endian bodies and reached libc, with no wrapper/provider/backend substitution or ordinary caller claim. Twenty actual GCC-M sets before/after and ten preprocessing pairs bind the native source and consumed headers. Formal helper/source/model and standard libc/compiler runtime boundaries remain separate; this is not exhaustive SDK/runtime identity.

Full project/sibling/task/config/source/header captures plus751 installed share files and resolved executables remained stable. Private Typed override binds baseline model; baseline own-state combined/profile diagnostics are not certificates. Formal/native use the same immutable fixture. Setup01 and setup02 actual paths/header captures are distinct. An unexecuted strategy draft syntax error and the preparation stdout move before copy are retained as provenance, not analysis reruns. Initial and supplement captures close before reader/testing/publication. The read-only validator uses explicit phase/baseline/setup/plan paths, preserves all seven physical TSV fields/duplicates, exact goal keys and actual solver/export differences, and never substitutes historical statuses. Policy31/feature15 outcomes are reported only after their contemporaneously captured runs close successfully.
