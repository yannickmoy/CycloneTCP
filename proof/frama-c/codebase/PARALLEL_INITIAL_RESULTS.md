# Parallel initial investigations: SNTP and IGMP

Installed-input provenance qualification: [full note](PARALLEL_MODEL_COVERAGE.md). Earlier extension-filtered manifests omitted some Why3 driver/configuration files; complete historical installed-share coverage is unestablished. Original results and limits remain recorded.

Two investigator handoffs were replayed by the coordinator in a separate snapshot of the current main tree. Both are recorded as investigated, reviewed=false and not certified. Main production C/H, target registry and installed models are unchanged. Candidate patches are retained as experiments, not installed public contracts.

| Target | Independent target WP | Actual scoped helper | Other evidence |
| --- | ---: | ---: | --- |
| sntpClientSetServerAddr | 36/36, 4 RTE; Typed union warning | sntpClientCloseConnection 13/13, 7 RTE | Modular caller43/44; combined8/8; five From clauses Valid |
| igmpHostInit | 50/54, RTE17/19 | netStopTimer4/4, RTE1/1 | Modular caller17/17; combined2/2 new termination/exits goals; three From clauses Valid including helper |

## SNTP scope and unresolved boundaries

Either null argument returns ERROR_INVALID_PARAMETER without pointed-to requirements or writes. For two nonnull arguments the candidate requires writable context, readable address and an initialized NULL socket. Self alias is retained; source/address/padding initialization and separation are not added. The candidate sets port and INIT state, preserves NULL socket, copies address length and confines writes to address/port/state. Full address-byte equality is native evidence only.

The actual close helper is checked only on its resource-free path. Its four connected-path runtime properties are Dead by explicit scope. The Typed IpAddr union-copy warning prevents certification despite all36 setter goals passing. One modular null-address caller frame remains unresolved. Eva leaves port/length postconditions Unknown after joins; combined WP closes them under the same model qualification. The five From clauses validate in five concrete local-storage call shapes, not arbitrary heaps.

The narrowed helper header would exclude ordinary cleanup after an open exchange: Deinit and GetTimestamp can call it with nonnull sockets. The completed affected-caller audit and coordinator replay confirm this restriction in four paired actual-body fixtures; no general helper interface is adopted. No global helper interface is adopted. See [worker scope and evidence](parallel-initial/sntp/WORKER_HANDOFF.md) and [coordinator replay](parallel-initial/sntp/coordinator-review.json).

Original and candidate native builds each execute1,280 setter calls over256 patterns, null/distinct/self cases and address/port boundaries. Four separate actual helper/setter sentinel processes abort on excluded open-socket use. False-post35/36 and bad-requirement9/10 reject their intended obligations. Strict caller compilation and token/preprocessing identity pass; production-unit builds retain only the documented pre-existing unused-parameter warning exception.

## IGMP scope and unresolved boundaries

The candidate requires a writable NetInterface and an initialized netContext pointer field; NULL and pointers to uninitialized live context objects are allowed because the pointee is not read. Initial output fields can be uninitialized. It guarantees successful return, copied netContext, self interface, IGMPv3 mode and four stopped timer flags, with initialization of those seven explicitly assigned fields. No whole-object or padding initialization is claimed.

Four independent goals remain open: post-memset input-pointer initialization/value, the byte/structure frame and memset destination validity. Typed warns about the structured-pointer-to-byte-pointer cast. Actual-body Eva validates39 target,6 helper and7 caller properties with no selected Dead/Unknown; the combined run adds only two new goals. Its concrete NULL/object-pointer context is not a universal proof. The actual netStopTimer body and exact existing contract are included. Libc memset remains the unchanged external model/builtin.

The public header sees an incomplete NetInterface type, so the richer field-level contract cannot be placed at its existing declaration. The failed parse is preserved. A proof-only declaration unit supplies the exact definition contract after the type is complete; ordinary header callers do not receive it. No core/net.h or token-checker policy change was made. See [worker scope and evidence](parallel-initial/igmp/WORKER_HANDOFF.md) and [coordinator replay](parallel-initial/igmp/coordinator-review.json).

Original and candidate native builds each execute513 cases with UBSan, including poisoned old output and a fresh uninitialized output. Strict builds and native preprocessing/token identity pass. The false-post control is0/1; omitting the input-pointer initialization invalidates the caller requirement and prunes downstream checks. Those Dead checks are not successes. Earlier Bytes results remain rejected diagnostics because the installed model has documented defects.

## Reproducibility and integration

The coordinator profile-preparation baseline timed out on all four initial targets; it is only a local configuration/command source. Worker120-second baselines remain separate evidence. Coordinator SNTP and IGMP replays reproduce the exact independent, modular, combined, native and negative-control results. Nonempty schedules have unique(goal,behavior) identities; before/after input hashes match and were rechecked before subsequent snapshot edits. All3,324 main C/H inputs still matched the captured integration baseline. A failed IGMP asset-copy attempt and resulting missing-fixture build failure are retained separately; the fresh complete replay passes its validator.

The review bundles contain annotation patches, captured originals, drivers, fixtures, worker reports, coordinator reviews and artifact hashes. Replay in an isolated copy: generate a fresh local baseline from original sources, apply only that candidate patch, then run its portable driver from CycloneTCP using --run and a fresh --out. SNTP also takes --assets pointing to its bundle. IGMP resolves assets beside its driver. Keep one Frama-C process and one prover job. The commands in the worker handoffs describe the baseline configuration. Do not apply narrowed helper contracts globally or interpret runner completion as certification.

Thirty-one policy and fifteen feature tests pass after importing the maintained proof assets. [Machine-readable integration index](parallel-initial-results.json) binds worker/coordinator artifacts and the main-source check. DHCP/DHCPv6 remains a separate pending handoff; router/snooping deinitialization and SNTP caller impact are active follow-ups.

## Installed-model and affected-caller supplements

Fresh coordinator replays reproduce both initial results with an additional outer freeze over283 installed model/header/tool inputs. These match before and after each complete run. The original source-only SNTP runner manifest is retained alongside this supplement, rather than represented as having captured installed files itself.

The coordinator also reproduced all nine entries of the [SNTP caller audit](parallel-initial/sntp/caller-followup/FOLLOWUP_CALLERS.md). Four pairs cover Deinit and GetTimestamp's invalid-state, short-response and valid-response completion paths. The actual close-call requirements are all Valid for NULL sockets; nonnull local Socket storage validates readability/initialization but invalidates the NULL-socket requirement and prunes the continuation. A separate null-argument fixture bypasses close and validates its error assertion. Focused independent caller checks remain0/3 and0/4. These are call-requirement diagnostics, not full-caller safety proofs. Native follow-up evidence is strict syntax only. Source audit establishes the ordinary connected lifecycle; the fixtures do not pretend to allocate live network handles.

The [portable follow-up driver](parallel-initial/sntp/caller-followup/verify_sntp_caller_followup_portable.py) takes --run, --out, --assets and --prior-artifacts. Its maintained bundle includes the caller fixture and prior-artifacts directory. The explicit prior-artifact option corrects the first diagnostic driver's assumption that handoff files lived beside the checkout. The coordinator replay freezes395 installed Frama-C/Why3 source/header/model inputs, plus project dependencies and replay assets; all hashes and prior-artifact identities remain stable. [Coordinator caller review](parallel-initial/sntp/caller-followup/coordinator-review.json) separates selected caller obligations from unrelated Dead rows.

Another31 policy and15 feature checks pass after importing the portable follow-up assets. Neither caller is marked investigated on this limited regression audit; lifecycle investigations are separate active work. Main production C/H remains unchanged.
