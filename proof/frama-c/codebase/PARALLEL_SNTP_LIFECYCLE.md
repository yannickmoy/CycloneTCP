# Parallel SNTP initialization and cleanup investigation

Installed-input provenance qualification: [full note](PARALLEL_MODEL_COVERAGE.md). Earlier extension-filtered manifests omitted some Why3 driver/configuration files; complete historical installed-share coverage is unestablished. Original results and limits remain recorded.

The coordinator reproduced the SNTP lifecycle results with frozen, byte-identical proof views. Init proves33/38 independent goals. Resource-free Deinit proves14/18, with its actual scoped close helper13/13. The general cleanup chain times out after90 seconds with63 announced goals and no JSON; no partial success is counted. Both targets remain reviewed=false and uncertified. Production C/H are unchanged.

| Attempt | Valid / total | Scope |
| --- | ---: | --- |
| Original Init and Deinit | 10/22 | Captured contracts, actual helper units |
| Candidate Init | 33/38 | NULL or writable complete context |
| Resource-free Deinit and close helper | 27/31 | Initialized NULL socket on active input |
| Default-context getter | 3/3 | Existing requirements; addressable private global |
| Explicit NULL-only Init and Deinit | 26/26 | Early return/no-op paths only |
| Combined Init/getter | 15/15 new | Constructed initial-global context |
| Combined connected cleanup | 10/10 new | Local UDP socket, empty groups/receive queue |

Init does not require prior context initialization or separation. Its intended guarantees cover status, termination, bounded writes, default state/version/timeout, NULL socket and initialized output. Remaining obligations are memset validity, the getter's private-global validity requirement, socket/whole-object initialization and one frame. Four direct RTE goals pass, which does not discharge those call requirements.

The resource-free Deinit view requires writable active context and initialized NULL socket; it cannot replace the general API contract. Four goals remain for memset validity, zero/initialized bytes and one frame. The actual close helper proves13/13, including seven RTE goals. The destructor has no direct memory-access RTE goals because its memory operations are through callees; those requirements remain essential. The explicit context==NULL contracts exclude all active memory operations and are not general safety certificates.

The isolated getter proof uses only actual core/net.c, -wp-alias-vars netDefaultContext and -wp-no-init-const. Existing initialization/validity preconditions remain. Addressability removes an earlier implicit result/global separation hypothesis; it does not establish those preconditions for arbitrary Init callers.

Actual-body contexts preserve the broader connected path using the captured general close contract. Deinit reaches close, socketClose, netLock/netUnlock and the actual empty no-RTOS mutex bodies. The local UDP descriptor has empty membership slots and receive queue. Close has seven Valid active properties; socketClose has25 Valid and24 Dead checks for excluded backend paths. Both post-call assertions pass. The dead branches are not counted as coverage. From validates two Init return clauses and one resource-free byte dependency clause in constructed contexts.

Combined results retain the Typed union/structure-to-byte, pointer-cast and unsupported-alignment boundaries, existing libc model and incomplete general helper effects/termination contracts. No Bytes result is accepted. No full connected-backend or concurrency theorem is claimed.

Original and candidate native builds each perform770 actual target calls across256 patterns, NULL arguments, stale storage, init/deinit sequencing, guard bytes and empty UDP cleanup. Both pass. They link actual core/ip.c for IP_ADDR_UNSPECIFIED. Excluded multicast-update, TCP-abort and buffer-free backends are abort-only sentinels, each with a direct and caller-path control: all12 processes terminate with SIGABRT. Initial missing-constant native link failures are preserved as rejected diagnostics; only refined builds supply successful native evidence. SNTP tokens and full native preprocessing match. Caller syntax is strict; production-unit builds permit the pre-existing unused-parameter warnings.

The false version postcondition changes the specific version goal from Valid to unproved, yielding32/38 versus33/38. Calling the scoped destructor with a nonnull socket leaves the intended requirement open, yielding8/9. Every completed schedule is nonempty, exact and unique; passed rows have Valid verdicts.

The worker's portable driver still read scoped close annotations from its mutable checkout. The coordinator preserved that driver and supplied verify_sntp_lifecycle_standalone.py, which reads two explicitly bundled frozen helper files instead. Before any analysis, it checks all16 generated view hashes against the worker's tested views. The adapter changes no contract or production code. standalone-adapter.diff and adapter-record.json record this repair. Use the standalone driver for maintained replay; the older driver is historical evidence.

Replay in an isolated CycloneTCP checkout with a fresh Init/Deinit baseline. Run verify_sntp_lifecycle_standalone.py --run BASELINE --out FRESH_RUN --assets ASSETS; then verify_sntp_lifecycle_refined.py --lifecycle-run FRESH_RUN --out FRESH_REFINED --assets ASSETS; finally verify_sntp_lifecycle_scoped_from_portable.py --lifecycle-run FRESH_RUN --out FRESH_FROM --assets ASSETS. All scripts and captured originals are in parallel-sntp-lifecycle. Keep one Frama-C process and one prover job. Wrap each stage with model_freeze.py for the broader installed-input bracket.

Coordinator profiles match after checkout-root normalization. Frozen manifests include395 installed source/header/model files; the outer wrapper includes402 model/tool inputs. Exact selected property rows, schedules and native results match the worker. Thirty-one policy and fifteen feature tests pass after import. [Worker handoff](parallel-sntp-lifecycle/WORKER_HANDOFF.md) retains the full limitations and historical evidence; [machine record](parallel-sntp-lifecycle-results.json) binds the results and hashes.
