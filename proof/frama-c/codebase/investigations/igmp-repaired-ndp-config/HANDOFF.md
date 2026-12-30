# Repaired NDP configuration investigation

Local unreviewed evidence; reviewed/accepted/certified=false. No production/model change.

Schedules:
- primary/ndpChangeState: 10/10, RTE 2/2
- primary/ndpEnable: 42/42, RTE 7/7
- primary/ndpFlushDestCache: 4/8, RTE 1/1
- primary/ndpFlushNeighborCache: 36/37, RTE 9/9
- primary/ndpFlushQueuedPackets: incomplete/missing; announced [45]
- primary/ndpLinkChangeEvent: 49/51, RTE 19/19
- primary/netLock: 5/5, RTE 1/1
- primary/netUnlock: 5/5, RTE 1/1
- primary/ordinary-ipv6LinkChangeEvent: 23/42, RTE 19/35
- primary/osAcquireMutex: 1/1, RTE 0/0
- primary/osGetSystemTime: 2/2, RTE 1/1
- primary/osReleaseMutex: 1/1, RTE 0/0
- evidence/combined-proofDisabled-ndpEnable: 21/21, RTE 0/0
- evidence/combined-proofDisabled-ndpFlushNeighborCache: 13/14, RTE 0/0
- evidence/combined-proofEnabled-ndpEnable: 20/20, RTE 0/0
- evidence/combined-proofLink-ndpLinkChangeEvent: 2/2, RTE 0/0
- evidence/false-ndpChangeState: 0/1, RTE 0/0
- evidence/false-ndpEnable: 0/1, RTE 0/0
- evidence/false-ndpFlushQueuedPackets: 0/1, RTE 0/0
- evidence/false-ndpLinkChangeEvent: 0/1, RTE 0/0
- evidence/false-separation-wp: 0/1, RTE 0/0
- evidence/modular-proofDisabled: 14/21, RTE 9/11
- evidence/modular-proofEnabled: 9/10, RTE 0/1
- evidence/modular-proofHelpers: 9/9, RTE 0/0
- evidence/modular-proofLink: 7/11, RTE 3/4
- evidence/modular-proofNull: 8/9, RTE 0/1
- followup/combined-proofDisabled-ndpEnable: 21/21, RTE 0/0
- followup/combined-proofDisabled-ndpFlushQueuedPackets: 10/10, RTE 0/0
- followup/combined-proofLink-ndpLinkChangeEvent: 2/2, RTE 0/0
- followup/false-ndpEnable: 0/1, RTE 0/0
- followup/false-ndpFlushQueuedPackets: 0/1, RTE 0/0
- followup/false-ndpLinkChangeEvent: 0/1, RTE 0/0
- followup/independent-ndpChangeState: 10/10, RTE 2/2
- followup/independent-ndpEnable: 42/42, RTE 7/7
- followup/independent-ndpFlushNeighborCache: 36/37, RTE 9/9
- followup/independent-ndpFlushQueuedPackets: 53/53, RTE 28/28
- followup/independent-ndpLinkChangeEvent: 49/51, RTE 19/19
- followup/modular-proofDisabled: 14/21, RTE 9/11
- followup/modular-proofLink: 7/11, RTE 3/4
- second/combined-proofDisabled-ndpEnable: 21/21, RTE 0/0
- second/combined-proofDisabled-ndpFlushNeighborCache: 13/14, RTE 0/0
- second/false-ndpEnable: 0/1, RTE 0/0
- second/false-ndpFlushNeighborCache: 0/1, RTE 0/0
- second/independent-ndpChangeState: 10/10, RTE 2/2
- second/independent-ndpEnable: 42/42, RTE 7/7
- second/independent-ndpFlushDestCache: 4/8, RTE 1/1
- second/independent-ndpFlushNeighborCache: 38/39, RTE 9/9
- second/independent-ndpFlushQueuedPackets: 53/53, RTE 28/28
- second/independent-ndpLinkChangeEvent: 49/51, RTE 19/19
- second/modular-proofDisabled: 14/21, RTE 9/11

Controls: 18 effective Eva, 10 named false WP, 2 ineffective records.

Scope/limitations:
- Primary targets are ndpEnable and ndpLinkChangeEvent. Every helper is independently scheduled in the fresh NDP profile; historical lifecycle success is not a provider certificate. Complete target schedules remain conditional on open helper cuts. No full NDP API acceptance.
- Enable NULL returns before storage for every bool_t value; nonzero stores the exact value and does not read neighbor cache. Candidate admits noncanonical nonzero flags, partially initialized interfaces and readonly NetContext. It requires readable containing interface and writable enable field; flushing additionally requires writable containing interface. These are explicit containing-object requirements, not minimal field-only validity.
- Enable zero and LinkChange require every reached neighbor state initialized; only INCOMPLETE requires initialized queueSize zero. Other unused queue metadata/address/timestamp bytes may remain uninitialized. PERMANENT entries stay untouched. Clock separation is required on flushing paths. Nonempty INCOMPLETE packets are excluded from the formal scope; no generic queue/free/callback theorem.
- LinkChange writes seven defaults, RS count and RA flag before Neighbor and Destination flushes. Broad assigns ndpContext is conservative, not an exact field frame or whole-object/padding initialization theorem. Existing destination memset postcondition/assertion/model/frame gaps remain. No value postcondition reads an unused uninitialized enable field.
- Actual noRTOS lock/mutex and volatile osGetSystemTime bodies used. Clock contract provides frame/From/termination only; no initialized-result or clock-value bridge. Fresh ChangeState state-value/initialization posts require their own schedule. NDP state hook absent in measured profile; no callback-preservation assumption or transfer to a hook-enabled configuration.
- Initial queued-flush loop has no sufficient invariant at the loop cut:45 announced obligations timed out without JSON despite zero-queue precondition. One separate invariant-only refinement retains all target/helper requirements/posts/frames and actual C bodies. It adds empty queueSize==0 and i==0, assigns i, variant0 to the reached INCOMPLETE loop; establishment/preservation/variant/RTE obligations checked. This is a pruned empty-loop theorem, not general queued processing. No native rerun or aggregate numerator across initial/refined schedules.
- Second/max invariant-only refinement replaces the whole-cache ncQueues invariant with explicit initialized-state and untouched INCOMPLETE-queue suffix facts. Existing processed-prefix state and suffix-value invariants remain; processed states NONE/PERMANENT make their queue requirements vacuous. All requirements/posts/frames/labels/body/profile remain fixed; new invariant obligations independently scheduled with fresh State/Queued/Dest helpers and target/caller/controls. The equivalence explanation in the map is not a separately certified lemma. Remaining gaps after this attempt are sealed without further refinement.
- Ordinary ipv6LinkChangeEvent uses the original source/contract and broader helpers, with its own open call/RTE obligations; previous restricted LinkChange handoff is not imported. Enable has API/harness callers; no internal production caller was fabricated. Saved Eva contexts, modular callers, independent targets/helpers, From and finite native observations stay separate.
- Native original/candidate each34 completed target calls:26 restricted (5NULL,5partial nonzero flags,14 initialized byte frames,2 partial flush/link),8 broader real allocated nonempty-queue cases. Three direct helpers/view. Twelve total abort executions:one direct ICMP,one reached ICMP andfour false assertions per view. Broader queues execute real netBufferAlloc/SetLength/Free, memPool allocation/free and libc; ICMP is abort-only. Reached ICMP checks prior enable write and never completes; its live allocation is reclaimed by child exit, not an observed normal cleanup. No general allocation/network/public-caller claim.
- Native strict full CPP/token/extracted-definition/prefix identities are retained;18 selected definitions across5 original source prefixes describe linkage, not universal execution. UBSan/GCC/x86_64/noRTOS finite observations; no portable alias/effective-type theorem or universal heap-lifetime certificate. Selected core/net.c permits unused-variable for retained original netDefaultContext in addition to unused-parameter; whole-TU warnings retained separately.
- Native1 stopped after32 diagnostic/build commands at its first link because osAllocMem/osFreeMem were missing from selected noRTOS definitions;0 runtime tests executed. Native2 adds those two real weak definitions from the same original C/H, preserving every fixture/oracle and all target bodies. Fresh88-command native run follows; no successful allocator replacement or proof rerun. Copied native1 preparation metadata in native2 remains historical, while dependency-recovery.json identifies actual18-definition selection.
- A follow-up runner invocation raced the still-running generator and rejected absent candidate3/files.json before creating a phase plan/capture or starting an analyzer. Its traceback and exact command/hash are preserved in followup-preflight-race.json; generation then completed, and the unchanged runner executed only on complete inputs. No historical complete capture or substantive retry is claimed.
- Preparation history preserved: setup1 source/profile/positive/fourfalse parses pass but caller fixture rejects multiple code annotations in one comment. Fresh candidate2 changes only three comment delimiters, with23 failed/unstarted diagnostics; original successful parses reused only through exact source/header/profile identity. Source self-review initially counted identical mutex contracts globally, failed before substantive execution, then a named-function matcher passed; old reader/diff/log retained. No target/helper body/contract correction or production repair.
- Private target/helper declarations use late provider clauses identical to definition clauses after complete types. Private Common/os_port.h is verbatim to resolve relative noRTOS headers. Original unchanged helper C/H differences retained. No public contract installed. Copied initial-only setup/generation metadata in later views remains historical; actual argv identifies consumed view and driver.
- Completed proof reports require exit0, nonempty JSON, announced-count identity, unique(goal,behavior), full four-field goal identity and strict passed boolean iff Valid. Missing/timeout/parser/model exports are not zero-goal successes. False controls require named failed WP goal or source-bound first invalid Eva alarm and own nonbottom target return; Unknown/pruned/earlier-cut outcomes remain ineffective. Finite native aborts do not transfer formal control efficacy.
- Raw seven-column CSV continuations, statuses and duplicate multiplicities retained; only exact builtin-macro temporary directories normalize, with all remaining fields unchanged. Genuine solver/property-status variance is recorded separately. Full751 installed-share files and27856 native SDK files plus source/siblings/config/resolved tools/argv frozen before/after; not a whole-OS/plugin/shared-library provenance claim. Typed union, alignment, function-pointer and initialization model qualifications remain; no Bytes acceptance.
- No confirmed production defect or repair found in this bounded investigation. Prior2895-file LinkChange seal unchanged. Captured31 policy+15 feature tests pass. Local unreviewed submission; reviewed/accepted/certified=false.

From CycloneTCP: fresh baseline.py then candidate2/replay.py and evidence.py, native2/native_replay.py, candidate3/followup.py and candidate4/second.py --run BASE --out freshOUT under full_share_freeze.py. Read-only replay_validator.py takes explicit --run --primary --evidence --native --followup --second --out and optional --expect. Exact fresh source/config/argv required; solver/property variance kept separate.
