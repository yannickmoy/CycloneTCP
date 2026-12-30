# DNS-SD Register/Unregister: source-bound investigation

The selected functions are `dnsSdResponderRegisterService` and `dnsSdResponderUnregisterService` in `dns_sd/dns_sd_responder.c`. Both received actual-body Eva/From, combined Eva→WP, and fresh independent WP attempts. The general functions remain unresolved. Worker self-review is separate from coordinator integration and acceptance: reviewed, accepted and certified are false. No production implementation or installed model was changed in this investigation.

## Sources, profile and interfaces

The original target C SHA256 is `6069f14c6655e190b01e6214fcba954b76be320bd5fab3fd06480ac94db45410`; its header is `e8f1c8475d63dcadaba6f99c6a26518cf183d1f4fb61760302b7f77e73fed9fe`. The already integrated five-formatter repair source is `9cd13d3b05d34504ab5f3eb811453ac27e7028798cc2b5497ae69605b979e1ae`. Those prior repair results are not helper certificates for this batch. The frozen private source root is the external send-probe/snapshot03/project tree; no mutable main production source or registry is an active proof input.

The measured configuration uses no RTOS, IPv4, IPv6, mDNS and DNS-SD responder support, 64-bit size_t, 32-bit int, 32-byte instance/service limits and 128-byte TXT capacity. The original measurement requested nonexistent `DNS_SD_SUPPORT` and correctly found it absent. `PROFILE_INTERPRETATION01.json` binds the actual `DNS_SD_RESPONDER_SUPPORT=ENABLED` guard to the same captured macro output. Absent trace macros are not explicit zero definitions. Actual native preprocessing is retained.

Canonical source/template resolution, publication metadata and effective-contract checks precede both formal batches. Eight canonical bindings and all 761 effective interfaces match in the original-body importer view. Only the two target interfaces and exact no-RTOS acquire/release mutex interfaces are materialized as candidates. Target C/H mirrors are stripped in the private view to avoid duplicate imports. All other helper declarations, definitions, loops and assumptions remain unchanged. Candidate publication is private reusable source, not a central acceptance decision; affected consumers and unresolved interfaces remain in the canonical audit. No ordinary project C caller of either target was found; `registerThenUnregister` and other entry functions are constructed finite callers.

Formal analysis compiles 21 actual C units. Native analysis compiles 20 plus the fixture; `core/socket.c` is formal-only. `SOURCE_SELECTION01.json` gives exact paths/hashes. There are no fabricated successful providers or generated interface units replacing actual bodies. Unresolved downstream network and library contracts remain modular assumptions. Installed/local string semantics, Typed pointer/union initialization and the no-RTOS profile are explicit boundaries. Other memory models were not substituted.

## Actual order and candidate domain

Register rejects any NULL argument before reading context fields. It then reads the service count, checks the index, measures instanceName, and only after that guard measures serviceName. The candidate preserves those early unused-input paths with guarded requirements. The ordinary candidate uses the actual StartProbing helper's full array writability and separation from count/list/network controls, without asserting whole-array initialization. Old first-name initialization is required; the second first byte is required only when actually reached.

After locking, Register caches the selected slot. Nonempty old instance and service names call actual Goodbye; its error is ignored. Instance copying precedes service copying, so a first write can affect the later source. Scalars are stored before TXT scanning. The output capacity is bounded, but input reads are not globally bounded by that capacity: after capacity fills, the loop can continue scanning until a delimiter/NUL before testing the next item. A readable 129-semicolon prefix can exit without a NUL; a one-byte unterminated source cannot be treated the same way. Accordingly the candidate does not assume a fully terminated/initialized metadata string merely to close the proof. Deeper memory, memcpy/strcpy separation, old Goodbye and lifetime obligations remain open. No universal original-input name-copy postcondition is claimed under permitted aliases.

Actual StartProbing resets every service state in the context, not only the selected entry. Unlock rereads the context's network pointer. The candidate's separation requirements protect those control reads in its narrower ordinary domain; they are not inferred for arbitrary caller overlap. General callback, network, ownership and asynchronous behavior are not closed by the no-RTOS tests.

Unregister similarly preserves NULL/index and short-circuit old-name paths. It locks, caches the selected pointer, optionally calls Goodbye, clears exactly the first instance/service bytes, and unlocks through a network reread. It does not erase the entire slot, reset states or free the service array. Its candidate requires only reached field storage/initialization and separates those two written bytes from the network field. This field-level domain does not by itself prove defined whole-object pointer formation. The independent residue at `service = &context->services[index]` occurs before Goodbye; later clear and unlock obligations are separate post-Goodbye obligations. A failed helper frame cannot explain away the earlier pointer-model/domain gap.

## Initial and final formal attempts

The initial batch has 63 stages: one parse, six helpers, four selected behaviors, 37 finite Eva/From contexts, seven combined contexts and eight independent targets/controls. It produced 17 completed nonempty WP exports, eight fixed 90-second incomplete/missing exports, and 37 completed Eva invocations. Selected early Register 224/224, early Unregister 28/28 and inactive Unregister 13/13 are zero-RTE projections. They do not prove general memory safety. Independent Unregister was 68/75 with 17/23 RTE; Register and the constructed lifecycle caller timed out without JSON. Initial inactive Register announced 60 goals but exported none; that announcement is not an inventory or proof result.

The sole refinement adds six checked TXT-loop invariants and a loop frame: output cursor bound, metadataLen equality/initialization, and preservation of the three scalars. It changes no function/helper interface, entry requirement, executable body or context. No variant or general termination guarantee is added. Exact one-block reconstruction, untouched other C/H views and token identity are in `FUNCTION_BODY_DELTA02.json`; `REVISION.json` retains its earlier proposal chronology. The final batch reruns all initial modes on that snapshot and adds one invariant/frame projection (64 stages). Establishment, preservation, frame, RTE, call cuts and termination/exit results are kept separate. The final table below supplies only that batch's exported outcomes; earlier successes do not fill its missing goals. No second refinement was attempted.

Actual no-RTOS mutex, netLock/netUnlock, StartProbing and Goodbye bodies receive independent schedules. Initial StartProbing 39/39 including 10 RTE is this exact contract/body/profile result only; its finite state From clauses still contain Unknown/SELF dependencies. Initial Goodbye 8/21 with 19 scheduled RTE is not general helper closure. The final helper results must be read from their own rows. Assumed libc contracts and other downstream call interfaces remain explicit even when a target projection passes.

Finite sparse Unregister byte/result From observations are distinct from the unresolved Register/StartProbing dependency guarantees. Metadata self-aliasing produces the concrete five-byte sequence `[1,1,1,1,0]`; safe individual one-byte copies do not imply source preservation. Name-order alias contexts retain libc Unknown requirements/outputs. Poisoned native storage is initialized data and does not replace Eva uninitialized-field controls. Dead/pruned states and Unknown requirements are nonpositive evidence.

Five deliberately false postconditions are bound by exact source/hash/line and named property. A nonvalid WP goal demonstrates sensitivity, not logical refutation; unproved wrapper call, RTE, termination and exit goals remain separately listed. Eva effectiveness requires a recognized non-bottom target exit and no earlier/parallel requirement or loop-hypothesis cut. Void end-state recognition is conservative. Raw Invalid-or-unreachable rows alone are not positive reachable-path evidence. Literal seven-column TSV bytes, behavior continuations, duplicate multiplicity, unique four-part goal identities, strict passed/Valid verdicts, actual argv and missing/failed exports are preserved. Overlapping schedules are never added into a certificate.

## Native observations and controls

The initial native batch executed 302 commands, with original/candidate plain and ASan/UBSan builds. Each of four positive legs reported 810 Register matrix cases, 30 Unregister cases, three legitimate character-alias cases and two sparse/read-only-context cases (845 observer scenarios), plus nine early API checks. Each observed 420 ignored formatter failures and independently decoded 560 Goodbye records. These are finite captured compiler/ABI/libc observations, not universal alias/effective-type/provenance or delivery claims. Packet bytes and call order are checked against independent fixture oracles.

Eleven cross-translation-unit delegates call actual bodies, with compile-time signature checks. Same-TU StartProbing remains unwrapped and is checked through its actual source/effects. Same-TU calls inside net_mem need not traverse wrappers: absence of intercepted cleanup does not establish absence of cleanup or a leak. The sole excluded IP send backend aborts; both reached and direct controls trigger it. The exact existing socket_misc/IPv4-multicast/IPv6-multicast sign-compare policy is object-specific; original strict failures and permitted warnings remain in the preparation logs.

Thirty negative runs cover fifteen modes in each sanitized source variant: NULL network; undersized context and service; read-only service; old active service with NULL context; unterminated metadata; strcpy overlap; memcpy overlap; reached/direct IP boundary; deliberately false Goodbye-error propagation, trailing-item, state-preservation and full-erasure assertions; and a freed service object. Controls involving deeper fields/strings expose incomplete candidate obligations; they are not all excluded by unconditional entry requirements. The freed-object case is an off-lifetime local observation, not an ordinary caller exploit/reachability claim.

The first fault is source/frame-bound in the native audit. The undersized context READ4 and service READ1 begin at offset16 in a one-byte allocation: the intervening gap is15 bytes, while the actual out-of-allocation read widths are4 and1. Read-only storage reports a write signal without a trustworthy width. Unterminated metadata reads one byte at offset1 of a one-byte allocation. Freed service reads one byte at offset16 inside its former248-byte allocation; spatial inclusion does not restore lifetime. `native-audit01` originally confused gap-plus-width with accessed width for four numeric fields. The unchanged raw logs and old reader/result are preserved; `native-audit02` corrects only those fields and adds explicit geometry qualifications. `NATIVE_GEOMETRY_DELTA_AUDIT02.json` mechanically confirms other source/status/argv/category/count data are identical. No native rerun occurred for this postprocessing correction.

Four separate plain 32-MiB address-space-limited children retained18463 allocations before actual OUT_OF_RESOURCES. Register and Unregister ignored that actual Goodbye allocation error and completed their own changes. The count is environment-specific; no persistent resource theorem or successful allocator provider is inferred. NULL interface remains unused on the observed failed-Create path only.

Native execution is bound to the initial annotation view. Final-view diagnostics separately establish two literal preprocessing identities and unchanged consumed header hashes; they do not transfer formal claims or re-label runtime executions. The first final-identity attempt closed with exit1 after one successful GCC-M command because its contemporaneous capture omitted baseline net_config.h. That failure and coverage gap are retained. The corrected fresh diagnostic included the actual baseline path, completed eight syntax/preprocess/M commands, and closed64,391 inputs unchanged. It did not execute a native program or repeat substantive proof stages.

## Replay, integrity and conclusions

Source contracts/runners live in version-controlled `specs/{contracts,runners}/packages/dns-sd-lifecycle`; raw logs, sessions, captures, maps and manifests live under the external Register/Unregister evidence directory. `REPLAY.md` names explicit-path entrypoints. Original bodies are imported with staged includes and an effective-interface comparison before analysis. No saved state crosses attempts. Wall limits remain90 seconds, prover limit1 second and one prover/analyzer per lane; original baselines use15-second diagnostics only. The baseline inner runner returned1 while its capture wrapper closed0 with unchanged inputs; neither status is a target proof. Both exact statuses are retained.

Each phase captures its exact source, configuration, contract and consumed header inputs before/after, plus the whole measured Frama/Opam/GCC/Python runtime and ELF dependency closure. Native binary dependencies are checked against the prior manifest. This is measured installation/runtime and actual-M header coverage, not an assertion about every possible SDK/library. Failed preparation/administrative observations retain their original scope. The initial map-generation KeyError occurred before execution; the corrected map is separate. Postprocessing capture does not extend historical coverage retroactively.

The result and seal bind all published source assets and raw files, all closed capture manifests, explicit initial/final schedule tables, the native audit and its corrections. Fresh captured31 policy and15 feature tests are reported separately after they actually pass. General function sets proved independently, combined, union and intersection remain empty. Useful scoped results and concrete native behavior are retained, but pointer formation, deeper string/storage/lifetime, Goodbye effects, dependency, model and caller obligations remain unresolved. No new necessary production repair is asserted from these invalid-memory or intentionally permissive-candidate controls.


| Initial schedule | Passed/total | RTE passed/total | Completed nonempty export |
|---|---:|---:|---|
| wp-osAcquireMutex | 1/1 | 0/0 | True |
| wp-osReleaseMutex | 1/1 | 0/0 | True |
| wp-netLock | 5/5 | 1/1 | True |
| wp-netUnlock | 5/5 | 1/1 | True |
| wp-dnsSdResponderStartProbing | 39/39 | 10/10 | True |
| wp-dnsSdResponderSendGoodbye | 8/21 | 6/19 | True |
| wp-early-register | 224/224 | 0/0 | True |
| wp-inactive-register | None/None | None/None | False |
| wp-early-unregister | 28/28 | 0/0 | True |
| wp-inactive-unregister | 13/13 | 0/0 | True |
| combined-emptyRegister | None/None | None/None | False |
| combined-twoRegister | None/None | None/None | False |
| combined-capacityPrefix | None/None | None/None | False |
| combined-nameOrderAlias | None/None | None/None | False |
| combined-sparseUnregister | 44/44 | 0/0 | True |
| combined-secondEmptyUnregister | 44/44 | 0/0 | True |
| combined-registerThenUnregister | None/None | None/None | False |
| wp-dnsSdResponderRegisterService | None/None | None/None | False |
| wp-dnsSdResponderUnregisterService | 68/75 | 17/23 | True |
| wp-registerThenUnregister | None/None | None/None | False |
| wp-falseRegister | 16/18 | 0/0 | True |
| wp-falseUnregister | 13/15 | 0/0 | True |
| wp-falseMetadata | 13/18 | 0/0 | True |
| wp-falseClear | 13/15 | 0/0 | True |
| wp-falseMutex | 2/3 | 0/0 | True |

| Final schedule | Passed/total | RTE passed/total | Completed nonempty export |
|---|---:|---:|---|
| wp-osAcquireMutex | 1/1 | 0/0 | True |
| wp-osReleaseMutex | 1/1 | 0/0 | True |
| wp-netLock | 5/5 | 1/1 | True |
| wp-netUnlock | 5/5 | 1/1 | True |
| wp-dnsSdResponderStartProbing | 39/39 | 10/10 | True |
| wp-dnsSdResponderSendGoodbye | 8/21 | 6/19 | True |
| wp-early-register | 224/224 | 0/0 | True |
| wp-inactive-register | 53/60 | 0/0 | True |
| wp-early-unregister | 28/28 | 0/0 | True |
| wp-inactive-unregister | 13/13 | 0/0 | True |
| wp-loop-register | 287/292 | 0/0 | True |
| combined-emptyRegister | 281/286 | 0/0 | True |
| combined-twoRegister | 281/286 | 0/0 | True |
| combined-capacityPrefix | 284/292 | 1/4 | True |
| combined-nameOrderAlias | 281/289 | 0/0 | True |
| combined-sparseUnregister | 44/44 | 0/0 | True |
| combined-secondEmptyUnregister | 44/44 | 0/0 | True |
| combined-registerThenUnregister | None/None | None/None | False |
| wp-dnsSdResponderRegisterService | None/None | None/None | False |
| wp-dnsSdResponderUnregisterService | 68/75 | 17/23 | True |
| wp-registerThenUnregister | None/None | None/None | False |
| wp-falseRegister | 16/18 | 0/0 | True |
| wp-falseUnregister | 13/15 | 0/0 | True |
| wp-falseMetadata | 13/18 | 0/0 | True |
| wp-falseClear | 13/15 | 0/0 | True |
| wp-falseMutex | 2/3 | 0/0 | True |

Schedules overlap; these counts are not added. The final function/helper interfaces and source sets equal initial ones; only checked loop annotations differ. Full four-part goal identities, seven-field CSV, failure exports, controls and argv are in the external read-only reports.

Evidence: /home/moy/framac-proof-evidence/dns-sd-lifecycle-20261230/register-unregister
Result SHA256: 1f6d4cb7e4b00e7c1c9d718bb79703696d2bf8610748dba8d4994343c960a6f0
Assets: 63; raw files: 16418; closed stable captures: 19. Captured31 policy+15feature tests passed. Worker self-review only; reviewed/accepted/certified=false.
