# DHCP client Renewing / Rebinding — source-bound investigation

Both targets remain **investigate; reviewed=false, accepted=false, certified=false**. No production executable code, installed model, shared configuration, or central queue was changed. The initial candidate admits unsafe reached paths. The only refinement narrows Renewing to an aligned final timer with a NULL state callback; it is not a full API theorem. Rebinding and all helper/statement annotations remain unchanged.

## Exact scope and source order

The fresh automatic baseline selected `dhcpClientStateRenewing` and `dhcpClientStateRebinding` in `dhcp/dhcp_client_fsm.c`; both independent diagnostic attempts hit their fixed 15-second wall limit. The measured profile keeps DHCP/VLAN/IPv4/IPv6 enabled, no RTOS, and mDNS responder disabled. The enabled-mDNS source branch was inspected and hashed, but has no proof/native coverage here.

Both handlers sample the actual volatile clock before their timeout test. The timestamp-plus-timeout sum wraps as `systime_t`; `timeCompare` uses the captured 32-bit signed comparison semantics. Neither handler calls CheckTimeout. Seconds saturate using the actual strict `seconds < MAX_DELAY/1000` test. On an active lease, a zero count generates a transaction ID through the existing functional RNG wrapper, then Request's actual return is ignored. The duration is cached before Request; leaseStartTime and retransmitCount are reread afterward. The wrapped remaining time is halved only when greater than 120,000 ms: this is **not a minimum clamp**. Count increment wraps unsigned.

Renewing expiry calls ChangeState(REBINDING,0). Rebinding expiry calls ResetConfig, optionally the mDNS helper using the entry-cached interface, then ChangeState(INIT,0). In this measured disabled-mDNS profile there is no entry interface cache read. The separate enabled-branch source audit preserves its read-before-clock and Reset→mDNS→State order without claiming an enabled-profile theorem. Reset caches interface/index, writes address/state/mask/gateway, then rereads manualDnsConfig before the DNS loop. Typed/overlap assumptions and callback-field preservation cannot be inferred merely from entry values. ChangeState takes a separate clock sample and, when its callback is non-NULL, unlocks, invokes the callback and relocks using reread context fields.

The initial contracts require only a structural context pointer and readable initialized timestamp/timeout, plus Rebinding's profile-conditional interface-pointer-field read. They do not establish later lease/RNG/reset/callback safety. The native invalid network/interface/callback/lifetime cases admitted by those contracts are candidate-domain holes, not successful rejected-input controls or external-reachability findings.

## The one refinement

Only Renewing's C/header/private contract changes. It additionally requires initialized readable t2 and leaseStartTime, equality of the two uint32-wrapped deadlines (using the exact saturated T2 expression), an initialized NULL state callback, and writable timestamp/timeout/count/state. Both comparisons use the same cached first clock value. Under defined reads and the alignment requirement, an outer-due comparison also means T2 has expired, so the intended path skips Request/RNG. ChangeState's later clock value remains independent. No equality with entry/exit systemTicks, no clock-result initialization bridge, no new statement assertion and no helper postcondition were added.

The proposed claims are termination/no exits, a four-field frame with explicit dependencies, initialized timers, timeout old-or-zero, and guarded old-or-transition count/state properties. **State and count initialization is not required.** Their old-value posts are implications guarded by Pre initialization; From zones still include preservation of those fields. Those initialization/old-value/From obligations must be read from the actual reports, not inferred from native byte tests.

This scope excludes legitimate live retries, unaligned timers, non-NULL state callbacks, readonly future calls and future calls whose unused duration/start/callback fields are uninitialized. It adds no interface/netContext requirements or whole-context initialization. Writable storage is the intended semantic restriction; no new successful const-local/global writability exclusion test is claimed. The older ineffective control remains immutable. See `refinement-clause-map.json`, all 14 exact diffs and the separate writability/source-order qualifications.

## Proof and caller evidence

All independent runs use Typed, one prover job, a one-second Qed/Alt-Ergo/Z3/CVC5 portfolio and the unchanged 120-second command wall limit. Actual helper source units are supplied. A modular caller result is conditional on the supplied contracts; it does not inline or close every callee. The scoped refinement does not reprove unchanged Rebinding or helpers. Initial helper evidence is retained only with exact source/profile/contract identity and its original qualifications.

| Schedule | Valid / goals | RTE valid / goals |
|---|---:|---:|
| bounded/dhcpClientStateRenewing-false-post | 0/1 | 0/0 |
| bounded/independent-dhcpClientStateRenewing | 56/65 | 33/34 |
| bounded/missing | 36/56 | 0/1 |
| bounded/ordinary-dispatcher | 3/18 | 0/3 |
| bounded/proofRenewingAlignedFuture | 25/25 | 0/0 |
| bounded/proofRenewingAlignedKnown | 29/29 | 0/0 |
| bounded/proofRenewingAlignedSparse | 25/25 | 0/0 |
| bounded/proofTickRenewingAligned | 14/18 | 0/0 |
| primary/admitted-forward | 10/17 | 0/1 |
| primary/arithmetic | 12/12 | 3/3 |
| primary/clock-helper | 2/2 | 1/1 |
| primary/dhcpClientStateRebinding-false-post | 0/1 | 0/0 |
| primary/dhcpClientStateRenewing-false-post | 0/1 | 0/0 |
| primary/elapsed-helper | 18/18 | 5/5 |
| primary/false-minimum | 0/1 | 0/0 |
| primary/false-separation | 0/1 | 0/0 |
| primary/independent-dhcpClientStateRebinding | 23/45 | 21/34 |
| primary/independent-dhcpClientStateRenewing | 23/39 | 21/34 |
| primary/locks | 12/12 | 2/2 |
| primary/missing | 10/22 | 0/0 |
| primary/ordinary-dispatcher | 3/12 | 0/3 |
| primary/proofRebindingExpired | 8/12 | 0/0 |
| primary/proofRebindingFuture | 12/16 | 0/0 |
| primary/proofRebindingSend | 18/22 | 0/0 |
| primary/proofRenewingExpired | 5/9 | 0/0 |
| primary/proofRenewingFuture | 9/13 | 0/0 |
| primary/proofRenewingSend | 17/21 | 0/0 |
| primary/proofTickRebinding | 6/10 | 0/0 |
| primary/proofTickRenewing | 4/8 | 0/0 |
| primary/reset-helper | 77/77 | 29/29 |
| primary/state-helper | 5/24 | 3/20 |

Incomplete attempts:

- primary/request-helper: {"wall_timeout": 120}; console scheduled 143; no JSON.

The initial ResetConfig export has 77 unique obligations (29 RTE), all Valid. Its console's 79/79 includes one Terminating and one Unreachable category; those two have no fabricated JSON identities. This selected helper result is separate from Rebinding's six open call requirements and from general alias/model claims. Clock 2/2 and elapsed 18/18 do not create an initialized-result guarantee at the targets. ChangeState's initial 5/24 and the Request helper's incomplete attempt remain explicit boundaries. Parameter-only arithmetic 12/12 is not a theorem about an actual volatile sample.

Exact nonempty JSON schedules, unique `(goal,behavior)` and four-field identities, boolean passed/Valid agreement, actual argv and full seven-column CSV reconstruction are retained. Literal multiline continuations and duplicate CSV rows are preserved. The portable reader allows solver verdict variance; it does not synthesize missing reports, treat zero goals as success, or consult historical queue/seal assumptions.

Selected union-unsoundness warnings:

- primary/admitted-forward: 1 union-unsoundness warning(s).
- primary/proofRebindingExpired: 1 union-unsoundness warning(s).
- primary/proofRebindingSend: 2 union-unsoundness warning(s).
- primary/proofRenewingSend: 2 union-unsoundness warning(s).
- primary/proofTickRebinding: 1 union-unsoundness warning(s).
- primary/request-helper: 6 union-unsoundness warning(s).

These schedules remain diagnostic. The warning matrix also retains skipped function-pointer/alignment checks, merged declarations, Why3 errors and other tool limitations. Existing NIC/allocator declaration-definition differences and the intentionally thin RNG declarations remain explicit; they were not synchronized or converted into accepted providers. Only functional wrapper dependence is discussed; no primitive, unpredictability, security or hardness theorem is claimed. Bytes is not used for accepted evidence.

The bounded Renewing body proves **56/65** exported goals (33/34 RTE). Nine remain open: termination part3, first-clock-result initialization, exits, all four postconditions and two frame parts. The exact raw identities are retained; no source-call interpretation is invented for the termination partition. Aligned sparse/future callers prove 25/25 each, initialized-state/count caller 29/29 and the Tick fixture 14/18, all relative to the unfinished contract. The actual Tick body changes from 3/12 to 3/18: six additional call requirements remain open. `refinement-caller-impact.json` records exact added four-field identities, with no removed goals.

## Actual-body Eva and From

| Actual-body fixture | Selected status totals | From status totals |
|---|---|---|
| bounded/proofRenewingAlignedFuture | {"Dead": 536, "Invalid or unreachable": 1, "Unknown": 4, "Valid": 64} | {"Unknown": 4, "Valid": 1} |
| bounded/proofRenewingAlignedKnown | {"Dead": 532, "Invalid or unreachable": 1, "Unknown": 6, "Valid": 66} | {"Unknown": 4, "Valid": 1} |
| bounded/proofRenewingAlignedSparse | {"Dead": 536, "Invalid or unreachable": 1, "Unknown": 4, "Valid": 64} | {"Unknown": 4, "Valid": 1} |
| bounded/proofTickRenewingAligned | {"Dead": 525, "Invalid or unreachable": 1, "Unknown": 4, "Valid": 66} | {"Unknown": 4, "Valid": 1} |
| primary/proofRebindingExpired | {"Dead": 482, "Invalid or unreachable": 1, "Valid": 119} | {"Valid": 11} |
| primary/proofRebindingFuture | {"Dead": 546, "Invalid or unreachable": 1, "Valid": 32} | {"Valid": 1} |
| primary/proofRebindingSend | {"Dead": 361, "Unknown": 3, "Valid": 241} | {"Valid": 12} |
| primary/proofRenewingExpired | {"Dead": 522, "Invalid or unreachable": 1, "Valid": 55} | {"Valid": 1} |
| primary/proofRenewingFuture | {"Dead": 546, "Invalid or unreachable": 1, "Valid": 31} | {"Valid": 1} |
| primary/proofRenewingSend | {"Dead": 396, "Unknown": 3, "Valid": 182} | {"Valid": 2} |
| primary/proofTickRebinding | {"Dead": 476, "Invalid or unreachable": 1, "Valid": 121} | {"Valid": 11} |
| primary/proofTickRenewing | {"Dead": 517, "Invalid or unreachable": 1, "Valid": 57} | {"Valid": 1} |

An entry assignment to systemTicks does not fix a subsequent volatile sample. Initial sparse future fixtures stop on reached uninitialized t2/leaseTime. Initial expiry/Tick fixtures include an invalid netGenerateRand precondition on an abstract path; `NON TERMINATING - NO EFFECTS` following that invalid precondition is not evidence that the actual function fails to terminate. The send fixtures retain Unknown properties. Valid From rows coexist with pruned or incomplete paths. Dead, Invalid-or-unreachable and Unknown rows are not caller coverage. All new aligned fixtures retain actual bodies and the same clock limitations; no assertion prunes the unwanted branch for them.

Each aligned Eva fixture retains four Unknown proposed target From clauses. Sparse/future/Tick fixtures stop at an invalid count-initialization obligation on an abstract live path; the known-state/count fixture stops at an invalid SendRequest interface-initialization requirement. These results neither establish full fixture coverage nor constitute a new native domain-hole witness.

## Native observations and controls

The initial original and candidate builds each passed 3,270 checks: 153 calls per handler, 608 clock entries, 288 option callbacks, eight state callbacks, eight lock/unlock pairs, 288 Request entries, seven resets and two actual Tick dispatches. Cases cover the strict saturation boundary, remaining values 1/120000/120001, count wrap, cached durations versus callback-mutated fields, manual/automatic DNS, mutable state callbacks and readonly/sparse future paths. Whole context/interface and original/replacement NetContext frames are checked, allowing the recorded RNG-state and IPv4 statistics/identification effects. The zero-count transaction-ID oracle uses the observed returned field and packet agreement; it is not an independent RNG reference.

The bounded native extension adds 50 writable aligned Renewing cases across five periods, five signed-comparison offsets and two wrapped starts, plus one readonly aligned-future observation outside the intended writable domain. Native byte poisoning is an initialized representation fixture; formal callers separately leave state/count uninitialized. Original Renewing live/callback/sparse-future/pressure observations remain outside the narrowed candidate. Rebinding keeps its initial broad scope. Both bounded native views passed **3,421 checks**, with 204 Renewing calls, 153 Rebinding calls and 689 clock entries. The extension adds 30 due and 20 future writable cases and the one readonly future observation. Send/callback/reset counts remain unchanged. Exact counters are in the result and read-only reader output.

Each pressure executable directly observes one real SendRequest ERROR_OUT_OF_MEMORY under allocation pressure, followed by four void handler calls with context/interface/network frame and remaining-time checks. **The handlers' own allocation return values are not observed.** All held allocations are released. No malloc-success or OOM provider was substituted.

The bounded false post is 0/1; its missing-requirement schedule is 36/56 and all five intended requirement goals remain open. These are weak modular negative diagnostics, not permissions/model validation.

Negative native controls run on the candidate build only: eight sanitizer rejections, two explicit callback-abort sentinels and four excluded IPv6-backend aborts. Null targets violate the prefix requirements; the initial invalid network/interface/callback/lifetime cases are admitted by the broad domains. Invalid-callback fixtures use valid NetContext storage. In the bounded replay, the old Renewing live/callback/lifetime controls are outside the narrowed domain; Rebinding remains broad. No general arbitrary-callback/lifetime guarantee or remote-reachability claim follows. The four excluded backend bodies only abort; no positive provider replaces a reached backend. Native entry instrumentation counts calls and writes the actual volatile counter immediately before clock reads; it never replaces return values.

The final read-only audit covers 31 completed nonempty proof exports, one preserved incomplete Request attempt, 12 Eva/From sets, 43 full CSV inventories and 136 actual command records across five phases. Both annotation patches passed dry-run against captured originals. The 31 policy and 15 feature tests passed after proof/native captures closed, with unchanged test inputs.

## Provenance and replay

All 35 original/candidate C/H source-token identities are checked with a string/comment-aware lexer. Raw preprocessing byte equality is true in all four formal/native comparison phases; hashes and empty diffs are reported separately from token identity. Patches are against the captured dirty worker baseline, not upstream. Four historical common C/H annotation differences from main persist and are audited separately; executable tokens match. The getter C/H contract remains explicitly compared. The first preparation race (generator before source-copy completion) is preserved as a rejected setup attempt, not a proof/native failure or positive control.

The complete initial 850-file seal and all prior 21,995 files are preserved. All separate parse, proof and native phases have before/after source/header/generated-profile/task/tool captures, every file in the three installed share roots (751, including .drv/.gen), and the native include/toolchain capture (32,376 files) from phase start. Actual compiler subtools, Why3 configuration, command arguments, libc/nm/ldd and selected tool versions are retained. The automatic diagnostic baseline's SDK fingerprint is empty. The outer wrapper's historical `no_retroactive_primary_or_parse_capture=True` key is preserved literally; **this batch's separate phases are all wrapped from their start**. This is not a whole-host/dynamic-library/Python-module hermeticity claim.

Replay from the chosen CycloneTCP snapshot, with `ASSETS` pointing to this bundle and all outputs fresh:

```sh
python3 "$ASSETS/run_baseline.py" --assets "$ASSETS" --out "$BASELINE"
python3 "$ASSETS/capture_native_sdk.py" --baseline "$BASELINE" --assets "$ASSETS/primary" --child-out "$PRIMARY_OUT" --out "$PRIMARY_SDK_OUT" -- python3 "$ASSETS/primary/run_states.py" --run "$BASELINE" --assets "$ASSETS/primary" --out "$PRIMARY_OUT" --phase all
python3 "$ASSETS/capture_native_sdk.py" --baseline "$BASELINE" --assets "$ASSETS/native" --child-out "$NATIVE_OUT" --out "$NATIVE_SDK_OUT" -- python3 "$ASSETS/native/run_native.py" --run "$BASELINE" --assets "$ASSETS/native" --out "$NATIVE_OUT"
python3 "$ASSETS/capture_native_sdk.py" --baseline "$BASELINE" --assets "$ASSETS/bounded" --child-out "$BOUNDED_OUT" --out "$BOUNDED_SDK_OUT" -- python3 "$ASSETS/bounded/run_states.py" --run "$BASELINE" --assets "$ASSETS/bounded" --out "$BOUNDED_OUT" --phase all
python3 "$ASSETS/capture_native_sdk.py" --baseline "$BASELINE" --assets "$ASSETS/bounded-native" --child-out "$BOUNDED_NATIVE_OUT" --out "$BOUNDED_NATIVE_SDK_OUT" -- python3 "$ASSETS/bounded-native/run_native.py" --run "$BASELINE" --assets "$ASSETS/bounded-native" --out "$BOUNDED_NATIVE_OUT"
```

Run sequentially. A separate parse-only replay uses the primary driver with `--phase parse` under a fresh outer capture. The portable validator takes explicit `--baseline`, `--assets`, repeated `--phase NAME=OUTPUT`, `--phase-assets NAME=ASSETS`, `--outer NAME=SDK_OUTPUT` and a fresh `--out` outside all inputs. It does not execute proofs/tests or modify assets. Historical source/seal/queue guards are separate. Final artifact hashes, exact schedules, controls, caller impacts, source/model lineage, patch dry-runs and the 31 policy/15 feature test results are recorded in the machine-readable result and immutable final manifest.
