# DNS-SD Init/Deinit source-bound investigation

Targets: `dns_sd/dns_sd_responder.c:dnsSdResponderInit:1` and `dnsSdResponderDeinit:1`. This is functional return, initialization, memory, frame and dependency investigation on the measured DNS-SD-enabled, no-RTOS, trace-inactive profile. It does not establish a general public API certificate. Reviewed, accepted and certified remain false.

The original target source is SHA256 `6069f14c6655e190b01e6214fcba954b76be320bd5fab3fd06480ac94db45410`; its header is `e8f1c8475d63dcadaba6f99c6a26518cf183d1f4fb61760302b7f77e73fed9fe`. Production implementations/models/configs are unchanged. The source-private candidate is not central shared acceptance. No ordinary project Init/Deinit caller was found: the canonical scan excluded the defining TU, and the final reader separately checks that TU has only each exact definition. `lifecycle` is a constructed harness, not an ordinary caller proof.

Init's early behaviors preserve actual ordering: NULL context/settings returns before unrelated reads; NULL interface avoids services/count reads; NULL services avoids count; zero count avoids output writability. The success domain requires only reached settings/interface fields initialized, writable context/service array/attachment, existing lock helper readability, and precise separation protecting fields reread after context clearing and attachment. The domain allows settings stored in service-array storage because all settings are copied before the clearing loop. It is intentionally not an arbitrary-overlap theorem. Native overlap experiments additionally depend on the captured compiler/ABI and object-model assumptions; they do not prove portable effective types or pointer provenance. The two existing `context_separated_services` labels name different formulas; clause identity must include source/formula, not label alone.

Deinit NULL reads/writes nothing. The nonNULL domain protects context/netContext/interface rereads and the interface attachment, allowing unused service storage. Actual order is lock, detach, unlock, zero context. It neither frees a message nor clears/services/frees the service array. Its postcondition is initialized zero bytes, not a portable theorem that zero bytes represent NULL pointers. The memset contract, Typed pointer-validity/cast/initialization and byte-frame obligations remain explicit.

Four interfaces are imported into original bodies: both targets and the actual no-RTOS acquire/release mutex bodies. Only the selected target C/H interface comments are stripped in the temporary view; other helper clauses remain original. These are external source-private replacement candidates, not production public-header updates. The mutex clauses exactly match the existing `common_helpers.h` USE_NO_RTOS variant, discovered by the full canonical lookup after draft/zero-goal preparation but before substantive execution. Actual netLock/netUnlock bodies and unchanged C/H contracts are checked independently. Empty mutex bodies produce a real one-goal JSON frame schedule each; console trivial termination/exit simplifications are not extra exported goals. Standard libc memset remains a model assumption, not an independently proved libc implementation.

Initial evidence is immutable. It has 501 effective interfaces/three actual translation units and no Init loop annotations. The initial normalized-body guard failed after three successful zero-goal parses because Importer adds one redundant compound around four unchanged loop statements. The continuation reused those existing parses and accepts exactly that no-declaration/no-label/no-jump scope pattern; no general normalized-C equivalence is inferred. Initial canonical diagnostics separately preserve missing-PATH and UTF8-comment failures. The canonical source scan correction uses Latin1 for byte-preserving ASCII identifiers.

The final bounded revision changes exactly five From lines, retaining old direct terms and adding explicitly indirect guard fields. This weakens the permitted dependency guarantee while retaining the input domain and all postconditions/helper specifications. It does not add SELF dependencies or an initialized-pointer bridge. One checked Init loop block adds eight invariants, a loop frame and a variant. Bounds/list/count use Pre settings values to preserve the permitted settings/service overlap. All establishment/preservation/frame/variant obligations remain real proof obligations; finite Eva validity is not a universal proof.

Separately, final formal source closure adds unchanged actual `core/socket.c` to provide the real `SOCKET_DEFAULT_MSG` initializer. Initial extern-only materialization expanded a large unused graph; this is preserved as an original source-set limitation. Final 530 effective interfaces have exactly the two target interface changes among the common 501; 29 newly visible interfaces are source-bound but unproved. They are not successful providers. All 3372 source/header token identities and exact sidecar/consumption bindings were audited. A separate 24-command strict/preprocessing/header check validates six actual-M sets and four byte-identical preprocessing comparisons for the final target and original/final socket unit. It executes no native program.

Initial and final independent, combined, helper, finite Eva/From and selected-loop schedules are reported separately. Both actual-body Eva/From and fresh independent WP run on the final frozen snapshot; no saved-state reuse. The selected loop/frame schedule does not include every RTE/callee obligation. Complete nonempty reports require exit0/no timeout and exact four-part goal identity, unique goal/behavior and passed/Valid consistency. Missing, timed-out, empty or malformed exports are diagnostic only. All literal seven-field TSV rows, wrapped behavior rows and duplicates are preserved. Overlapping schedules are never added. `Considered valid` helper specifications and Dead/pruned contexts are not body proofs.

Native evidence uses the original three-unit closure and initial annotations, separately from final formal annotations/source closure. There are four actual runs of 34 cases each: 32 Init calls, 28 Deinit calls and two direct mutex calls per run. Five exact-type delegates call actual netLock/netUnlock/acquire/release and libc memset; no successful network/provider substitute. Positive callbacks are copied but unexecuted; a direct abort control checks that excluded callback boundary. There are 22 strict controls plus two separate context/attachment-overlap ABI observations. Poisoned native unused fields do not substitute for Eva uninitialized storage.

Control1 is an eight-byte READ starting at offset0 of a one-byte settings allocation; the first invalid byte is offset1 and seven accessed bytes lie outside. Control4 is a WRITE SEGV in the captured libc memset frame, with no reported write width; none is inferred from vector implementation or page protection. NULL NetContext controls reach actual netLock. The context/settings alias reaches a NULL-interface member read after context clobbering. NonNULL Deinit with NULL interface faults at its attachment write. Separate mode8 detachment clobbers an overlapping context.netContext and faults at actual netUnlock; this is outside the candidate separation domain and is not a portable overlap theorem. Other controls use exact false-result/state/return/frame assertions or the direct excluded callback abort. The falseMutex local assertion is not a sensitive universal helper-frame test.

Native preparation01 failed on the fixture's unistd/project sleep-macro include order, before any link/program. Native v2 changes only header order and reuses nine exact successful earlier nonfixture checks; it runs the remaining 55 preparation commands once. Actual native execution then has 88 exact commands, 16 before/after actual-M sets, four symbol checks and four linked-runtime dependency checks. Strict compile outputs are empty; recorded common `-Wno-unused-parameter` remains, with no additional object-specific diagnostic allowance. Symbol names plus ldd establish binding evidence, not a general runtime identity theorem. Initial native counts are not relabeled as new final executions merely because final source preprocessing matches.

Full runtime captures include Frama/Opam/GCC/Python trees, installed shares/plugins/Qed/Why3, compiler children/startfiles, transitive ELF dependencies and SDK headers. Actual linked binaries' dependencies are checked against the before-manifest. Earlier narrower diagnostic captures and all failures keep their original chronology. Canonical catalogue files are read-only source-bound references, not modified acceptance state. Policy/feature tests are run under a separate contemporaneous capture; their results are engineering checks, not proof closure.

No production fix is proposed from these model/alias controls. Arbitrary invalid storage or excluded overlap does not establish a defect in the documented successful-domain implementation. Ordinary user ownership/lifetime and general callback/concurrency/other backend behavior remain outside this no-RTOS scoped investigation.


Observed bounds retained for the final publication: initial independent Init announced257 goals then timed out90seconds without JSON; final Init announced278 then likewise exported no JSON. Neither count is a complete inventory or proof denominator. Deinit remains32/37 with10/11 RTE in both snapshots; its open pointer-value, memset validity, byte initialization/zeroing and frame goals are separate. The constructed lifecycle caller remains36/39 with0/1 RTE and open Deinit netContext/interface initialization requirements. No whole-function accepted set is inferred from selected schedules. Final combined nullInit167/169, one/two-service Init172/175, Deinit19/20, and lifecycle191/195 remain contextual/model-qualified results; their open function/loop frames are preserved by exact goal identity in the reader.

Final finite Eva reports all eight loop invariants Valid in initOne, initTwo and permitted settingsServicesAlias. Of three Init dependency clauses, context and interface attachment are Valid while the service array remains Unknown; raw computed SELF/dependency information stays visible rather than adding a broad SELF allowance. Sparse Deinit has two Valid dependency rows under its finite context. These are not universal dependency theorems. Missing-field/context inputs are separately Invalid requirements and pruned paths. The false-Init control reaches a real ERROR_INVALID_PARAMETER exit and triggers its named false-success alarm. False-Deinit and false-mutex also have raw Invalid assertion alarms, but the conservative reader does not classify an empty void end-state block as independently recognized nonbottom evidence; it retains those controls without promoting their efficacy. The WP false assertions remain unproved.

Model diagnostics are source-bound: WP skips unaligned-pointer and invalid-function-pointer RTE checks (`\aligned`/`\valid_function` unsupported). The Init callback value post mentions unsupported `\valid_function`, even though no callback is invoked. Actual memset has no explicit termination/exit clauses in the consumed model, so Frama generates defaults; this is not independently checked libc termination. Typed context/service-to-byte casts remain warnings. Adding the real socket constant produces a union/Hoare warning at core/socket.c:49; that additional source set must not be presented as removing all model risk. The source also exposes an incompatible function-type conversion at core/net.c:428 in an unrelated lifecycle path. All warning logs are retained; successful selected goals are qualified by the actual model and reached dependencies.

The initial read-only reader and native audit run under their own stable captures. Header-only/reader preparation failures, an unsuccessful revision-audit whitespace matcher and its exact correction remain external evidence. Eight earlier delivery anchors were rechecked unchanged; this is not a new complete rehash of all historical raw files. Final publication enumerates every task raw file and asset, and its own postseal check verifies those hashes. No later administrative output is silently included in a pre-existing manifest.


The final selected loop/frame schedule completed181/187 with zero RTE goals. Three invariant-preservation goals remain open: visited_initialized, visited_metadata and visited_names. The loop frame and two initialized-behavior function frames also remain open. Other selected successes, including variant goals, do not discharge these cuts or the missing full Init report. In particular, finite Eva validation of the eight invariants does not prove these universal preservation obligations. Final42-stage execution closed unchanged with56,616 inputs; the initial read-only formal audit closed unchanged with51,821 and the native audit with52,096.


| Initial schedule | Passed/total | RTE passed/total | Completed nonempty export |
|---|---:|---:|---|
| wp-osAcquireMutex | 1/1 | 0/0 | True |
| wp-osReleaseMutex | 1/1 | 0/0 | True |
| wp-netLock | 5/5 | 1/1 | True |
| wp-netUnlock | 5/5 | 1/1 | True |
| combined-nullInit | 163/170 | 0/0 | True |
| combined-initOne | 163/170 | 0/0 | True |
| combined-initTwo | 163/170 | 0/0 | True |
| combined-nullDeinit | 19/20 | 0/0 | True |
| combined-sparseDeinit | 19/20 | 0/0 | True |
| combined-lifecycle | 182/190 | 0/0 | True |
| wp-dnsSdResponderInit | None/None | None/None | False |
| wp-dnsSdResponderDeinit | 32/37 | 10/11 | True |
| wp-lifecycle | 36/39 | 0/1 | True |
| wp-falseInit | 30/31 | 0/0 | True |
| wp-falseDeinit | 8/9 | 0/0 | True |
| wp-falseMutex | 2/3 | 0/0 | True |

| Final schedule | Passed/total | RTE passed/total | Completed nonempty export |
|---|---:|---:|---|
| wp-osAcquireMutex | 1/1 | 0/0 | True |
| wp-osReleaseMutex | 1/1 | 0/0 | True |
| wp-netLock | 5/5 | 1/1 | True |
| wp-netUnlock | 5/5 | 1/1 | True |
| combined-nullInit | 167/169 | 0/0 | True |
| combined-initOne | 172/175 | 0/0 | True |
| combined-initTwo | 172/175 | 0/0 | True |
| combined-nullDeinit | 19/20 | 0/0 | True |
| combined-sparseDeinit | 19/20 | 0/0 | True |
| combined-lifecycle | 191/195 | 0/0 | True |
| wp-dnsSdResponderInit | None/None | None/None | False |
| wp-dnsSdResponderDeinit | 32/37 | 10/11 | True |
| wp-lifecycle | 36/39 | 0/1 | True |
| wp-falseInit | 30/31 | 0/0 | True |
| wp-falseDeinit | 8/9 | 0/0 | True |
| wp-falseMutex | 2/3 | 0/0 | True |
| wp-init-loop-and-frames | 181/187 | 0/0 | True |

Schedules overlap; these counts are not added. The initial and final dependency guarantees/source sets differ. Full four-part goal identities, seven-field CSV, failure exports, controls and argv are in the external read-only reports.

Evidence: /home/moy/framac-proof-evidence/dns-sd-lifecycle-20261230/init-deinit
Result SHA256: 3f413193608aa6182023427dbb2bbd4f299289143567958317b3bf5cb47b489c
Assets: 84; raw files: 14708; closed stable captures: 21. Captured31 policy+15feature tests passed. Worker self-review only; reviewed/accepted/certified=false.
