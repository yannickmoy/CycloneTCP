# Parallel DHCP server Discover and Request parsers

Both private candidates remain **reviewed=false, accepted=false, certified=false**. No production executable change, model edit, feature override, successful provider substitute or timeout increase was made. This is a source-bound diagnostic batch, not a full API certificate. The single bounded refinement is finished; there is no further refinement cycle.

## Exact candidate scope and source behavior

The primary Discover/Request contracts require only a context object and readable initialized interface-pointer value and index unconditionally. They do not unconditionally dereference the pointed interface. Lengths above the 240-byte header require the entire option suffix readable and initialized, plus the existing getter's nonwrapping bound `length-240 <= SIZE_MAX-255`. This is stronger than actual first-option early returns: the native 548-byte fixture initializes only its six relevant option bytes and is outside that candidate requirement. No arbitrary lease range, running flag, full context initialization, lock-pointer validity, universal separation, or callback-success assumption is added.

`firstSid` means a first option at offset zero, code 54, length 4, with message length at least 246. Only this guard requires the cached interface to point to a readable initialized selected IPv4 address and index below the configured one-slot bound. `wrongFirstSid` compares the four option bytes with those address bytes. This is a prefix-specific candidate; padded/later server identifiers and equal/missing/malformed identifier general paths are not certified. Full general lookup/create/copy/address/reply/callback domain and effects remain unspecified. In particular **Discover(NULL-message, length=0) can satisfy the primary minimal entry requirements and triggers a real UBSan null-member-access diagnostic at the later `&message->chaddr` expression**. Its forward behavior is intentionally unsafe/unvalidated, not a total contract. Request general forwarding likewise has no global ciaddr-initialization guarantee for longer non-wrong-server messages. No public remote reachability claim follows.

Discover wrong-server behavior promises no writes and return before requested-IP, Rapid Commit, binding or client-MAC reads. Request wrong-server behavior instead calls the actual MAC lookup; it may clear the whole first matching RESERVED binding and otherwise retains it (including a first COMMITTED entry preceding a later RESERVED duplicate). Request requires initialized states only along the reached lookup prefix, binding MAC bytes only at reached active entries, message MAC bytes only if such an entry is compared, and writable whole storage only for the first matching RESERVED entry. Unread tail states/timestamps and inactive MAC fields remain unconstrained. There is no blanket separation; general alias and reread obligations remain open.

Request also has a `length <= 240 && ciaddr == 0` no-write early behavior. Its interface pointer value and index are still actually read, but the pointed interface is unused, so NULL interface and UINT_MAX index are retained in these fixtures. Request NULL message at short length is excluded by the reached ciaddr-read requirement. Missing/malformed server ID sets INIT-REBOOT according to ciaddr; a valid equal server ID does not. Thus missing ID plus no client address can be silent, whereas equal ID plus no client address may send NAK. Nonzero ciaddr wins over Requested IP. These paths differ from Discover, which can still search/create a binding with no options.

The sole `bounded-early` refinement adds `wrongFirstSid` as a global Discover requirement, and `wrongFirstSid || requestQuiet` for Request. The predicates, helper bodies, candidate effects and all callers are unchanged. Only two production C/H annotation views differ; private declarations/spec assets match exactly. It excludes general forwarding and the admitted unsafe Discover NULL-message case explicitly. It does not repair or accept the getter, memcmp/lookup, clear, alias, model or caller gaps. The two short Request callers retain their direct flexible-array representation and WP failure; no initialization bridge was introduced.

## Proof and caller results

Each completed JSON report is nonempty, has unique `(goal, behavior)` keys, matches its exact console schedule, and passes status/RTE accounting. Counts below are independent target/helper schedules or modular direct callers as named, not summed closure. All use Typed, one process/prover, 1-second prover limit and unchanged 120-second command cap.

| Worker schedule | Historical Valid / goals | Historical RTE valid / goals |
|---|---:|---:|
| bounded/clock-helper | 2/2 | 1/1 |
| bounded/dhcpServerParseDiscover-false-post | 0/1 | 0/0 |
| bounded/dhcpServerParseRequest-false-post | 0/1 | 0/0 |
| bounded/false-separation | 0/1 | 0/0 |
| bounded/lookup-helper | 29/44 | 9/13 |
| bounded/missing | 22/47 | 0/0 |
| bounded/option-helper | 59/61 | 23/24 |
| bounded/proofDiscoverWrong | 26/46 | 9/13 |
| bounded/proofRequestWrongCommitted | 20/55 | 11/19 |
| bounded/proofRequestWrongIdle | 25/58 | 11/17 |
| bounded/proofRequestWrongReserved | 29/65 | 13/21 |
| primary/clock-helper | 2/2 | 1/1 |
| primary/copy-macro | 3/9 | 0/0 |
| primary/create-helper | 61/78 | 26/30 |
| primary/dhcpServerParseDiscover-false-post | 0/1 | 0/0 |
| primary/dhcpServerParseRequest-false-post | 0/1 | 0/0 |
| primary/endian-helpers | 4/4 | 0/0 |
| primary/false-separation | 0/1 | 0/0 |
| primary/ip-lookup-helper | 27/27 | 11/11 |
| primary/lookup-helper | 29/44 | 9/13 |
| primary/missing | 22/44 | 0/0 |
| primary/next-address-diagnostic | 99/101 | 20/21 |
| primary/option-helper | 59/61 | 23/24 |
| primary/pool-helper | 82/82 | 20/20 |
| primary/proofDiscoverWrong | 24/45 | 9/13 |
| primary/proofRequestWrongCommitted | 18/54 | 11/19 |
| primary/proofRequestWrongIdle | 23/57 | 11/17 |
| primary/proofRequestWrongReserved | 27/64 | 13/21 |
| primary/release-comparison | 26/50 | 10/23 |

Incomplete attempts are preserved without invented reports:

- bounded/independent-dhcpServerParseDiscover: {"wall_timeout": 120}; console scheduled 213; no JSON; undefined array size=False.
- bounded/independent-dhcpServerParseRequest: {"wall_timeout": 120}; console scheduled 252; no JSON; undefined array size=False.
- bounded/proofRequestHeaderOnly: {"exit": 1}; console scheduled ; no JSON; undefined array size=True.
- bounded/proofRequestQuiet: {"exit": 1}; console scheduled ; no JSON; undefined array size=True.
- primary/independent-dhcpServerParseDiscover: {"wall_timeout": 120}; console scheduled 213; no JSON; undefined array size=False.
- primary/independent-dhcpServerParseRequest: {"wall_timeout": 120}; console scheduled 252; no JSON; undefined array size=False.
- primary/proofRequestHeaderOnly: {"exit": 1}; console scheduled ; no JSON; undefined array size=True.
- primary/proofRequestQuiet: {"exit": 1}; console scheduled ; no JSON; undefined array size=True.

The pool and IP-lookup schedules close their own existing matched C/H contracts here; that does not supply missing caller requirements, From evidence, general parser closure or project acceptance. Next-address leaves an invariant-preservation and initialization obligation open; dependent results using that invariant remain conditional. ParseRelease is independently rerun only for lifecycle comparison; Discover and Request do not call it. Getter/MAC/Create/Release/Reply diagnostics are never treated as accepted providers.

The global parser warning that function-pointer validity checks are skipped occurs in these translation units; it is not callback validation. Exact incompatible-cast and Why3 `unbound variable in of_term` counts are in `final-audit/warning-matrix.json` and the incomplete records. Union warnings specifically occur in:

- bounded/dhcpServerParseDiscover-false-post: 1 union-unsoundness warning(s).
- bounded/dhcpServerParseRequest-false-post: 1 union-unsoundness warning(s).
- bounded/proofRequestWrongCommitted: 1 union-unsoundness warning(s).
- bounded/proofRequestWrongReserved: 2 union-unsoundness warning(s).
- primary/dhcpServerParseDiscover-false-post: 1 union-unsoundness warning(s).
- primary/dhcpServerParseRequest-false-post: 1 union-unsoundness warning(s).
- primary/proofRequestWrongCommitted: 1 union-unsoundness warning(s).
- primary/proofRequestWrongReserved: 2 union-unsoundness warning(s).
- bounded/independent-dhcpServerParseDiscover: 1 union-unsoundness warning(s).
- bounded/independent-dhcpServerParseRequest: 1 union-unsoundness warning(s).
- primary/independent-dhcpServerParseDiscover: 1 union-unsoundness warning(s).
- primary/independent-dhcpServerParseRequest: 1 union-unsoundness warning(s).

Those schedules remain diagnostic. The false-post controls are weak failures under these model/translation limitations, not consistency proofs. Same-field false separation also remains unproved; it does not rehabilitate prior union-model counterexamples. Missing-requirement reports preserve all raw failed and vacuous/discharged call requirements.

Actual-body Eva/From is separate from WP. Short Request fixtures return with finite Valid selected properties, while their WP translation fails. In wrong-server fixtures Eva cannot consistently resolve the memcmp byte guard: Discover can continue to an invalid/unreachable lookup-states precondition; Request can continue to an invalid/unreachable ciaddr-initialization property. **Those successors and all Dead rows are excluded from caller coverage.** Getter position postconditions remain Unknown; lookup dependency clauses are Unknown on reached wrong-server Request cases and Dead on Discover's pruned/invalid continuation. The RESERVED clear frame and quantified byte/state posts remain open. No target finite From closure is inferred from absence of a From row. Full raw/selected CSV correspondence and per-function Valid/Unknown/Dead/Invalid/assigns/From counts are retained in `final-audit/eva-from.json`.

## Native observations and controls

Each original/candidate build in both primary and bounded phases completes **51,466 assertions, 6,018 Discover calls, 5,767 Request calls, one Release, and 704 reply callbacks**. The unchanged native fixtures cover first-match and duplicate precedence across 16 entries, inactive/RESERVED/COMMITTED/DECLINED/other states, readonly COMMITTED storage, partly initialized legitimate early paths, whole cleared-byte frames, rapid/nonrapid OFFER/ACK, requested-address moves, occupied addresses, all-busy no reply, real next-address search, Request ciaddr precedence, INIT-REBOOT silence/NAK, and actual Release COMMITTED-to-RESERVED followed by wrong-server Request whole clear.

Real reply allocation/formatting/IPv4/UDP bodies execute. The actual addOptionsCallback checks state changes before dispatch and, in selected cases, mutates binding state/timestamp; final frames include that mutation. Parser code ignores Reply's returned error. `parseOptionsCallback` belongs to the upstream ProcessMessage caller and is distinct; these direct parser fixtures do not validate arbitrary upstream callback mutation. Context/interface/network/packet frames are compared bytewise where initialized. Native clock values including UINT32_MAX are fixed fixture observations, not a universal volatile-clock equality theorem. Real osGetSystemTime has matched function contracts and zero residual source/parsed statement contracts.

Seven controls terminate with actual ASan/UBSan diagnostics before the trailing assertion: two NULL contexts, two NULL messages, wrong-server NULL interface, out-of-range index, and read-only RESERVED storage. The primary Discover NULL-message control demonstrates its unvalidated forward domain; it is not a primary precondition violation. Two explicitly excluded IPv6 backends abort with their sentinel messages. Original native bodies, actual libc memcmp/memcpy symbols and libc hash are retained; no successful network/backend replacement is supplied. General forwarding native cases, malformed-ID early cases and partially initialized unused suffixes may be outside the bounded candidate or stronger getter domain: native matches are finite observations, not universal proofs.

## Models, provenance, caller and identity limits

`ipv4CompAddr` expands to actual memcmp over four bytes; `macCompAddr` expands to actual memcmp over six bytes; `ipv4CopyAddr` uses memcpy. `final-audit/string-specifications.txt` and `string-axioms.txt` preserve the exact existing model: valid/readable and initialized byte ranges, result From bytes, and logical memcmp equality through the existing zero iff all-byte-equal axiom. Models are not edited. Packed/byte pointer casts, the incomplete getter position/initialization theorem, memcpy word initialization, memset byte/state bridge, and Typed/Why3 gaps remain explicit. Native actual-libc checks do not prove these formal bridges. Bytes is not used.

Real public parser calls are the Discover/Request switch cases in ProcessMessage after length/header/MAC/cookie/type checks and an optional parseOptionsCallback. That callback can mutate subsequent data; earlier ProcessMessage/Reply diagnostics are open, not accepted providers. The actual parser caches interface/index before option processing, while later helpers/Reply read context fields again. General callback/alias/backend preservation and full public caller initialization are not closed by direct fixtures. See `final-audit/public-callers.json`.

All 28 captured original/candidate C/H executable token streams match. **Raw native preprocessor byte identity is false**, in both phases: the inherited CreateBinding loop indentation changes three spaces to one, and nothing else in those raw outputs. Literal/comment-aware tokens remain equal; string contents are not whitespace-normalized. Both raw hashes, exact unified differences, token hashes and source line span are in `final-audit/summary.json`, `*-preprocessing.diff` and `archive.json`. The inherited Tick/Create view is untouched; this does not broaden its prior provenance.

The four historical private common C/H annotation differences from main remain qualified and captured in `final-audit/common`-named diffs/archive metadata. The selected getter C/H contract matches main. Older dhcpAddOption annotations are incomplete and overrestrict unused/error payloads; send paths remain open. Actual helper source/spec hashes and relevant profile macros match their prior immutable assets and are rerun where required; prior proof numerators are not imported.

Every formal/native/control phase brackets the actual source/header/task/generated configuration/Why3 command inputs, six executable fingerprints, and every file in all three installed Frama-C/Why3 share roots: **751 files, including 158 .drv and 30 .gen**, unchanged before/after. Native additionally captures nm, ldd and libc. Actual argv files and current full installed manifest are retained. This is a complete declared share/source capture, not a hermetic whole-host/dynamic-library/Python environment proof. The fresh selected baseline uses 15-second diagnostic limits and is not a certificate. Both 9,254-file prior and 565-file primary guards pass; earlier bundles are untouched. Final patch dry runs and 31 policy + 15 feature tests pass after proof/native freezes end.


Fresh coordinator schedules and solver differences follow below. The coordinator compares exact commands, goal identities, all seven raw CSV fields, full source/header/model freezes, finite native counts and the single indentation difference. The bounded domains and historical broad domain hole remain distinct. Production C/H are unchanged. See [worker handoff](parallel-dhcp-server-discover/WORKER_HANDOFF.md), [coordinator audit](parallel-dhcp-server-discover/coordinator-review.json) and [machine record](parallel-dhcp-server-discover-results.json). Run run_coordinator.py against the matching F baseline into fresh directories; it executes five phases then validate_replay.py. audit_coordinator.py independently compares the fresh evidence with historical artifacts.

Coordinator difference audit: all exported goal outcomes and stage statuses match. Across41 full CSV reports,492 autoIpChangeState property pairs differ only in generated temporary-directory labels. Each also has two coordinator versus ten worker Considered-valid dhcpv6GetOption declaration rows, reflecting the already captured historical header annotation difference. Both complete parsed units per phase contain only its prototype, with no call, definition or reference; it is not a selected provider or independent proof. All other seven-field property rows match. Four120-second/no-JSON target runs have differing counts of the existing Why3 unbound-variable warning (Discover primary82/81 and bounded123/120; Request primary234/228 and bounded222/231, coordinator/worker). Other warning categories match; no cause or target success is inferred. Raw differences remain intact, with source/header/parsed-unit/log hashes in [the dedicated audit](parallel-dhcp-server-discover/coordinator-differences.json).

| Schedule | Coordinator result | Runtime checks Valid/total |
|---|---:|---:|
| primary/false-separation | 0/1 | 0/0 |
| primary/missing | 22/44 | 0/0 |
| primary/release-comparison | 26/50 | 10/23 |
| primary/copy-macro | 3/9 | 0/0 |
| primary/independent-dhcpServerParseRequest | No JSON; announced 252 | Unavailable |
| primary/lookup-helper | 29/44 | 9/13 |
| primary/proofRequestQuiet | No JSON; announced  | Unavailable |
| primary/proofRequestHeaderOnly | No JSON; announced  | Unavailable |
| primary/pool-helper | 82/82 | 20/20 |
| primary/proofDiscoverWrong | 24/45 | 9/13 |
| primary/clock-helper | 2/2 | 1/1 |
| primary/ip-lookup-helper | 27/27 | 11/11 |
| primary/create-helper | 61/78 | 26/30 |
| primary/proofRequestWrongCommitted | 18/54 | 11/19 |
| primary/next-address-diagnostic | 99/101 | 20/21 |
| primary/independent-dhcpServerParseDiscover | No JSON; announced 213 | Unavailable |
| primary/option-helper | 59/61 | 23/24 |
| primary/proofRequestWrongReserved | 27/64 | 13/21 |
| primary/dhcpServerParseDiscover-false-post | 0/1 | 0/0 |
| primary/endian-helpers | 4/4 | 0/0 |
| primary/proofRequestWrongIdle | 23/57 | 11/17 |
| primary/dhcpServerParseRequest-false-post | 0/1 | 0/0 |
| bounded/false-separation | 0/1 | 0/0 |
| bounded/missing | 22/47 | 0/0 |
| bounded/independent-dhcpServerParseRequest | No JSON; announced 252 | Unavailable |
| bounded/lookup-helper | 29/44 | 9/13 |
| bounded/proofRequestQuiet | No JSON; announced  | Unavailable |
| bounded/proofRequestHeaderOnly | No JSON; announced  | Unavailable |
| bounded/proofDiscoverWrong | 26/46 | 9/13 |
| bounded/clock-helper | 2/2 | 1/1 |
| bounded/proofRequestWrongCommitted | 20/55 | 11/19 |
| bounded/independent-dhcpServerParseDiscover | No JSON; announced 213 | Unavailable |
| bounded/option-helper | 59/61 | 23/24 |
| bounded/proofRequestWrongReserved | 29/65 | 13/21 |
| bounded/dhcpServerParseDiscover-false-post | 0/1 | 0/0 |
| bounded/proofRequestWrongIdle | 25/58 | 11/17 |
| bounded/dhcpServerParseRequest-false-post | 0/1 | 0/0 |

Only exported JSON schedules count as proof evidence; Primary and bounded scopes have explicit independent phase lineage; no missing report is counted.

Goal outcome differences: {}

Stage status differences: {}

Warning differences: {"bounded/independent-dhcpServerParseDiscover": {"coordinator": {"Cast with incompatible pointers types": 14, "Degenerated": 0, "Neither code nor explicit exits and terminates for function memcmp": 1, "\\aligned not supported": 1, "\\valid_function not supported": 1, "\\valid_function not yet implemented": 0, "might be unsound": 1, "unbound variable in of_term": 123}, "worker": {"Cast with incompatible pointers types": 14, "Degenerated": 0, "Neither code nor explicit exits and terminates for function memcmp": 1, "\\aligned not supported": 1, "\\valid_function not supported": 1, "\\valid_function not yet implemented": 0, "might be unsound": 1, "unbound variable in of_term": 120}}, "bounded/independent-dhcpServerParseRequest": {"coordinator": {"Cast with incompatible pointers types": 20, "Degenerated": 0, "Neither code nor explicit exits and terminates for function memcmp": 1, "\\aligned not supported": 1, "\\valid_function not supported": 1, "\\valid_function not yet implemented": 0, "might be unsound": 1, "unbound variable in of_term": 222}, "worker": {"Cast with incompatible pointers types": 20, "Degenerated": 0, "Neither code nor explicit exits and terminates for function memcmp": 1, "\\aligned not supported": 1, "\\valid_function not supported": 1, "\\valid_function not yet implemented": 0, "might be unsound": 1, "unbound variable in of_term": 231}}, "primary/independent-dhcpServerParseDiscover": {"coordinator": {"Cast with incompatible pointers types": 14, "Degenerated": 0, "Neither code nor explicit exits and terminates for function memcmp": 1, "\\aligned not supported": 1, "\\valid_function not supported": 1, "\\valid_function not yet implemented": 0, "might be unsound": 1, "unbound variable in of_term": 82}, "worker": {"Cast with incompatible pointers types": 14, "Degenerated": 0, "Neither code nor explicit exits and terminates for function memcmp": 1, "\\aligned not supported": 1, "\\valid_function not supported": 1, "\\valid_function not yet implemented": 0, "might be unsound": 1, "unbound variable in of_term": 81}}, "primary/independent-dhcpServerParseRequest": {"coordinator": {"Cast with incompatible pointers types": 20, "Degenerated": 0, "Neither code nor explicit exits and terminates for function memcmp": 1, "\\aligned not supported": 1, "\\valid_function not supported": 1, "\\valid_function not yet implemented": 0, "might be unsound": 1, "unbound variable in of_term": 234}, "worker": {"Cast with incompatible pointers types": 20, "Degenerated": 0, "Neither code nor explicit exits and terminates for function memcmp": 1, "\\aligned not supported": 1, "\\valid_function not supported": 1, "\\valid_function not yet implemented": 0, "might be unsound": 1, "unbound variable in of_term": 228}}}
