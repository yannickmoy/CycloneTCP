# Parallel IGMP deinitializer investigations

Installed-input provenance qualification: [full note](PARALLEL_MODEL_COVERAGE.md). Earlier extension-filtered manifests omitted some Why3 driver/configuration files; complete historical installed-share coverage is unestablished. Original results and limits remain recorded.

The coordinator reproduced both scoped deinitializer investigations in its integration snapshot. Each target proves37/42 independent goals; five obligations remain open. Both remain reviewed=false and uncertified. Candidate annotations stay in private proof views; main production C/H, the target registry and installed models are unchanged.

| Target | Independent target | Actual helpers | Modular caller | Combined new goals |
| --- | ---: | ---: | ---: | ---: |
| igmpRouterDeinit | 37/42; RTE11/11 | 12/12 | 15/17 | 8/8 |
| igmpSnoopingDeinit | 37/42; RTE11/11 | 12/12 | 15/17 | 8/8 |

The active no-RTOS scope requires valid context, initialized netContext/interface fields, a readable NetContext, writable NetInterface and context/interface separation. Other fields, mutex values and initial interface attachment need not be initialized. NetContext separation is not added. The NULL path returns without writes and proves all eight absent-behavior obligations. Intended outputs are detached interface attachment and zero, initialized char bytes across the context; zero bytes are not promoted to a universal typed null-pointer representation claim.

The actual netLock/netUnlock bodies each prove5/5, including one RTE goal. Actual empty no-RTOS mutex helpers each prove1/1 with an explicit no-direct-RTE exception. Their existing common_helpers declarations are checked against real bodies under each exact profile. No backend stub or successful hardware provider is used. Each total independent schedule is49/54, including helper obligations.

The remaining target goals concern memset destination validity, initialized attachment, zero/initialized byte postconditions and one frame. All eleven target RTE goals passing therefore does not establish safety independently of unmet callee requirements. Both modular callers prove all five scheduled target requirements but leave zero/initialized byte assertions open. Typed structure-to-char-pointer limitations and the unchanged local libc model remain explicit.

Actual-body Eva validates all52 selected properties per target, including two From clauses, in a caller choosing NULL or attached fresh local objects. Both branches survive. Combined WP adds only eight behavior/termination/exits obligations; its64 selected Valid property rows do not constitute an independent general proof. The context does not cover arbitrary heaps/aliases or RTOS/concurrency behavior. Alignment/function-pointer guard limitations remain; an unrelated task callback warning is not certified by these selected checks.

Each original and candidate native build executes770 actual-body cases with UBSan: NULL,256 byte patterns crossed with three initial attachments, and fresh uninitialized output. Checks cover every cleared context byte, detachment, remaining interface bytes and the complete network object frame. Direct controls execute real empty mutex functions with NULL and real lock/unlock on poisoned live NetContext storage. Strict builds use the documented unused-parameter exception needed by the actual empty backend; source/header tokens and native preprocessing are identical.

Both false-post controls are nonempty0/2 schedules. Missing interface-field initialization invalidates the intended caller requirement and prunes seven downstream rows; those Dead rows are excluded. Earlier parsing, irrelevant synthesized-heap, stock-libc include-order and wrongly targeted zero-goal control attempts are preserved and rejected. The final replay inspects the parsed target specification, verifies local memset-model selection, matches provider/definition contracts exactly and checks unique nonempty goal schedules.

NetInterface is incomplete at the original public declarations. Private headers remove only the target fallback comment; exact declaration units introduce the field contract after the type is complete. Existing comment-only no-RTOS guards preserve native tokens. No public general contract or source-token policy change was installed.

The coordinator checks the worker's captured original files and exact final assets, reproduces the outcomes, and rechecks frozen inputs before subsequent edits. Its outer wrapper includes installed Frama-C and both Why3 model/source/header roots and tool executables. Thirty-one policy and fifteen feature tests pass after importing the maintained proof bundle. [Worker handoff](parallel-igmp-deinit/WORKER_HANDOFF.md) retains complete scopes and rejected diagnostics; [integration index](parallel-igmp-deinit-results.json) binds the evidence.

Replay from an isolated CycloneTCP copy with a fresh local baseline for [selection.json](parallel-igmp-deinit/selection.json). Run [replay.py](parallel-igmp-deinit/replay.py) --run BASELINE --out FRESH_OUTPUT, then [validate.py](parallel-igmp-deinit/validate.py) --out FRESH_OUTPUT. Assets resolve beside the scripts; the runner uses supplied candidate views without editing production files. For the broader installed-input bracket, invoke model_freeze.py --out FRESH_FREEZE -- python3 replay.py ... from that checkout. Keep one Frama-C process and one prover job. The validator verifies evidence integrity and explicitly leaves independent_complete=false.
