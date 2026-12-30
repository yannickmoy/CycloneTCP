# Parallel IGMP host report and leave sending

Both targets remain reviewed=false, accepted=false and certified=false. Only the V1 Leave early-return scope closes independently: readable initialized compatibilityMode==V1, no writes, termination and no abnormal exit, with interface and group-address storage unused. Report and the general allocation/send/ownership chain remain partial. Fresh coordinator outcomes appear below.

Report allocates before every context read, so actual allocation failure can leave even NULL context unused. Allocation success reaches At, mode read, eight-byte message writes/checksum, then interface/send/free. Its generic entry contract stays unchanged; two new assertion cuts for mode/interface validity and initialization remain unproved, and downstream proofs can depend on them. Leave reads mode before allocating; only V1 returns immediately. Other modes and real allocation failures are native diagnostics outside the narrow formal theorem. Report emits V1 type only for exactV1, otherwise V2; Leave uses its fixed type and all-routers destination. Both ignore send errors and call actual Free.

Historical independent Leave60/60 includes21/21 RTE; Report27/61 includes23/37. Length24/24, At43/59, allocation7/10, Free9/11 and Send35/62 remain separate helper evidence. Free's richer definition and fallback header differ exactly as captured; no header-only ownership guarantee is inferred. Scoped Leave/checksum definitions match private providers; no scoped public contract is installed. No initialization bridge, byte-word assumption or contract refinement was introduced.

Eight-byte checksum portfolio574 and false-post72 attempts time out at100 seconds without JSON. A distinct Qed-only report exports574 unique keys,449 Valid with116/155 RTE; it is an inventory diagnostic and is never added to portfolio evidence. The actual cast/alignment/carry/fold implementation and its original loop annotations remain. Unsupported checks and Typed warnings stay explicit.

Partial-local V1 caller6/6 and readonly-global4/6 are distinct; global initialization/known-mode obligations remain open with no-init-const. Checksum4/7 and buffer3/14 callers remain conditional, separation1/2 as intended. Actual-body Eva Leave contexts each have23Valid/130Dead; checksum76Valid/4Unknown/75Dead and Unknown From; buffer67Valid/6Unknown/97Dead with1Valid/1Unknown From. Six missing-requirement and two actual-body false-post controls reject. Leave false WP2/3 retains its reachable false return unproved; later branches are pruned. Send-enabled HostTick/StateChangeEvent continuations are inspected but not freshly proved.

Each original/candidate uninstrumented native binary checks144 constructed IPv4 broadcast-source error/cleanup frames,16V1 early frames and262144 checksum seed/alignment cases, plus partial/readonly Leave and an additional readonly Report. Actual allocation, buffer access, checksum, IPv4 header/router-alert construction and source rejection execute; later services abort. Context bytes stay unchanged while actual identification/statistics counters change. These direct constructed contexts do not establish Init acceptance, successful transmission, portable effective-type/provenance or network reachability.

Separate malloc/free observer binaries delegate to real libc and check144 allocations/frees pervariant, zero borrowed frees. Actual preflight measures payload74/data152. After real SetLength clears the chunk descriptor, observers check initialized still-live IGMP8/IPv4+option24 bytes via that allocation-relative offset, then call real free. Wrong-format and borrowed-free controls abort. The preserved first fixture build failed on private MAX_CHUNK_COUNT; an alternative cleared-pointer idea was never executed and is not reported as failed evidence. Eight isolated64MiB actual-libc exhaustion processes preserve Report(NULL)/poisoned-object and LeaveV1/V2 early paths; positive exhaustion counts are not emitted or treated as stable. Process exit releases held blocks. Total28 abort executions and2 trace-profile rejects remain separate.

All28 selected/linkable actual definitions have exact preprocessing prefixes and per-variant hashes; selection is not universal execution. Raw preprocessing is byte-identical and token-identical. Selected and caller builds retain strict Werror; whole-TU syntax separately qualifies existing sign-compare/incompatible-pointer warnings. All26 complete CSV reports preserve seven fields, literal continuations and multiplicities. Every phase captures751 installed share files and27856 native compiler/system headers;28 native dependency units are checked, with six resolved tool executables and explicit generated profiles/commands. This is not a complete OS/runtime image. All historical versions and the prior923-file HostQuery seal remain available; no metadata exception.

Integration requires31 policy and15 feature tests. No executable production or installed-model changes. See the [worker handoff](parallel-igmp-host-send/WORKER_HANDOFF.md), [coordinator review](parallel-igmp-host-send/coordinator-review.json) and [machine record](parallel-igmp-host-send-results.json).

Fresh coordinator replay preserves all176 recorded argv and all exported goal outcomes, stage statuses, tracked warning counts and full portable warning blocks; all four finite Eva status inventories agree. Across26 raw property reports, only42 ethUpdateErrorStats generated builtin-directory pairs differ; every other field, status and duplicate multiplicity equals. Native dependency differences are24 occurrences of one generated net_config.h absolute include path: included configuration hashes and every other byte/dependency match. Raw captures, hashes and the failed original portability check remain preserved; read-only relocation validation required no proof/native rerun.

| Schedule | Coordinator result | Runtime checks Valid/total |
|---|---:|---:|
| primary/igmpHostSendLeaveGroup | 60/60 | 21/21 |
| primary/igmpHostSendMembershipReport | 27/61 | 23/37 |
| primary/igmpSendMessage | 35/62 | 31/50 |
| primary/ipAllocBuffer | 7/10 | 5/8 |
| primary/ipCalcChecksum | No JSON; announced 574 | Unavailable |
| primary/netBufferAt | 43/59 | 15/21 |
| primary/netBufferFree | 9/11 | 0/0 |
| primary/netBufferGetLength | 24/24 | 9/9 |
| evidence/checksum-qed-inventory (Qed inventory only) | 449/574 | 116/155 |
| evidence/false-igmpHostSendLeaveGroup | 2/3 | 0/0 |
| evidence/false-ipCalcChecksum | No JSON; announced 72 | Unavailable |
| evidence/proofBuffer | 3/14 | 0/0 |
| evidence/proofChecksum | 4/7 | 0/0 |
| evidence/proofLeavePartial | 6/6 | 0/0 |
| evidence/proofLeaveReadonly | 4/6 | 0/0 |
| evidence/proofSeparation | 1/2 | 0/0 |

Only the readonly V1 Leave scope closes independently. Report includes two unproved assertion cuts and an unresolved allocation/send chain. The checksum Qed inventory is diagnostic, never additional portfolio evidence; no partition or union is claimed.

Goal outcome differences: {}

Stage status differences: {}

Warning differences: {}
