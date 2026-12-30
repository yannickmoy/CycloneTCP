# DHCPv6 DumpConfig — source-bound unresolved investigation

Target `dhcpv6/dhcpv6_client_misc.c:dhcpv6ClientDumpConfig:1`. Reviewed, accepted and certified are false. No production source or installed model changed.

Two explicit profiles: trace0 has an empty actual body and a no-requirement termination/no-exit/no-write candidate; INFO4 executes real logging. The enabled candidate requires only entry-readable/initialized interface pointer, leaseStartTime, T1/T2, global address words at indices1..N-1 and all DNS address words. It adds no whole-context/interface initialization, state, netContext, address-state, lifetime, separation, or callback-stability assumptions. Entry requirements are conservative for callbacks that initialize data before its read, and insufficient to preserve data/lifetime through arbitrary logging callbacks. The enabled candidate has no normal-return, termination, frame or output guarantee. It is an unsafe-domain diagnostic, not a sufficient safety contract.

The enabled target forms a cached pointer to the original interface's IPv6 context before its first two fprintf calls. LeaseStartTime, T1 and T2 are then read live. Address formatting uses the cached interface, even if a logging callback changes context->interface. Real formatSystemTime and ipv6AddrToString use static buffers and actual libc sprintf. Every TRACE call uses actual no-RTOS suspend/fprintf/resume order. No logging success, callback preservation, initialization or static-buffer bridge is assumed.

## Formal evidence


disabled-proof-03:

- `target-original`: no successful nonempty export; exit=0, timeout=False, union warning=False, skipped/unsupported checks=True.
- `target-entry`: 1/1 exported Valid/total; exit=0, timeout=False, union warning=True, skipped/unsupported checks=True.
- `false-target`: 0/1 exported Valid/total; exit=0, timeout=False, union warning=True, skipped/unsupported checks=True.
- `missing`: 6/6 exported Valid/total; exit=0, timeout=False, union warning=True, skipped/unsupported checks=True.
- `false-post`: 2/3 exported Valid/total; exit=0, timeout=False, union warning=True, skipped/unsupported checks=True.
- `proofDisabled-modular`: 4/4 exported Valid/total; exit=0, timeout=False, union warning=True, skipped/unsupported checks=True.
- `proofDisabled-combined`: 38/40 exported Valid/total; exit=0, timeout=False, union warning=True, skipped/unsupported checks=True.

info-proof-01:

- `target-original`: 8/35 exported Valid/total; exit=0, timeout=False, union warning=True, skipped/unsupported checks=True.
- `target-entry`: 10/35 exported Valid/total; exit=0, timeout=False, union warning=True, skipped/unsupported checks=True.
- `helper-time`: 35/43 exported Valid/total; exit=0, timeout=False, union warning=True, skipped/unsupported checks=True.
- `helper-address`: no successful nonempty export; exit=-9, timeout=True, union warning=True, skipped/unsupported checks=True.
- `helper-state`: 11/53 exported Valid/total; exit=0, timeout=False, union warning=True, skipped/unsupported checks=True.
- `helper-getter`: 35/39 exported Valid/total; exit=0, timeout=False, union warning=True, skipped/unsupported checks=True.
- `helper-os`: 9/11 exported Valid/total; exit=0, timeout=False, union warning=True, skipped/unsupported checks=True.
- `helper-endian`: 2/2 exported Valid/total; exit=0, timeout=False, union warning=True, skipped/unsupported checks=True.
- `ordinary-dad`: 10/28 exported Valid/total; exit=0, timeout=False, union warning=True, skipped/unsupported checks=True.
- `false-target`: 0/1 exported Valid/total; exit=0, timeout=False, union warning=True, skipped/unsupported checks=True.
- `missing`: 13/24 exported Valid/total; exit=0, timeout=False, union warning=True, skipped/unsupported checks=True.
- `false-post`: 6/9 exported Valid/total; exit=0, timeout=False, union warning=True, skipped/unsupported checks=True.
- `proofDump-modular`: 6/8 exported Valid/total; exit=0, timeout=False, union warning=True, skipped/unsupported checks=True.
- `proofSparse-modular`: 8/24 exported Valid/total; exit=0, timeout=False, union warning=True, skipped/unsupported checks=True.
- `proofDad-modular`: 2/3 exported Valid/total; exit=0, timeout=False, union warning=True, skipped/unsupported checks=True.
- `proofFormat-modular`: 2/4 exported Valid/total; exit=0, timeout=False, union warning=True, skipped/unsupported checks=True.
- `proofDump-combined`: 40/43 exported Valid/total; exit=0, timeout=False, union warning=True, skipped/unsupported checks=True.
- `proofSparse-combined`: 40/43 exported Valid/total; exit=0, timeout=False, union warning=True, skipped/unsupported checks=True.
- `proofDad-combined`: 40/44 exported Valid/total; exit=0, timeout=False, union warning=True, skipped/unsupported checks=True.
- `proofFormat-combined`: 40/43 exported Valid/total; exit=0, timeout=False, union warning=True, skipped/unsupported checks=True.

frames-proof-01:

- `helper-empty-independent`: 4/4 exported Valid/total; exit=0, timeout=False, union warning=False, skipped/unsupported checks=True.
- `helper-empty-false`: 0/4 exported Valid/total; exit=0, timeout=False, union warning=False, skipped/unsupported checks=True.
- `target-entry`: no successful nonempty export; exit=-9, timeout=True, union warning=True, skipped/unsupported checks=True.
- `helper-locks`: 10/10 exported Valid/total; exit=0, timeout=False, union warning=True, skipped/unsupported checks=True.
- `helper-state`: 11/53 exported Valid/total; exit=0, timeout=False, union warning=True, skipped/unsupported checks=True.
- `ordinary-dad`: 10/28 exported Valid/total; exit=0, timeout=False, union warning=True, skipped/unsupported checks=True.
- `false-target`: 0/1 exported Valid/total; exit=0, timeout=False, union warning=True, skipped/unsupported checks=True.
- `missing`: 13/24 exported Valid/total; exit=0, timeout=False, union warning=True, skipped/unsupported checks=True.
- `false-post`: 6/9 exported Valid/total; exit=0, timeout=False, union warning=True, skipped/unsupported checks=True.
- `proofDump-modular`: 6/8 exported Valid/total; exit=0, timeout=False, union warning=True, skipped/unsupported checks=True.
- `proofSparse-modular`: 8/24 exported Valid/total; exit=0, timeout=False, union warning=True, skipped/unsupported checks=True.
- `proofDad-modular`: 2/3 exported Valid/total; exit=0, timeout=False, union warning=True, skipped/unsupported checks=True.
- `proofFormat-modular`: 2/4 exported Valid/total; exit=0, timeout=False, union warning=True, skipped/unsupported checks=True.
- `proofDump-combined`: 44/45 exported Valid/total; exit=0, timeout=False, union warning=True, skipped/unsupported checks=True.
- `proofSparse-combined`: 44/45 exported Valid/total; exit=0, timeout=False, union warning=True, skipped/unsupported checks=True.
- `proofDad-combined`: 44/46 exported Valid/total; exit=0, timeout=False, union warning=True, skipped/unsupported checks=True.
- `proofFormat-combined`: 46/47 exported Valid/total; exit=0, timeout=False, union warning=True, skipped/unsupported checks=True.

Fourteen actual bodies are retained with original per-source preambles/globals: target, ChangeState, StateDad, IPv6 formatter/getter, no-RTOS clock/mutex/scheduler functions, netLock/netUnlock, formatSystemTime and swapInt16. Existing declaration/definition/private merged boundaries are recorded rather than silently strengthened. formatSystemTime lacks an adjacent useful functional C/H contract; real sprintf/stdio and static-buffer output guarantees remain open. Typed union, pointer/cast, unsupported-check and library model warnings remain attached to each schedule; no Bytes/provider certificate is used. Exact preprocessing differs: native date_time PRI8/16 expands to %u and native IPv6 hex to %x, while Frama-C parsed calls use %hhu/%hu/%hx with explicit promoted int arguments and generated variadic interfaces. Strict native format diagnostics passed for this INFO profile, but that is not a native/model equivalence proof; both raw expansions are retained. One helper refinement adds matching no-write/no-exit/termination contracts to the four actual empty no-RTOS suspend/resume/acquire/release bodies; no pointer validity requirement is added. A separate minimal actual-body unit and four false postconditions test these clauses, while model-warning-bearing full-network schedules remain diagnostic. Real volatile clock and stdio contracts are unchanged. The minimal empty-helper run exports four Qed-valid frame goals; its console also counts four Terminating and four Unreachable categories. Four false_helper postconditions remain unproved. Generic skipped unaligned/function-pointer-check warnings are still emitted, so the proposal's literal no-model-warning condition is not met. The actual four bodies contain no accesses or calls, but this remains a qualified source-relative result rather than an accepted provider certificate.

The sole actual ordinary caller is StateDad. The formal fixture initializes a finite zero-lifetime IA and invokes the real body; native fixtures also exercise tentative early return, duplicate-to-DECLINE and preferred-to-BOUND. A completed modular clause does not discharge actual helper bodies or callback requirements. Sparse fixture loops have their own initialization/frame/termination obligations. The getter's existing all-slot address initialization requirement can overrestrict invalid slots; native observations do not repair that contract. ChangeState's independent volatile sample and arbitrary user callback/lock rereads remain separate from this logging target.

Independent target, modular caller and combined schedules remain separate. Completed finite Eva/From is not general caller coverage; Unknown/Dead rows and failed/empty controls remain explicit.

## Native observations

Original and candidate native units differ only by contracts and entry observers that record supplied values. Real fopencookie/fprintf/sprintf and no-RTOS bodies execute; no provider is replaced. Finite tests compare independent literal time/address vectors, full output, chosen cached-interface/live-scalar mutation, selected object frames, real stream EIO observations, sparse unused fields and readonly mappings. Stream error and callback mutation are separate matrix modes. These finite checks do not prove arbitrary callbacks, concurrency, ownership, reentrancy or general formatting behavior. Direct benign/mutating cases compare full copied context, cached interface and replacement interface bytes. Ordinary DAD cases compare interface bytes and selected context/state/timer fields, not every context byte.

- `disabled-native-03/original-native`: 6 checks; 3 direct calls; 0 ordinary caller cases; 3 target entries.
- `disabled-native-03/entry-native`: 6 checks; 3 direct calls; 0 ordinary caller cases; 3 target entries.
- `info-native-01/original-native`: 3731 checks; 218 direct calls; 4 ordinary caller cases; 220 target entries.
- `info-native-01/entry-native`: 3731 checks; 218 direct calls; 4 ordinary caller cases; 220 target entries.
- `frames-native-01/original-native`: 3734 checks; 218 direct calls; 4 ordinary caller cases; 220 target entries.
- `frames-native-01/entry-native`: 3734 checks; 218 direct calls; 4 ordinary caller cases; 220 target entries.

NULL context/interface controls are excluded enabled-entry inputs. Freeing context or the cached interface during the first actual cookie write is admitted by the enabled entry-only candidate and intentionally tests its lifetime hole. Actual first sanitizer source line/hash/read width/allocation interval must match the raw observation; missing numerical width remains unknown. These are local libc callback witnesses, not external network reachability or automatically justified production repairs. A deliberate CHECK(0) is independent of sanitizer/model checks. The initial free-context prediction named argument line149 while the actual sanitizer reports enclosing TRACE invocation148. Both are retained; post-hoc macro-span/argument attribution is distinct from a passed predicted line. Refined native OS annotations do not alter target/formatter fault sites.

- `disabled-native-03/entry-native-negative-false`: exit 40, sanitizer=False, source/width attribution=None. /home/moy/framac_parallel_repaired_20261228_082231/worker-dhcp/tmp/dhcpv6-client-config/primary-v3/native.c:65 `else if(!strcmp(argv[1],"false"))CHECK(0);`
- `info-native-01/entry-native-negative-null`: exit 1, sanitizer=True, source/width attribution=True. /home/moy/framac_parallel_repaired_20261228_082231/worker-dhcp/tmp/dhcpv6-client-config/primary-info/enabled/entry/native-units/dhcpv6__dhcpv6_client_misc.c:141 `ipv6Context = &context->interface->ipv6Context;`
- `info-native-01/entry-native-negative-interface`: exit 1, sanitizer=True, source/width attribution=True. /home/moy/framac_parallel_repaired_20261228_082231/worker-dhcp/tmp/dhcpv6-client-config/primary-info/enabled/entry/native-units/dhcpv6__dhcpv6_client_misc.c:141 `ipv6Context = &context->interface->ipv6Context;`
- `info-native-01/entry-native-negative-free-context`: exit 1, sanitizer=True, source/width attribution=False. /home/moy/framac_parallel_repaired_20261228_082231/worker-dhcp/tmp/dhcpv6-client-config/primary-info/enabled/entry/native-units/dhcpv6__dhcpv6_client_misc.c:148 `TRACE_INFO("  Lease Start Time = %s\r\n",`
- `info-native-01/entry-native-negative-free-interface`: exit 1, sanitizer=True, source/width attribution=True. /home/moy/framac_parallel_repaired_20261228_082231/worker-dhcp/tmp/dhcpv6-client-config/primary-info/enabled/entry/native-units/ipv6__ipv6.c:120 `for(j = i; j < 8 && !ipAddr->w[j]; j++)`
- `info-native-01/entry-native-negative-false`: exit 40, sanitizer=False, source/width attribution=None. /home/moy/framac_parallel_repaired_20261228_082231/worker-dhcp/tmp/dhcpv6-client-config/primary-info/native.c:65 `else if(!strcmp(argv[1],"false"))CHECK(0);`
- `frames-native-01/entry-native-negative-null`: exit 1, sanitizer=True, source/width attribution=True. /home/moy/framac_parallel_repaired_20261228_082231/worker-dhcp/tmp/dhcpv6-client-config/primary-frames/enabled/entry/native-units/dhcpv6__dhcpv6_client_misc.c:141 `ipv6Context = &context->interface->ipv6Context;`
- `frames-native-01/entry-native-negative-interface`: exit 1, sanitizer=True, source/width attribution=True. /home/moy/framac_parallel_repaired_20261228_082231/worker-dhcp/tmp/dhcpv6-client-config/primary-frames/enabled/entry/native-units/dhcpv6__dhcpv6_client_misc.c:141 `ipv6Context = &context->interface->ipv6Context;`
- `frames-native-01/entry-native-negative-free-context`: exit 1, sanitizer=True, source/width attribution=False. /home/moy/framac_parallel_repaired_20261228_082231/worker-dhcp/tmp/dhcpv6-client-config/primary-frames/enabled/entry/native-units/dhcpv6__dhcpv6_client_misc.c:148 `TRACE_INFO("  Lease Start Time = %s\r\n",`
- `frames-native-01/entry-native-negative-free-interface`: exit 1, sanitizer=True, source/width attribution=True. /home/moy/framac_parallel_repaired_20261228_082231/worker-dhcp/tmp/dhcpv6-client-config/primary-frames/enabled/entry/native-units/ipv6__ipv6.c:120 `for(j = i; j < 8 && !ipAddr->w[j]; j++)`
- `frames-native-01/entry-native-negative-false`: exit 40, sanitizer=False, source/width attribution=None. /home/moy/framac_parallel_repaired_20261228_082231/worker-dhcp/tmp/dhcpv6-client-config/primary-frames/native.c:65 `else if(!strcmp(argv[1],"false"))CHECK(0);`

## Provenance and replay

Fresh fixed15s original baseline has trace-disabled empty export and invalid_report; it is not an enabled certificate. Automatic baseline SDK fingerprint is empty. Every subsequent completed parse/proof/native phase is wrapped from its start with all751 installed share files and32376 SDK/toolchain files, exact actual commands, source/header/config/tool inputs and before/after hashes. The wrapper's historical no_retroactive_primary_or_parse_capture schema is retained; here all separate phases are captured from their start. The initial trace3 selection was mislabeled enabled: measured INFO=4 and parsed target empty. All its formal schedules are retained solely as wrong-profile disabled diagnostics. Exception: the mislabeled trace3 formal phase was interrupted by execution-session descendant cleanup, so it has no inner or SDK after manifests/status. Its raw completed commands and incomplete helper-time attempt are diagnostic only. A separate current-identity gate matched intact before/current source/model/SDK inputs; it does not restore contemporaneous provenance. Gate actual relative argv differs from planned absolute argv, with equivalent resolved inputs; the discrepancy is preserved. Actual child process argv is captured by the outer wrapper; inner Python sys.argv omits -B and substitutes sys.executable. The validator binds these representations explicitly and retains both, rather than claiming byte-identical argv.

Preserved preparation histories: shallow prior-seal glob assertion before activation was corrected using exact previous manifests; wrong source-only GetAddrState location was corrected; a nonexistent cwd rejected a native-fixture write before execution; first SDK wrapper stopped before its child because primary/selection.json was absent. Fresh primary-v2 added only that exact metadata. Its disabled strict fixture/link builds exposed GNU errno.h error_t versus project enum collision. Fresh primary-v3 isolates only the fixture's libc typedef spelling and adds a native-preflight driver branch. No source/header/model fix or substantive retry occurred; failed original diagnostics remain nonpositive. Unchanged disabled Frama parsing was not repeated for the fixture-only correction. After finite Eva exposed only two reached functions, direct parsed-body inspection found the trace3/INFO4 mismatch. Only the queue orchestrator was terminated; the intent was to let the active historical formal/SDK capture close, but tool cleanup terminated its descendants; after manifests/status were lost and are not reconstructed. No native program had run. A fresh primary-info changes only archived profile literal and lineage selection; actual C/H contracts and bodies remain byte-identical. The strengthened audit checks INFO threshold and presence of actual formatter/logging calls. A wait-only continuation was also stopped before any child to move mutable orchestration status outside captured roots. First initial metadata seal accidentally included its active stdout, leaving one changed manifest entry. It is preserved nonpositive; initial-seal-v2 excludes its own active stdout and independently rehashes all closed files. No formal/native capture was changed.

Exactly one helper-frame refinement, no target-domain restriction or timeout increase. Four actual empty no-RTOS bodies gain exact matched C/H/private assigns-nothing, no-exit and termination clauses without pointer prerequisites. No RTOS, clock, fprintf/sprintf, static-buffer, callback lifetime or initialization guarantee is inferred. Initial and refined proofs/callers remain separately reported. Finite native refinement adds actual NULL/address1/valid unused-mutex calls and three checks per view. The prior trace3-to-INFO4 profile correction is separate from this contract refinement; interrupted trace3 evidence remains nonpositive.

Validation totals: `{"argv": 416, "complete_wp": 41, "csv_files": 58, "csv_rows": 127124, "eva_attempts": 9, "wp_attempts": 44}`. First recorded31 policy and15 feature tests passed; all 37 prior seals were rehashed unchanged.

Use singleton selection.json with run_baseline_full.py --assets --out, retaining automatic SDK absence. prepare_replay.py --assets historical-task --run fresh-baseline --out fresh-assets emits exact trace0/4 setup/proof/native commands. Run sequentially after stable closures; compare later source hashes independently.

--baseline --assets --phase repeated --sdk repeated --out [--reference historical-goal-keys.json]; read-only, no analysis/tests rerun. Nonempty successful goal identities exact, solver verdict variance permitted.

Replay preparer: `/home/moy/framac_parallel_repaired_20261228_082231/worker-dhcp/tmp/dhcpv6-client-config-final-selected/prepare_replay.py`. Read-only validator: `/home/moy/framac_parallel_repaired_20261228_082231/worker-dhcp/tmp/dhcpv6-client-config-final-selected/validate_replay.py`. Goal identities: `/home/moy/framac_parallel_repaired_20261228_082231/worker-dhcp/tmp/dhcpv6-client-config/final-validation/goal-keys.json`.

All failed preparation records, complete source/private/header/parsed contracts, exact commands, strict native identities and captures remain in the archive. Root owns separate review/integration.
