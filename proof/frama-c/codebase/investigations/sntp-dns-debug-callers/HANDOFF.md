# DNS Question/Message handoff

Trace-enabled DNS Question/Message logger investigation. Original general attempts, explicit four-count PRIu16 body repair, matched guarded candidate C/H, and inherited partial Name/Record/IPv4 interfaces remain separate. One Message header-predicate refinement replaces typed flexible-object predicates with fixed-header byte predicates after an initializer-symbol model error. This changes the expressed domain without a byte-to-field initialization bridge. Question preserves unused-position exits; Message preserves NULL/short and zero-count unused-tail cases. Logging source/count/stdio preservation, parser/packed/Typed and ordinary caller/helper closure remain open. No provider, network validity or delivery claim.

Reviewed, accepted and certified are false.
Result `/home/moy/framac_parallel_repaired_20261228_082231/worker-sntp/result-dns-debug-callers.json` SHA256 `b90de4cf332a629eee7fdaf9099c44e197e96f642a13d6067a6935a0f00dd451`.
Annotation patch `/home/moy/framac_parallel_repaired_20261228_082231/worker-sntp/candidate-dns-debug-callers.patch` SHA256 `02d877292eaf6505049648cff4eb0e86b416b13956495a54e9077c940bfcd0d2`.
Separate implementation patch `/home/moy/framac_parallel_repaired_20261228_082231/worker-sntp/repair-dns-debug-callers.patch` SHA256 `9ba235ea9b55a1c90c4ff7c795d05aa7965779f41819a8a3828e805b99e1a836`.

| Phase / schedule | Completed | Valid / goals | RTE valid / goals |
|---|---:|---:|---:|
| initial/helper-swapInt16 | True | 2 / 2 | 0 / 0 |
| initial/helper-swapInt32 | True | 2 / 2 | 0 / 0 |
| initial/helper-ipv4AddrToString | True | 9 / 19 | 4 / 13 |
| initial/original-questionRoot | True | 2 / 2 | 0 / 0 |
| initial/original-messageHeader | True | 2 / 2 | 0 / 0 |
| initial/repaired-messageHeader | True | 2 / 2 | 0 / 0 |
| initial/scoped-questionBefore | True | 4 / 4 | 0 / 0 |
| initial/scoped-questionRoot | True | 58 / 58 | 0 / 0 |
| initial/scoped-messageShortEleven | False | incomplete/empty; announced  | not established |
| initial/scoped-messageQuestion | False | incomplete/empty; announced  | not established |
| initial/scoped-messageA | False | incomplete/empty; announced  | not established |
| refined-message-assessment/scoped-messageShortEleven | True | 4 / 4 | 0 / 0 |
| refined-message-assessment/scoped-messageQuestion | True | 152 / 152 | 0 / 0 |
| refined-message-assessment/scoped-messageA | True | 152 / 152 | 0 / 0 |
| final-independent/wp-helper-swapInt16 | True | 2 / 2 | 0 / 0 |
| final-independent/wp-helper-swapInt32 | True | 2 / 2 | 0 / 0 |
| final-independent/wp-helper-ipv4AddrToString | True | 9 / 19 | 4 / 13 |
| final-independent/wp-helper-ipv6AddrToString | True | 23 / 50 | 21 / 47 |
| final-independent/wp-helper-debugDisplayArray | True | 7 / 16 | 5 / 9 |
| final-independent/wp-helper-dnsParseName | True | 60 / 72 | 24 / 30 |
| final-independent/wp-helper-nbnsParseName | False | incomplete/empty; announced 180 | not established |
| final-independent/wp-helper-NameRte | True | 23 / 39 | 23 / 39 |
| final-independent/wp-helper-RecordRte | False | incomplete/empty; announced 74 | not established |
| final-independent/wp-original-Question | True | 11 / 30 | 7 / 15 |
| final-independent/wp-scoped-Question | False | incomplete/empty; announced 92 | not established |
| final-independent/wp-original-Message | False | incomplete/empty; announced 69 | not established |
| final-independent/wp-repaired-Message | False | incomplete/empty; announced 69 | not established |
| final-independent/wp-scoped-Message | False | incomplete/empty; announced 227 | not established |
| final-independent/wp-scoped-Question-posts | True | 2 / 2 | 0 / 0 |
| final-independent/wp-scoped-Question-frame | True | 54 / 54 | 0 / 0 |
| final-independent/wp-scoped-Question-rte | True | 7 / 15 | 7 / 15 |
| final-independent/wp-scoped-Question-calls | True | 2 / 17 | 0 / 0 |
| final-independent/wp-scoped-Question-early | True | 55 / 55 | 0 / 0 |
| final-independent/wp-false-Question | True | 2 / 3 | 0 / 0 |
| final-independent/wp-missingread-Question | True | 7 / 15 | 7 / 15 |
| final-independent/wp-missinginit-Question | True | 7 / 15 | 7 / 15 |
| final-independent/wp-scoped-Message-frame | True | 148 / 148 | 0 / 0 |
| final-independent/wp-scoped-Message-rte | False | incomplete/empty; announced 50 | not established |
| final-independent/wp-scoped-Message-calls | False | incomplete/empty; announced 25 | not established |
| final-independent/wp-scoped-Message-early | True | 148 / 148 | 0 / 0 |
| final-independent/wp-false-Message | True | 0 / 1 | 0 / 0 |
| final-independent/wp-missingread-Message | False | incomplete/empty; announced 50 | not established |
| final-independent/wp-missinginit-Message | False | incomplete/empty; announced 50 | not established |
| final-independent/wp-original-NbnsCallerRequires | True | 6 / 10 | 0 / 0 |
| final-independent/wp-scoped-NbnsCallerRequires | True | 6 / 14 | 0 / 0 |
| final-independent/wp-fixture-questionBefore | True | 3 / 6 | 0 / 1 |
| final-independent/wp-fixture-questionRoot | True | 0 / 6 | 0 / 1 |
| final-independent/wp-fixture-messageShortEleven | True | 4 / 6 | 0 / 0 |
| final-independent/wp-fixture-messageHeader | False | incomplete/empty; announced  | not established |
| final-independent/wp-fixture-messageQuestion | True | 0 / 6 | 0 / 0 |
| final-combined/questionBefore-target | True | 4 / 4 | 0 / 0 |
| final-combined/questionBefore-caller | True | 0 / 2 | 0 / 0 |
| final-combined/questionRoot-target | True | 58 / 58 | 0 / 0 |
| final-combined/questionRoot-caller | True | 0 / 2 | 0 / 0 |
| final-combined/questionCompressed-target | True | 58 / 58 | 0 / 0 |
| final-combined/questionCompressed-caller | True | 0 / 2 | 0 / 0 |
| final-combined/questionCycle-target | True | 58 / 58 | 0 / 0 |
| final-combined/questionCycle-caller | True | 0 / 2 | 0 / 0 |
| final-combined/messageShortEleven-target | True | 4 / 4 | 0 / 0 |
| final-combined/messageShortEleven-caller | True | 0 / 2 | 0 / 0 |
| final-combined/messageHeader-target | True | 152 / 152 | 0 / 0 |
| final-combined/messageHeader-caller | False | incomplete/empty; announced  | not established |
| final-combined/messageCountOnly-target | True | 152 / 152 | 0 / 0 |
| final-combined/messageCountOnly-caller | False | incomplete/empty; announced  | not established |
| final-combined/messageQuestion-target | True | 152 / 152 | 0 / 0 |
| final-combined/messageQuestion-caller | True | 0 / 2 | 0 / 0 |
| final-combined/messageA-target | True | 152 / 152 | 0 / 0 |
| final-combined/messageA-caller | True | 0 / 2 | 0 / 0 |

Exact complete schedules, raw statuses, seven-column properties, warning/pruning/recursion/From/control and overlap records are retained in the audits. No overlapping counts are summed.
Native actual output: `{'case-original-plain-0': {'QUESTIONS': 1552, 'MESSAGES': 552, 'TRUNCATED': 89, 'READONLY': 2, 'UNUSED': 17}, 'case-original-sanitized-0': {'QUESTIONS': 1552, 'MESSAGES': 552, 'TRUNCATED': 89, 'READONLY': 2, 'UNUSED': 17}, 'case-scoped-plain-0': {'QUESTIONS': 1552, 'MESSAGES': 552, 'TRUNCATED': 89, 'READONLY': 2, 'UNUSED': 17}, 'case-scoped-sanitized-0': {'QUESTIONS': 1552, 'MESSAGES': 552, 'TRUNCATED': 89, 'READONLY': 2, 'UNUSED': 17}}`;24 abort controls, with actual source/diagnostic/geometry records in native.json.
Policy31 and feature15 tests passed with contemporaneous captures, separately from target proofs.
Artifact counts: `{'assets': 5380, 'raw': 5035, 'input_manifests': 30, 'closed_manifests': 30, 'reports': 54, 'prior_verified': 115811}`. Sets may overlap.

The measured profile has DNS tracing at level 5, IPv4/IPv6 and NBNS client/responder enabled, with the no-RTOS backend. Eight real translation units are present: DNS debug/common, NBNS common, IPv4, IPv6, endian, no-RTOS and debug-array helpers. Original generated duplicate IPv4/IPv6 declaration unit and three strategy units are omitted explicitly by actual argv. No successful provider or wrapper replaces a body. Ordinary nbnsProcessMessage is present, but GetLength/At/Query/Response actual bodies are omitted; its requirement schedules are conditional and its finite invalid-family fixture returns before the logger. There is no ordinary callback native claim.

Question invokes actual dnsParseName before checking the four-byte question header. The addition n+4 uses size_t modular arithmetic. A zero encoder/parser result, malformed/compressed labels, NBNS-specific decoding, and partial logging exits are preserved. Its candidate requires initialized readable parsing-tail bytes only when pos is in the entered [12,length) range, and leaves entered-path logging effects unbounded. This is a sufficient whole-tail domain, not every legitimate sparse traversal. It does not impose a positive lower bound on nonzero returns that silently excludes modular arithmetic.

Message returns before reading a pointer for length<12. It logs the header before section iteration and repeatedly rereads section counts after actual logging and target calls. The candidate requires the fixed 12-byte header when reached and the tail only when entry counts are nonzero and length>12. Zero-count header-only objects with large declared length and NULL short inputs remain represented. No preservation of counts, source storage, stdio state, callback effects or lifetime is invented. The no-write frame applies only to short_message. A void end-state with no explicit memory/scalar value is conservatively nonpositive in the reader, even if a separate concrete native early-return case succeeds.

The first assessment's three Message contexts failed before WP goals with Duplicate definition (Definitions.Symbol:IsInit_S201) and flexible-array initialization warnings. The sole refinement replaced whole-DnsHeader validity/initialization predicates with guarded fixed-header byte-range predicates in matched C/H. This is an explicit representation/domain change, not an assumed equivalence or byte-to-field initialization bridge. Existing initial eleven commands, the three corrected contexts, final independent schedules and fresh final combined runs remain distinct. The corrected shortEleven4/4 export contains only complete/disjoint/terminates/exits; Question/A152/152 each contain148 short_message frame goals inactive in those long contexts plus those same four clauses, all zero RTE. Their green counts do not establish entered-path safety. All helper contracts, executable bytes and contexts were otherwise unchanged by that refinement.

Name/Record and IPv4 supplied-output-identity contracts are inherited private candidates, not independently accepted providers. Their exact effective declaration/definition contracts are compared against the prior source-bound catalog. Parser recursion, generated sprintf/fprintf-family models, packed pointer casts, unsupported pointer/alignment checks, output initialization and unbounded loop/frame/caller obligations remain visible. terminates false and exits true do not establish termination or normal completion. Recursive unfolding is finite; exact fallback text is retained instead of interpreting any word 'fallback' as recursion evidence.

Current/stale/dropped Question-header import controls use two actual fixture callers. Materialization and effective merged contract checks prevent silently importing a different private revision. They do not publish reusable shared contracts centrally. The accessible harness has no central catalog publication adapter; root publication/invalidation remains pending and affected source-call consumers are listed. Revised contracts and actual source definitions stay pinned. Independent modular WP is separate from fresh actual-body Eva/From→WP; residual zero-RTE goals and inactive behavior frames are not whole-function certificates.

Four Message section-count format macros differ between original and explicit repaired views: PRIu8 becomes PRIu16. The annotation patch is based on the private repaired view; the separate implementation patch is based on captured original source. On measured default libc macros both expand to u, so native preprocessing is identical despite source-token differences. Separate fixes/dns-debug-count-format evidence uses a legal hhu profile and observes original truncation; that evidence is neither a default-output failure nor part of this batch's native/proof denominator. No main/snapshot source or installed model was edited.

The native fixture calls actual Question/Message plus actual parser/name/record/formatting helpers and genuine libc/POSIX output capture. Independent iterative byte/format oracles compare complete and partial traces, return values, unchanged packet bytes, short/malformed/truncated/compressed/binary/NBNS records, section loops, readonly objects and unused fields. Packed byte-buffer casts and saved integer-address freed controls remain captured-compiler/ABI observations, not portable effective-type/provenance theorems. Exact first ASan/UBSan fault frames, expression hashes, access width/start and allocation-boundary geometry are retained; invalid-memory controls do not establish a valid ordinary caller or network path. Actual -M before/after dependencies are not exhaustive SDK or runtime library identity.

False posts are useful only with an exact source-bound named row, the target's own explicit non-bottom exit, declared call requirements Valid and no earlier/reached cut. Invalid-or-unreachable/Dead/missing rows alone are nonpositive. Removed readability can remain masked by initialization/helper clauses; removed initialization may expose an actual read or stop at an inherited helper requirement. There is no separation requirement in these primary candidates to remove; general alias/preservation remains open, not assumed away. Raw seven-column rows, embedded recognized behavior continuations, duplicate multiplicity, exact schedules and failed-export bytes are preserved.

Historical preparation failures and fixes are retained: metadata completion after a Path/string hashing exception without tool execution; unexecuted setup-map view/output collision; initial flexible-array model errors; and unexecuted final-plan01/draft reader predecessors. No successful substantive schedule was repeated to improve a result. A prior sealed source-only note was accidentally overwritten, then restored exactly from its sealed archive before any new analysis; restoration and independent current13977-path verification are additive records. The incident is not described as uninterrupted historical immutability. All prior seals are source-bound and remain byte-identical now.

Final independent caller fixture messageHeader still fails before any WP goals with Undefined array-size(uint8[]) on its declared flexible-header object. Removing the earlier target IsInit collision did not solve this caller model gap. The initial failing combined commands retain completed Eva tables before their WP crash; whole-command success is not inferred, and those raw tables remain diagnostic.

Read-only initial/refined reader precheck01 closed successfully with exact literal tables and full installed/source/header capture. This is reader validation only. The inherited frozen native driver scope text mentions observed PTR bounds, but the current fixture has no PTR record case: A/AAAA/SRV records and Question types0,1,28,32,33,65535 are the actual planned matrix. The separately preserved native-scope correction binds that metadata mismatch; prior PTR observations are historical, and the retained old main is not executed.

Actual native controls distinguish READ2 at offset13 in13 bytes, unknown-crash READ2 at15 in16 bytes, READ2 at0 in1 byte, and READ2 at10 in11 bytes. The last three straddle the allocation boundary; reported ASan boundary-location addresses differ from access starts. Freed controls retain actual UAF categories, NULL Question reaches dnsParseName at0xc with no reported width, and NULL Message triggers UBSan member-access before a reported machine load. Exact original/scoped first-fault source lines and hashes are in native.json. Two postprocessing-preparation heredocs failed syntax checking before executing any statement; draft bytes were verified unchanged, failures retained, then the reader-only attribution patch was applied. No proof/runtime rerun occurred.

The final fresh combined pass has16 complete nonempty exports and two model errors before goals in messageHeader-caller and messageCountOnly-caller. All exported combined schedules have zero RTE goals. The four long Message target contexts each repeat148 inactive short_message frames plus four complete/disjoint/termination/exit clauses; seven exported fixture caller schedules remain0/2. Their unproved termination/exits and the two flexible-object caller errors prevent caller closure. Independent36 schedules include25 complete nonempty exports,10timeouts/noJSON and one declared-header model error. All72 standalone Eva commands completed, retaining Invalid/Unknown/Dead and requirement-pruned cases rather than interpreting rc0 as success.


Portable replay and validator take explicit baseline/assets/views/header/preflight/output/consumption/phase paths. Genuine solver/export variance is retained under matched inputs. Historical seal/queue/history verification is separate from fresh-output validation.
