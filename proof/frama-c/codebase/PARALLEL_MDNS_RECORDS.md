# Parallel mDNS record comparison and duplicate scanning

This batch investigates `mdnsCompareRecord` and `mdnsCheckDuplicateRecord` in four separate scopes: differing class/type, ordinary raw records, zero host-representation section counts, and a short first question. These contracts remain candidates, with `reviewed=false`, `accepted=false` and `certified=false`. No production executable source or installed model changes are imported. The general name-record and scanner APIs remain unproved.

The prefix scope reads type only when masked classes match and promises the exact normalized sign. The raw scope requires equal masked classes and a non-name type, readable initialized lengths and only the shorter payload. It permits record aliasing and does not require the unused longer tail. Its zero-result equivalence still depends on unresolved `memcmp` and memory-model obligations. The zero-count scanner leaves length, names and data unused; the short-question scope avoids later counts and retains the actual parser's existing contract. These scopes cannot be combined into one API theorem.

The worker's final zero-count and short-question schedules reported 160/166 and 163/166, respectively; the actual short-question/parser chain reported 222/238. Encoded comparison, parser and encoder helpers reported 93/115, 59/72 and 79/83; endian helpers reported 4/4. Prefix/raw, general record/scanner, mDNS comparison, raw-chain and sorter-requirement attempts reached their original 90-second limits without JSON. Formatter requirements reported 0/9, including 0/6 target cuts. Two scanner fixtures failed WP generation on an unsized array, so they supply no certificate. Fresh coordinator outcomes are listed below, with any solver variance retained explicitly.

All existing DNS/mDNS helper source, header and loop annotations remain unchanged. The installed `strncasecmp` specification has frame and valid-string requirements but no functional or locale result semantics. Selected actual bodies and callers are attempted separately. Unknown, Invalid or unreachable, Dead and recursive specification fallback are retained; they do not establish caller closure. Qualified finite From evidence excludes contexts with any selected nonpositive row or recursive fallback. In particular, raw-record contexts can contain Valid target From rows while their functional assertions remain Unknown. A sparse oversized-rdata fixture is pruned by an existing helper's whole-tail initialization requirement and is not positive coverage.

The native matrix uses five executable-identical views, each with 196,718 record calls, 89 duplicate checks, five actual sorter/formatter calls and ten alias checks. Each also has eight real ASan/UBSan abort controls. Separate-object name-offset subtraction is checked with pointer-subtraction instrumentation and `detect_invalid_pointer_pairs=2`; this is an off-domain witness, not a valid-domain failure theorem. The name branch requires a shared underlying object and representable pointer differences; negative differences convert to `size_t` and are not silently excluded.

The measured native profile uses actual libc in the C locale, little-endian byte swapping and four-level name recursion. A raw comparison returned -197, whereas class/type and equal-prefix length comparisons normalize to ±1; only the sign of a nonzero raw result is portable. Name-type cases, including SOA, observe only the reached first encoded name and do not validate complete protocol records. The scanner reads section counts in host representation: a finite two-record example distinguishes host count 1 from `HTONS(1)` (256). These observations are separate from the deliberately narrow ACSL domains.

Twenty strict production/helper native builds pass. Five strict fixture builds deliberately retain allocation-size diagnostics for the invalid four-byte header control. Execution demotes only fixture allocation-size and possible-uninitialized diagnostics; optimized diagnostics remain archived. Assertions are enabled. Byte-array packet fixtures, sanitizers and token equality do not establish initialization, effective-type legality or portable strict-aliasing correctness.

The first preflight's ACSL pointer-conversion parse error and the first native fixture compilation failure remain archived. Formal run 01 was stopped through its owned process group for a missing direct payload dependency; exact signals, exit 130, partial reports and stable final input capture remain available. Candidate 03 weakens only that dependency guarantee; input domains, bodies, fixtures and helper contracts are unchanged. The complete final formal and native runs are fresh, and no old counts are transferred.

Coordinator validation checks all 42 source/header view identities, matched target C/H contracts, unchanged helper prefixes, formal/native preprocessing equality, exact commands, nonempty unique exported goal keys, Valid verdicts, complete seven-field property reports, actual native dependencies and finite context qualifications. All 2,282 captured project C/H files are compared; four historical SNTP annotation differences are recorded separately and their executable tokens match. The replay adapter only captures the actual coordinator baseline-selection path. All 751 installed share files and resolved executable inputs are frozen; this is not a complete OS, runtime-library or plugin image capture.


| Schedule | Coordinator result | Runtime checks Valid/total |
|---|---:|---:|
| formal/independent-record-prefix | No JSON; announced 106 | Unavailable |
| formal/independent-record-raw | No JSON; announced 106 | Unavailable |
| formal/independent-duplicate-zero | 160/166 | 87/92 |
| formal/independent-duplicate-short | 163/166 | 89/92 |
| formal/helper-encoded-comparison | 93/115 | 46/64 |
| formal/helper-dns-parser | 59/72 | 24/30 |
| formal/helper-mdns-comparison | No JSON; announced 131 | Unavailable |
| formal/helper-dns-encoder | 79/83 | 37/37 |
| formal/helper-endian | 4/4 | 0/0 |
| formal/false-prefix-posts | 0/1 | 0/0 |
| formal/false-zero-posts | 0/1 | 0/0 |
| formal/fixture-record-prefix-recordClass | 8/13 | 4/6 |
| formal/fixture-record-raw-recordRawEqual | 17/28 | 8/14 |
| formal/general-record | No JSON; announced 65 | Unavailable |
| formal/general-duplicate | No JSON; announced 102 | Unavailable |
| formal/raw-real-helper-chain | No JSON; announced 108 | Unavailable |
| formal/short-real-helper-chain | 222/238 | 113/122 |
| formal/affected-record-requirements | No JSON; announced 44 | Unavailable |
| formal/affected-duplicate-requirements | 0/9 | 0/0 |

Each record/scanner scope remains separate. Missing reports supply no certificate; Unknown assertions, specification recursion fallback and pruned contexts remain explicit.

Goal outcome differences: {}

Stage status differences: {}

Warning differences: {}
