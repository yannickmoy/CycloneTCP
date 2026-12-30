# Repaired NDP static-entry investigation

Local unreviewed evidence; reviewed/accepted/certified=false. No production/model change.

Schedules:
- primary/ndpAddStaticEntry: 112/117, RTE 29/31
- primary/ndpChangeState: 10/10, RTE 2/2
- primary/ndpCreateNeighborCacheEntry: 84/89, RTE 39/40
- primary/ndpFindNeighborCacheEntry: 31/39, RTE 10/10
- primary/ndpFlushQueuedPackets: 53/53, RTE 28/28
- primary/ndpRemoveStaticEntry: 48/49, RTE 11/12
- primary/ndpSendQueuedPackets: 89/92, RTE 41/41
- primary/netLock: 5/5, RTE 1/1
- primary/netUnlock: 5/5, RTE 1/1
- primary/nicGetPhysicalInterface: 45/47, RTE 17/17
- primary/osAcquireMutex: 1/1, RTE 0/0
- primary/osGetSystemTime: 2/2, RTE 1/1
- primary/osReleaseMutex: 1/1, RTE 0/0
- evidence/challenge-modular-proofAliasChallenge: incomplete/missing; announced [15]
- evidence/challenge-modular-proofPendingChallenge: incomplete/missing; announced [13]
- evidence/combined-proofCreate-ndpCreateNeighborCacheEntry: 5/5, RTE 0/0
- evidence/combined-proofEmptyRemove-ndpRemoveStaticEntry: 31/31, RTE 0/0
- evidence/combined-proofExisting-ndpAddStaticEntry: 37/37, RTE 0/0
- evidence/combined-proofExisting-ndpRemoveStaticEntry: 16/16, RTE 0/0
- evidence/combined-proofFind-ndpFindNeighborCacheEntry: 6/6, RTE 0/0
- evidence/combined-proofSend-ndpSendQueuedPackets: 13/13, RTE 0/0
- evidence/false-ndpAddStaticEntry: 0/1, RTE 0/0
- evidence/false-ndpCreateNeighborCacheEntry: 0/1, RTE 0/0
- evidence/false-ndpFindNeighborCacheEntry: 0/1, RTE 0/0
- evidence/false-ndpRemoveStaticEntry: 0/1, RTE 0/0
- evidence/false-ndpSendQueuedPackets: 0/1, RTE 0/0
- evidence/false-separation-wp: 0/1, RTE 0/0
- evidence/modular-proofCreate: incomplete/missing; announced [14]
- evidence/modular-proofCreateFull: 5/8, RTE 0/0
- evidence/modular-proofEmptyRemove: 20/22, RTE 4/5
- evidence/modular-proofExisting: incomplete/missing; announced [21]
- evidence/modular-proofFind: 6/10, RTE 3/4
- evidence/modular-proofNull: 24/24, RTE 0/0
- evidence/modular-proofPending: incomplete/missing; announced [14]
- evidence/modular-proofReadonly: 8/20, RTE 0/1
- evidence/modular-proofSend: 7/7, RTE 0/0
- followup/combined-proofPending-ndpAddStaticEntry: 37/37, RTE 0/0
- followup/combined-proofPending-ndpSendQueuedPackets: 13/13, RTE 0/0
- followup/combined-proofPending-nicGetPhysicalInterface: 3/3, RTE 0/0
- followup/combined-proofPhysicalZero-nicGetPhysicalInterface: 3/3, RTE 0/0
- followup/false-ndpAddStaticEntry: 0/1, RTE 0/0
- followup/false-ndpRemoveStaticEntry: 0/1, RTE 0/0
- followup/false-ndpSendQueuedPackets: 0/1, RTE 0/0
- followup/false-nicGetPhysicalInterface: 0/1, RTE 0/0
- followup/modular-proofPending: incomplete/missing; announced [14]
- followup/modular-proofPhysicalZero: 6/6, RTE 0/0
- followup/modular-proofSend: 7/7, RTE 0/0
- followup/ndpAddStaticEntry: 114/117, RTE 29/31
- followup/ndpChangeState: 10/10, RTE 2/2
- followup/ndpCreateNeighborCacheEntry: 84/89, RTE 39/40
- followup/ndpFindNeighborCacheEntry: 31/39, RTE 10/10
- followup/ndpFlushQueuedPackets: 53/53, RTE 28/28
- followup/ndpRemoveStaticEntry: 48/49, RTE 11/12
- followup/ndpSendQueuedPackets: 85/85, RTE 41/41
- followup/netLock: 5/5, RTE 1/1
- followup/netUnlock: 5/5, RTE 1/1
- followup/nicGetPhysicalInterface: 33/33, RTE 17/17
- followup/osAcquireMutex: 1/1, RTE 0/0
- followup/osGetSystemTime: 2/2, RTE 1/1
- followup/osReleaseMutex: 1/1, RTE 0/0

Controls: 31 effective Eva, 10 named false WP, 4 ineffective records.
Ineffective records: evidence/eva-false-ndpSendQueuedPackets, evidence/false-separation-eva, evidence/negative-0, evidence/negative-9.

Scope/limitations:
- Primary targets ndpAddStaticEntry and ndpRemoveStaticEntry. Fresh independent helper schedules, initial and distinct follow-up, modular callers, saved Eva contexts, finite From and native observations are separate. Complete target numerators are conditional on any open callee/invariant cuts, not whole API certification.
- NULL Add disjunction and either-NULL Remove return before object reads. Lookup conservatively requires every table state initialized, but only active address bytes initialized; inactive addresses remain unused. This stronger all-state condition excludes partial unread suffix states after an early match. First active matching entry is selected; duplicates retain first-match ordering. No global padding initialization.
- NonNULL Add uses a readable containing interface and initialized/readable netContext. Interface writable except full-PERMANENT no-match OOR; that readonly path does not require MAC payload bytes. IP is initialized/readable when reached. Successful inputs require source separation from the containing interface, though IP and MAC need not be mutually separate. Legitimate in-place Add is explicitly excluded and challenged; Remove permits source aliases.
- Creation requires initialized timestamps on every nonNONE/nonPERMANENT row and initialized zero queues only for INCOMPLETE rows. These conservative requirements remain explicit. Actual clock is sampled before scanning; first NONE wins, otherwise eligible eviction and tie/age order. Readonly allPERMANENT returns NULL. Actual memset and returned-local initialization/model/frame cuts remain; field observations do not imply whole-object/padding initialization.
- Existing INCOMPLETE Add requires zero queueSize and initialized zero netContext.numInterfaces. Actual ndpSendQueuedPackets resolves nicGetPhysicalInterface before inspecting state/queue, so zero queue alone does not avoid the physical traversal requirements. Original physical helper whole-object/array initialization and stronger C/H contracts were independently scheduled and preserved, not silently trusted.
- One distinct physical-helper refinement retains all primary requirements/posts/frames, source bodies/profile/options. It replaces only physical C/private declaration contract with readable containing interface, initialized/readable netContext and initialized numInterfaces0, same/readable return and scalar From. Existing unnecessary interfaces-array initialization assertion becomes count0-or-initialized; actual loop gets i0/count0/interfacePre facts and variant0. This is a separate zero-iteration theorem, not equivalent to or certification of the original broader helper. No initialized-result or return-value bridge.
- Add writes matched MAC before rereading context/count for SendQueued. The primary contract has no blanket separation between context and entry; its prestate count0 must not be assumed to survive an admitted overlap. The original source-order and any resulting caller/post/frame cut remain explicit. No further source fix or artificial alias-preservation assumption was added.
- Remove changes only the first matching PERMANENT state/timestamp through real ndpChangeState; nonmatching/nonPERMANENT cases admit readonly storage. Frame selectors use Pre state and source aliases are not blanket excluded. Actual noRTOS lock/mutex/volatile clock bodies used; no initialized clock-result guarantee. State hook absent in measured profile; no callback-preservation transfer to hook-enabled builds.
- Find uses actual memcmp16 through byte/typed IPv6 representation. Two original unconditional init assertions become guarded by active state, but their implication and memcmp validity/initialization checks remain generated obligations. No byte-to-union initialization bridge, fabricated comparison provider, Bytes acceptance or shared model change.
- No internal production Add/Remove caller was found in the production .c search excluding proof/fixes. Nine explicit same-API fixtures and two constructed legitimate challenges are not manufactured production/network callers. Self-alias Add and one-interface pending Add challenges intentionally fall outside candidate restrictions. Saved contexts never replace independent proof; actual body Eva may encounter helper assertions before reaching later candidate posts.
- Initial native each241 completed primary calls:227 scoped by the explicit candidate clauses (not a satisfiability proof of all Typed hypotheses) and14 outside (4nonempty queue Add,8existing self-alias Add,1creation-source-reread Add,1ordinary one-interface pending Add). The8 corresponding aliased Remove calls remain admitted. Seven direct helpers/view; partial zero-count Physical observation is outside original broader helper contract. Native is initial-only: no follow-up native rerun or automatic transfer to its new helper theorem.
- Native uses actual weak noRTOS allocation/free, libc, locks, volatile clock, physical lookup and ipv6UpdateOutStats. Nine abort modes/view:2direct excluded services,2reached actual prior-effects,5false assertions. ICMP and Ethernet providers abort; no successful network/hardware substitutes. Reached Ethernet follows MAC/statistics effects; reached ICMP is during eviction. Live allocations on abort are reclaimed by child exit, not an observed completed cleanup.
- Fully initialized byte-frame comparisons are distinct from partial-field/readonly/unused-pointer cases. Packet descriptors use actual allocation/length/free; completed noEthernet cases do not read payload as protocol messages. No protocol-valid/network reachability, universal allocation/heap lifetime, portable effective-type or alias theorem. Creation alias zeroing is observed actual memset/reread behavior, not a confirmed API defect.
- Native22selected definitions across7 exact source prefixes are linkage counts, not universal execution. Original/candidate full preprocessing, string/comment-aware tokens, selected bodies and original declaration/global prefixes are checked. Actual ipv6_misc source/header archived as original extras and frozen even though not formal view input. Selected core/net.c permits unused-variable for retained original netDefaultContext, plus unused-parameter; wholeTU warnings remain separately recorded. UBSan/GCC/x86_64/noRTOS finite observations only.
- All original source/helper/model bytes retained. Preparation-only Find From corrected before candidate generation from an unsafe unconditional unused-IP byte region to unrestricted result dependencies; no universal Find dependency theorem claimed. Original unexecuted draft archived. An intermediate unexecuted baseline generator version is derived with exact matching hash, not a contemporaneously frozen/consumed artifact. Other initial source/From/driver histories are sealed with exact differences.
- Private target/helper C/H replacements are matched directly for noRTOS or through late private declarations after complete types. Original unchanged helper C/H differences retained; no public contract installed. Copied initial-only setup/replay/evidence metadata in candidate2 is historical; actual follow-up argv names its fresh driver. Broad frames are conservative, not exact write-set or whole-object initialization theorems.
- Completed proof reports require exit0, nonempty JSON, announced count equality, unique(goal,behavior), full four-field identity and strict passed boolean iff Valid. Console direct Terminating/Unreachable entries can exceed scheduled JSON and are recorded separately, never added as invented goals. Missing/timeouts/model/parser exports are not zero-goal successes. Goal sets across initial/follow-up are distinct, not summed to imply closure.
- Controls require named false WP failure or the intended source-bound first invalid Eva alarm. False-post/false-separation Eva also requires own nonbottom target return; Unknown/pruned/earlier-cut outcomes stay ineffective. Domain-rejection controls are not all actual storage defects: e.g alias Add, count1 pending, positive physical count are legitimate excluded calls. Early NULL false witnesses establish reachability only there, not consistency of every active domain. Finite native aborts do not repair formal ineffective controls.
- Raw seven-column CSV continuations, statuses and duplicate multiplicities retained; only exact observed builtin-macro temporary directories normalize, preserving all other fields. Genuine solver/property-status variance is recorded separately. Full751 installed-share files and27856 native SDK files plus source/siblings/config/resolved tools/argv frozen before/after; not a whole-OS/plugin/shared-library provenance claim. Typed union, alignment, function-pointer, From and initialization qualifications remain.
- No new confirmed production defect or source repair. The creation source-alias observation is indexed in fixes/ndp-static-create-input-alias as a possible API aliasing issue pending intended-domain review; no internal/public-network reachability established. Existing MLD findings remain independently qualified. Previous2033-file NDP Config seal unchanged. Captured31 policy+15 feature tests pass. Local unreviewed submission; reviewed/accepted/certified=false.

From CycloneTCP: fresh baseline then candidate1/replay.py and evidence.py, native1/native_replay.py, candidate2/followup.py --run BASE --out freshOUT under full_share_freeze.py. Read-only replay_validator.py takes explicit --run --primary --evidence --native --followup --out and optional --expect. Exact fresh source/config/argv required; solver/property variance kept separate.
