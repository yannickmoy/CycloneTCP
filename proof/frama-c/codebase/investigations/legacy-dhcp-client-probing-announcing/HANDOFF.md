# DHCP client Probing / Announcing — source-bound investigation

Both targets remain **investigate; reviewed=false, accepted=false, certified=false**. Production executable bodies, installed models, shared features and central queue were not changed. The initial candidate covers only unconditional entry reads and admits unsafe reached paths. No full API closure follows from a modular caller, finite native observation, or partially proved schedule.

## Source order and exact initial domain

Both handlers cache `context->interface` and `ipAddrIndex` before sampling the actual volatile clock, then compare that sample with the wrapped timestamp-plus-timeout deadline. Therefore their initial contracts require a structural context pointer and initialized readable interface/index/timestamp/timeout **fields**, without requiring pointed interface storage, an index bound, a writable whole context, state/running/count initialization or callback/network storage. A future call can legitimately carry NULL interface and UINT_MAX unused index, including readonly storage. An entry assignment to systemTicks does not fix a subsequent volatile sample.

Probing reads the cached interface/index conflict flag before testing count. A conflict invokes the existing functional RNG wrapper, actual SendDecline (return ignored), then ChangeState(INIT,0). The source comment mentions a ten-second wait, but the actual argument is zero; the investigation preserves the code and makes no protocol/reachability claim. A nonconflict low count calls actual ARP Probe, ignores its error, writes the first cached sample/probe delay and increments the reread count. Otherwise it writes the cached address state VALID before ChangeState(ANNOUNCING,0).

Announcing has two independent `if` statements. A low count calls actual ARP Request, ignores its error, writes the first sample/announcement interval and increments the reread count. The next test can immediately complete in the same invocation; the captured announcement count is one. Completion invokes profile-dependent mDNS, then DumpConfig, then ChangeState(BOUND,0). No CheckTimeout call occurs in either target.

ChangeState takes its own later sample, writes timestamp/timeout/count/state, then may unlock, call an application callback and relock using reread context fields. Decline caches its own interface before allocation, constructs fields/options, invokes an options callback, then uses a cached interface together with reread context netContext before freeing the packet. Its callback can change fields consumed by the later ChangeState. Actual ARP helpers retain NIC traversal, address selection, allocation, Ethernet formatting, free and error effects. No successful backend, allocator outcome, helper frame, callback lifetime or initialization bridge is invented.

The measured profile has mDNS disabled and no RTOS; IPv4 address-list size and probe/announcement counts are one. `DHCP_TRACE_LEVEL` is absent from the complete macro inventory: its preprocessor test evaluates it as zero against INFO=4. This is not a claim that the macro is explicitly defined as zero. Consequently DumpConfig's trace body is excluded. NET_IF_STATS_SUPPORT is disabled. Other effective macros are recorded exactly. Enabled mDNS/trace paths are source-audited and outside proof/native coverage. The profile does not silently disable features during investigation.

## One Announcing-only refinement

After the complete initial proof/native captures closed and their 1,043-file seal was independently verified, one mapped refinement changed only Announcing. It retains all entry-prefix requirements and adds initialized readable count at least ANNOUNCE_NUM, initialized NULL state callback, and writable timestamp/timeout/count/state. There is no pointed-interface/netContext storage requirement and no entry-state initialization requirement. Probing, all helper clauses/bodies, and statement annotations remain unchanged. The coordinator reviewed the 181 assets and 14 exact changes before substantive execution.

This scope skips the actual ARP branch. A future sample performs no writes; a due sample reaches the actual trace-disabled DumpConfig, then ChangeState with a separate later sample. The candidate proposes termination, no exits, a four-field frame/dependencies, initialized timer/count, old-or-zero timeout/count and a state post guarded by `\initialized{Pre}(&context->state)`. That is the only post reading old state. A separate count-zero post describes final BOUND state and zero timeout without reading old state. No timestamp value or due/future condition is inferred from entry/exit systemTicks. From's old-state zone does not introduce an initialization premise.

These are proposed target clauses, not added helper guarantees. Actual disabled-trace DumpConfig makes no writes; ChangeState's four member writes precede reading the distinct callback field. This source observation does not discharge modular weak-helper frame, initialization, termination or callback-preservation cuts. Empty independent DumpConfig evidence remains nonpositive. There is no local assertion, callback preservation premise or clock-result initialization/equality bridge.

Legitimate pending-announcement ARP success/error/OOM calls, non-NULL callbacks, readonly future calls and future calls whose unused count/callback fields are uninitialized are excluded explicitly. The four bounded modular callers include sparse state, future, wrapped-deadline known-state and actual Tick entry. Prior broad callers and admitted controls stay in the initial archive; they are not silently reclassified as satisfying the refined contract. Missing count/count guard/callback controls are modular diagnostics, and no const-local writability control is claimed.

## Formal evidence

Every substantive command keeps Typed, one prover job, the one-second portfolio and 120-second command wall limit. Actual source units are supplied; callee specifications and actual-body proofs remain distinct. All warnings, successful nonempty goal schedules, four-field identities, unique `(goal,behavior)` pairs, boolean passed/Valid agreement, actual argv and full seven-column CSV continuations/duplicates are retained. Empty/missing exports do not certify a helper or target.

| Schedule | Valid / goals | RTE valid / goals |
|---|---:|---:|
| bounded/dhcpClientStateAnnouncing-false-post | 0/1 | 0/0 |
| bounded/independent-dhcpClientStateAnnouncing | 41/55 | 23/25 |
| bounded/missing | 44/61 | 0/1 |
| bounded/ordinary-dispatcher | 2/20 | 0/3 |
| bounded/proofAnnouncingCompletedFuture | 28/28 | 0/0 |
| bounded/proofAnnouncingCompletedKnown | 30/30 | 0/0 |
| bounded/proofAnnouncingCompletedSparse | 28/28 | 0/0 |
| bounded/proofTickAnnouncingCompleted | 16/20 | 0/0 |
| primary/admitted-forward | 15/22 | 0/1 |
| primary/arithmetic | 6/6 | 0/0 |
| primary/arp-request-helper | 22/64 | 17/37 |
| primary/clock-helper | 2/2 | 1/1 |
| primary/decline-helper | 31/98 | 23/57 |
| primary/dhcpClientStateAnnouncing-false-post | 0/1 | 0/0 |
| primary/dhcpClientStateProbing-false-post | 0/1 | 0/0 |
| primary/false-separation | 0/1 | 0/0 |
| primary/independent-dhcpClientStateAnnouncing | 16/27 | 14/25 |
| primary/independent-dhcpClientStateProbing | 22/41 | 20/36 |
| primary/locks | 12/12 | 2/2 |
| primary/missing | 22/42 | 0/0 |
| primary/ordinary-dispatcher | 2/15 | 0/3 |
| primary/probe-helper | 16/46 | 13/28 |
| primary/proofAnnouncingComplete | 11/15 | 0/0 |
| primary/proofAnnouncingFuture | 15/19 | 0/0 |
| primary/proofAnnouncingSend | 13/17 | 0/0 |
| primary/proofProbingComplete | 13/17 | 0/0 |
| primary/proofProbingConflict | 15/19 | 0/0 |
| primary/proofProbingFuture | 15/19 | 0/0 |
| primary/proofProbingProbe | 13/17 | 0/0 |
| primary/proofTickAnnouncing | 6/10 | 0/0 |
| primary/proofTickProbing | 8/12 | 0/0 |
| primary/state-helper | 5/24 | 3/20 |

Incomplete attempts:

No missing completed report.

Empty or invalid selections:

- primary/dump-helper: Empty exported schedule: not proof, helper closure or successful control. No synthetic goal identity.
- primary/false-minimum: Ineffective/nonpositive stale selection: requested function absent. No missing/empty/unrelated output is successful control or proof.

The inherited `false-minimum` invocation requests `falseMinimum/wrong_minimum`, absent from the mapped negative fixture. The coordinator identified it before execution. Its original driver is preserved; the exact invocation is always an ineffective/nonpositive diagnostic, whether the tool returns an error, missing JSON, empty schedule or unrelated output. The reader classifies it separately and never synthesizes a fixture or goal. Disabled DumpConfig can likewise have no meaningful obligations under its default weak contract; zero/missing evidence is nonpositive, and a weak helper contract is not a useful caller frame merely because its own schedule closes.

The parameter-only arithmetic schedule checks wrapped deadline/count calculations and the fixed count-one comparison. Its result is not a theorem about an actual volatile sample, callback preservation, or a count reread after an arbitrary backend. It is not imported as a target helper guarantee.

Selected model warnings:

- primary/admitted-forward: 2 union-unsoundness warning(s), 0 Why3 unbound-variable diagnostics.
- primary/arp-request-helper: 2 union-unsoundness warning(s), 111 Why3 unbound-variable diagnostics.
- primary/decline-helper: 4 union-unsoundness warning(s), 180 Why3 unbound-variable diagnostics.
- primary/probe-helper: 2 union-unsoundness warning(s), 78 Why3 unbound-variable diagnostics.
- primary/proofAnnouncingSend: 2 union-unsoundness warning(s), 0 Why3 unbound-variable diagnostics.
- primary/proofProbingConflict: 2 union-unsoundness warning(s), 0 Why3 unbound-variable diagnostics.
- primary/proofProbingProbe: 2 union-unsoundness warning(s), 0 Why3 unbound-variable diagnostics.
- primary/proofTickProbing: 1 union-unsoundness warning(s), 0 Why3 unbound-variable diagnostics.

The full warning matrix also records skipped pointer-alignment/function-pointer checks, declaration merging and tool errors. Existing NIC/allocator declaration-definition mismatches and thin RNG declarations remain explicit. Actual local string-model headers are hashed; macCompAddr expands through osMemcmp and existing memcmp specification, while native tests use real libc. Packed fields, copy initialization, union and allocator boundaries are not repaired by native success. Bytes is not used for accepted evidence. Only functional RNG wrapper dependence is in scope, with no primitive/security/hardness claim.

## Callers, Eva and dependencies

| Actual-body fixture | Selected status totals | From status totals |
|---|---|---|
| bounded/proofAnnouncingCompletedFuture | {"Dead": 565, "Unknown": 4, "Valid": 60} | {"Unknown": 4, "Valid": 1} |
| bounded/proofAnnouncingCompletedKnown | {"Dead": 565, "Unknown": 4, "Valid": 60} | {"Unknown": 4, "Valid": 1} |
| bounded/proofAnnouncingCompletedSparse | {"Dead": 565, "Unknown": 4, "Valid": 60} | {"Unknown": 4, "Valid": 1} |
| bounded/proofTickAnnouncingCompleted | {"Dead": 553, "Unknown": 4, "Valid": 62} | {"Unknown": 4, "Valid": 1} |
| primary/proofAnnouncingComplete | {"Dead": 560, "Valid": 44} | {"Valid": 1} |
| primary/proofAnnouncingFuture | {"Dead": 570, "Invalid or unreachable": 1, "Valid": 33} | {"Valid": 1} |
| primary/proofAnnouncingSend | {"Dead": 524, "Unknown": 2, "Valid": 78} | {"Valid": 1} |
| primary/proofProbingComplete | {"Dead": 553, "Valid": 51} | {"Valid": 1} |
| primary/proofProbingConflict | {"Dead": 459, "Unknown": 3, "Valid": 143} | {"Valid": 1} |
| primary/proofProbingFuture | {"Dead": 567, "Invalid or unreachable": 2, "Valid": 35} | {"Valid": 1} |
| primary/proofProbingProbe | {"Dead": 510, "Unknown": 3, "Valid": 91} | {"Valid": 1} |
| primary/proofTickAnnouncing | {"Dead": 553, "Valid": 46} | {"Valid": 1} |
| primary/proofTickProbing | {"Dead": 546, "Valid": 53} | {"Valid": 1} |

Direct fixtures and actual Tick dispatches are retained separately. Modular WP callers use the supplied target contracts; they do not prove the target bodies. Finite actual-body Eva/From keeps invalid/pruned/Dead/Unknown rows and failed commands explicit. Abstract paths opened by volatile samples are not converted into equality assumptions. A Valid From clause does not close another Unknown clause or a pruned caller path. No unproved local assertion is promoted into a helper guarantee.

## Native observations and controls

The fixed initial matrix includes 90 nonconflict due calls across two handlers, counts 0/1/UINT_MAX, callback selectors and five wrapped samples; nine Probing-conflict combinations; four sparse/readonly future calls; two actual Tick dispatches; and direct real ARP no-driver/no-address errors. Original and candidate source bodies run separately. Normal-resource ARP cases require actual no-driver paths and thus exclude legitimate OOM; resource-pressure observations are separate. No positive provider substitutes for a reached network helper.

The nine conflict cases are combinations of indices, **not independent behavioral callback modes**. `mutation = optionsMode==2 ? 2 : cb==2` makes any present state callback mutate in optionsMode2, including nominal cb1. That state mutation follows the selected mode even if real OOM prevents the options callback. The explicit matrix JSON and reached callback/IP counters govern the finite oracle. Decline packet checks use full initialized bytes at the actual options callback; the transaction-ID oracle uses the observed field and is not an independent RNG reference.

Whole context/interface and original/replacement NetContext frames are checked with recorded actual counter/RNG effects. The Probing nonconflict matrix starts the address state VALID, so its interface comparison cannot distinguish omission of the completion write of VALID. The ordinary Tick case starts a zeroed interface but asserts context state/timestamp, not that address-state write. Those limitations do not become write coverage through source similarity.

Native clock instrumentation sets the actual volatile counter at target-deadline, NIC-counter and ChangeState entries and observes actual bodies returning their samples. It does not replace helper values. Distinct samples and event ordering remain finite observations. Positive lock observations inspect the actual reread context; negative instrumentation does not introduce a freed-context read before the real body.

The pressure fixture directly checks three real OOM returns from ARP Probe, ARP Request and Decline, then invokes three void handlers (probe/conflict/announce) under retained pressure. **The handlers' own allocation returns are unobserved.** Their finite timer/state/context/interface/network observations do not imply those returns, and held allocations are released. No malloc-success or OOM provider is substituted.

Candidate-only negative controls comprise nine sanitizer candidates, two explicit application-callback abort sentinels and four excluded IPv6-backend aborts. Prefix-invalid NULL controls are distinct from broad-domain-admitted due/interface/index/network/callback/lifetime cases. Missing executables, trailing assertions, ineffective checks and tool failures must remain rejected diagnostics if encountered. Neither these controls nor finite positive runs establish general callback, alias, lifetime, reentrancy, backend or external-reachability claims.

The bounded native extension adds 20 writable completion cases (two completed counts, five signed-difference offsets and two wrapped deadlines), with INIT entry state and independent first/later samples. Full context-byte comparison distinguishes state/timer/count writes and future preservation. One readonly completed-future observation remains explicitly outside the strengthened domain. Two additional Probing cases begin with INVALID/TENTATIVE address states and check the actual VALID write plus full context/interface/network frames. These are separate finite observations; the initial weak write oracle remains unchanged. Original send/callback/pressure fixtures are rerun even where outside the refined Announcing domain; they do not establish that candidate's applicability.

## Provenance and replay

The captured dirty baseline includes 36 exact C/H source pairs per view. A string/comment-aware lexer distinguishes executable token identity from raw preprocessing byte identity, with exact hashes/diffs. Target definition/declaration/private contracts are matched; 24 C/H/private boundaries and parsed merged annotations are audited. Four inherited common C/H annotation differences from main remain separately qualified. No earlier diagnostic helper is silently accepted as a provider.

All 23,466 prior sealed files remain preserved. Each separate parse/proof/native phase starts under full source/header/generated-profile/task/tool input capture, all 751 installed share files including .drv/.gen, and 32,376 native SDK/toolchain files. Compiler subtools, Why3 configuration, actual argv and libc/nm/ldd identities are retained. The automatic 15-second diagnostic baseline lacks a native SDK fingerprint. The wrapper's historical `no_retroactive_primary_or_parse_capture=True` key remains literal; this batch's separate phases are wrapped from their start. This is not whole-host/dynamic-library/Python-module hermeticity.

Run from the chosen CycloneTCP snapshot with fresh outputs:

```sh
python3 "$ASSETS/run_baseline.py" --assets "$ASSETS" --out "$BASELINE"
python3 "$ASSETS/capture_native_sdk.py" --baseline "$BASELINE" --assets "$ASSETS/primary" --child-out "$PRIMARY_OUT" --out "$PRIMARY_SDK_OUT" -- python3 "$ASSETS/primary/run_states.py" --run "$BASELINE" --assets "$ASSETS/primary" --out "$PRIMARY_OUT" --phase all
python3 "$ASSETS/capture_native_sdk.py" --baseline "$BASELINE" --assets "$ASSETS/native" --child-out "$NATIVE_OUT" --out "$NATIVE_SDK_OUT" -- python3 "$ASSETS/native/run_native.py" --run "$BASELINE" --assets "$ASSETS/native" --out "$NATIVE_OUT"
```

The bounded replay uses the same wrapper with `$ASSETS/bounded/run_states.py`, `--assets "$ASSETS/bounded"`, and fresh proof/SDK outputs, followed sequentially by `$ASSETS/bounded-native/run_native.py` with its corresponding assets and fresh outputs. Historical phase lineage is initial parse, initial formal, initial native, bounded parse, bounded formal, bounded native; the six outer captures are distinct. Probing/helper schedules occur only in the initial formal phase.

Run sequentially. A separate parse-only replay uses `--phase parse` with a fresh outer capture. The portable read-only validator accepts explicit `--baseline`, `--assets`, repeated `--phase NAME=OUTPUT`, `--phase-assets NAME=ASSETS`, `--outer NAME=SDK_OUTPUT`, and fresh `--out` outside all inputs. It does not run proofs/tests or modify assets; historical seal/queue guards are separate. Exact final counts, any additional approved phase lineage, regression results and immutable hashes are recorded in the machine-readable result and final manifest.

## Final evidence totals

The audit contains 32 successful nonempty WP exports, 0 incomplete WP attempts, 1 empty exports and 1 invalid selections, with 13 finite Eva/From sets and 147 captured actual commands. Solver variance is allowed by the read-only reader; missing/empty/invalid reports remain nonpositive.

bounded-native: `{"active_calls": 115, "announcing_calls": 69, "arp_requests": 17, "checks": 1245, "clocks": 260, "declines": 9, "dumps": 58, "locks": 56, "nic_calls": 32, "options": 6, "ordinary_calls": 2, "probes": 16, "probing_calls": 59, "quiet_calls": 13, "state_callbacks": 56, "unlocks": 56}`.

native: `{"active_calls": 101, "announcing_calls": 48, "arp_requests": 17, "checks": 1158, "clocks": 223, "declines": 9, "dumps": 46, "locks": 56, "nic_calls": 32, "options": 6, "ordinary_calls": 2, "probes": 16, "probing_calls": 57, "quiet_calls": 4, "state_callbacks": 56, "unlocks": 56}`.

Policy and feature regressions passed 31 and 15 tests, respectively, after proof/native captures closed; source/model test inputs remained stable. Both annotation patches passed dry-run application against captured originals. The read-only validator and final archive checks are recorded separately.

The sealed initial phrase “five-field prefix” means five requires clauses: one object-pointer condition and four readable/initialized fields. It does not impose a fifth field requirement.
