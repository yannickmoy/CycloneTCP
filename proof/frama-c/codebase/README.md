# Codebase runtime-safety attempts, starting with IPv4/IPv6

The [checksum-range follow-up](CHECKSUM_RANGE.md) proves all 72 and 24 independent
WP goals for the two multi-part checksum wrappers under their callee contracts.
TCP and UDP send calls each satisfy all nine checksum preconditions in the recorded
contexts. ICMP initialization, base-checksum and packet-model obligations remain.
The report includes the incremental annotation patch and CLI/GUI replay commands.

The [union/bitfield pass](UNION_BITFIELD_PASS.md) attempted 43 identified targets:
40 have all target properties Valid in Eva or combined reports, with explicit
model/callee limitations; three packet processors remain incomplete. It records
two validated C repairs, scoped Eva partitions and the plain Typed migration.

The [local strncmp-model retry](STRNCMP_ZERO_RETRY.md) closes the remaining
`ipv6StringToAddr` assertion in its documented Eva+WP context: 105/105 WP goals
and 117/117 target-body properties are Valid. Independent WP remains incomplete.
The report includes the model patch, issue draft and matching GUI replay command.

The [complete-codebase Eva-first campaign](EVA_FIRST_CAMPAIGN.md) has completed
its 6,613-definition screen. Deeper review is in progress: 116 functions now have
checked independent and scoped Eva+WP follow-ups in the [first batch](REVIEW_WAVE1.md),
[no-RTOS lock batch](REVIEW_LOCKS.md), [CRC batch](REVIEW_CRC.md),
[SDK-backed CRC batch](REVIEW_SDK_CRC.md), [IPv4/IPv6 accessor batch](REVIEW_IP_ACCESSORS.md),
the [CoAP client helper batch](REVIEW_COAP_ACCESSORS.md), and
[further CoAP review](REVIEW_COAP_REMAINING.md), and
[blocked-case investigation](BLOCKED_INVESTIGATION.md). The CoAP review also has nine reviewed
context-only successes, including the repaired token-comparison entry and complete
caller/callee checks for the options and payload functions.
The remaining investigations and final LEANin revision are incomplete; these
source-bound results are separate from the historical totals below.

The [five-track blocked-case investigation](BLOCKED_INVESTIGATION.md) completes a
238-function diagnostic screen and reviews 20 of the original 595 blocked cases:
19 independent/context successes (ten empty default hooks), one ordinary
context-only success. Two related SPI cases originally deferred by Eva have
conditional context successes, and three supporting loopback callbacks also pass.
**575 original blocked cases remain unresolved.**
The queue now has 156 reviewed functions: 116 ordinary independent/context, ten
ordinary context-only, eleven conditional independent/context and nineteen
conditional context-only. The report preserves scope limits, unresolved pilots,
the incremental patch and human replay commands.

The subsequent [MAC-byte repair](MAC_BYTE_SHIFT_REPAIR.md) fixes signed-shift
overflow at 126 sites in 64 driver files. Its arithmetic proof and build/diagnostic
checks do not establish complete proofs of the 104 affected functions.

The [register-filter follow-up](DRIVER_FILTER_CONTRACTS.md) now proves eleven of
these functions independently and with Eva+WP **under explicit peripheral-mapping
assumptions**. It includes contracts, dependency checks, debug-guard validation,
the actual inlined CRC bodies, and GUI replay. These conditional results are
counted separately from the ordinary reviewed successes.

Four [STM32 filters](STM32_FILTERS.md) additionally have conditional Eva+WP
successes: 169/169 WP goals and all 126 body properties per function. Their
independent attempts remain incomplete; source-bound records and GUI commands
are included.

[Thirteen additional register filters](FILTER_REGISTER_FAMILY.md) pass conditional
Eva+WP checks, completing the 28-function CRC-caller cluster under explicit
peripheral models. Eleven have independent proofs; seventeen remain context-only.
Each member has individual build, dependency, callee and evidence review.

The [MAC-word repair](MAC_WORD_SHIFT_REPAIR.md) adds 310 cast-before-shift fixes in
82 files. Exhaustive scalar regression and WP validate the expression; 39 units
compile/parse and 43 retain the same build errors. The STM32F4 body diagnostic loses
four overflow warnings; the later filter follow-ups above cover selected complete
functions under their explicit platform assumptions.

The [third-address correction](MAC_THIRD_ADDRESS_REPAIR.md) fixes a separate
wrong-index error in three drivers. Its native regression passes; the extracted
WP proof has all four RTE goals Valid and one arithmetic postcondition unresolved.

The [direct-comprehension follow-up](ARP_INLINE_FRAMES.md) removes WP's
set-concretization and undefined-symbol errors from the three ARP frame proofs.
`arpFlushQueuedPackets` improves from 8/14 to 11/14 combined WP goals;
`arpEnable` retains 20 Valid properties and one unresolved frame property.

The [ARP write-frame follow-up](ARP_ASSIGNS.md) adds explicit `assigns`/`\from`
clauses through the queued-buffer release chain, plus loop frames. The earlier
[arpEnable investigation](ARP_ENABLE.md) obtains all 20 body properties Valid in
an Eva context that includes a queued heap buffer and chunk; proving the new
write-frame contract remains separate work.

The [ARP dependency follow-up](ARP_FROM.md) supplies explicit `\from` clauses
for `arpChangeState`, validates them, and retains its 6/6 independent WP proof.
Eva now completes on `arpAddStaticEntry`; its WP attempts remain unresolved.

The [abstract NIC register model](NIC_REGISTER_MODEL.md) completes the
`ethAcceptMacAddr` Eva+WP attempt: 82/82 WP goals and all 49 target properties are
Valid in the documented no-driver context, conditional on the explicit device
model. Independent WP still times out. The [preceding follow-up](ETH_ACCEPT_RETRY.md)
records the preservation hints and free-slot harness fix. A standalone
[Eva path-loss reproducer and issue draft](../bugs/eva-filter-path-loss/README.md)
is available for the equality-domain problem.

The [IPv4/IPv6 proof-pattern replay](IP_LESSONS_RETRY.md) attempts all 164
previously unresolved entries, plus helpers and regression controls. It adds nine
independent WP successes (including two feature-disabled fallback bodies) and 23
Eva+WP context successes; 132 entries remain unresolved. The report includes the
annotation patch, context limits, callee/reachability review and per-function GUI
commands. Executable production C is unchanged by this pass.

The [parent-chain contract split](NIC_PARENT_SPLIT.md) resolves both callee
preconditions in `ipv4DropMulticastAddr`: its Eva+WP run has 27/27 Valid target
properties in the no-driver context. `nicGetPhysicalInterface` remains proved
63/63 independently. General Ethernet effects and eight independent multicast
goals remain open.


The [explicit external Auto-IP callback model](AUTO_IP_EXTERNAL_MODEL.md) gives
44/44 Valid target properties with Eva+WP in the constructed context. It assumes
a callback that returns normally and only writes the state field; independent WP
closes 70/72 goals. This conditional result does not increase cumulative counts.


The [Auto-IP state-change refinement](AUTO_IP_CHANGE_STATE.md) adds guarded
entry requirements and no-callback effects; arbitrary registered callbacks remain unresolved.
The [fresh Bytes+raw multicast retry](IPV4_DROP_BYTES_RAW_RETRY.md) closes 17/26
independent goals and leaves one target precondition Unknown with Eva+WP. Neither
attempt adds a complete proof.

The [recursive parent-chain follow-up](NIC_PARENT_PREDICATE.md) completes
`nicGetPhysicalInterface`: 63/63 independent WP obligations and 41/41 target
properties Valid with Eva+WP. The caller `ipv4DropMulticastAddr` remains unresolved.

The [NIC/multicast contract refinement](NIC_MULTICAST_CONTRACTS.md) adds an
initialized-return guarantee to `nicGetPhysicalInterface`, explicit no-driver
Ethernet effects, constructed Eva contexts and replay commands. The initialization
postcondition is Valid in that context; full proofs remain incomplete.

The [Region trial for `ipv4DropMulticastAddr`](IPV4_DROP_REGION.md) records a
Frama-C 33 tool limitation, a minimal reproducer and GUI replay commands. It adds
no proof success and changes no production code.

The [completed broad retry](BROAD_RETRY_RESULTS.md) attempted all 6,250 selected
functions and passed the final integrity checks. Reviewed cumulative totals are
369 independent WP proofs and 201 additional context-only successes, including
the [parent-chain proof](NIC_PARENT_PREDICATE.md) and
the subsequent [two-function precondition proof](IPV4_PROPAGATED_PRECONDITIONS.md). The
[completion pass](COMPLETION_PASS.md) retains the annotation patch, CLI/GUI replay
commands and the earlier refinement evidence.

The [LLDP context investigation](LLDP_FIELD_INITIALIZATION.md) explains why
whole-structure initialization discarded Eva's non-null context: its padding
was uninitialized. The corrected field-only requirements restore both caller
paths. Independent WP improves to 17/18; combined WP closes 7/7 but remains
unaccepted because of memory-model separation hypotheses. No proof count changes.

The latest [explicit dependency contracts](EXPLICIT_FROM.md) remove the Eva
missing-`\from` errors in the LLDP/Modbus helpers. Both helpers retain their
independent WP proofs. `modbusClientParseExceptionResp` gains an Eva+WP context
success; the LLDP MIB caller remains unresolved. At that stage, cumulative counts were
363 independent WP proofs and six additional context-only successes.

The initialized [IPv4](IPV4_HOLE_EVA_CONTEXT.md) and
[IPv6](IPV6_HOLE_EVA_CONTEXT.md) Eva contexts construct fragment and chunk
storage and include the real `netBufferAt` body. Eva+WP validates all 23 target
properties for `ipv4FindHole` and all 14 for `ipv6FindHole`. Independent WP
remains at 21/23 and 14/15 respectively; `netBufferAt` reproves 43/43.
At that stage the cumulative totals were 363 independent WP proofs and five
additional context-only successes. Both reports include replay and GUI commands.

The earlier [IPv4 hole assertion diagnostic](IPV4_HOLE_ASSERTIONS.md) separates the two
chunk-property assertions and returned-pointer postconditions. Both assertions
and `result_valid` prove; only `result_initialized` remains unproved (17/18).
Executable C is unchanged, and that report retains its earlier GUI command.

The earlier [buffer-predicate follow-up](BUFFER_PREDICATES.md) introduces shared descriptor
and payload predicates. `netBufferAt` proves 43/43 obligations; `ipv4FindHole`
was at 14/15 in that earlier run. The report includes the predicate design, a WP caveat about
combining validity and initialization, and fresh GUI/replay commands.

The [contract refinement](CONTRACT_REFINEMENT.md) adds validity/initialization
requirements, initialized-output postconditions, precise frames and loop
annotations to 36 functions. The 37-function replay closes 18 modular WP proofs;
14 have their selected callee dependencies closed, including 13 new accepted
successes. Four caller proofs remain conditional, and 19 functions remain
independently unresolved. At that stage the cumulative counts were 363 independent
WP and three additional generated-context Eva+WP successes. The report includes
an incremental patch, remaining obstacles and batch/GUI replay commands.

The earlier [targeted contract retry](TARGETED_CONTRACT_RETRY.md) examines 16 previously
unproved callers and 21 new callee specifications. It records a conditional
15/15-goal caller success for `ipCalcUpperLayerChecksum` and identifies generated
infinite-range frames that WP cannot use. The caller still depends on an
unproved callee specification. A separately reviewed, constant-return helper,
`mqttSnParsePingResp`, passed then, raising the independent total from 349 to 350.

The [all-function contract expansion](ALL_FUNCTION_CONTRACTS.md) covers all
6,613 production definitions: 380 preserved contracts, 483 new read-only
candidates, 230 parameter-frame candidates and 5,520 partial specifications with
unresolved effects. These default annotations add no new RTE proof certificates.
The report includes generation, validation and replay instructions.

The [`socket_misc.h` contracts](SOCKET_GENERATED_SPECS.md) are now enabled by
default and refined against the bodies. Read-only multicast helpers have empty
write frames; event and multicast mutations have more precise frames. The two
existing event getter/unregister proofs still pass. Other checks remain partial;
`ipv6DeriveInterfaceState` has 314/361 Qed goals proved and no complete certificate.

The [wall-timeout contract replay](IP_WALL_TIMEOUT_REPLAY.md) covers all 41 selected
IPv4/IPv6 functions: **24 independent proofs**, **2 additional context-only
successes**, and documented remaining blockers. Executable C is unchanged.

[`ipv6FindSrcAddr`](IPV6_FIND_SRC_PRECONDITIONS.md) now passes all 33 independent
WP obligations with parameter/count/initialization preconditions, a loop variant
and an intermediate assertion establishing initialization of the current address.

[`ipv6FindMulticastFilterEntry`](IPV6_FIND_MULTICAST_PRECONDITIONS.md) now passes
all 30 independent WP obligations with parameter validity, address initialization
and a decreasing loop variant, including runtime safety and termination.

[`ipv4CheckDestAddr`](IPV4_CHECK_DEST_PRECONDITIONS.md) now passes all 40 WP
obligations, including runtime safety and termination, with propagated callee
preconditions and the decreasing loop variant `IPV4_ADDR_LIST_SIZE - i`.

[`ipv4CheckSourceAddr`](IPV4_CHECK_SOURCE_PRECONDITIONS.md) now propagates its
callee's entry requirements and passes all 12 independent WP obligations by Qed.

The [latest `ipv6SetPrefix` Eva/WP run](IPV6_SET_PREFIX_CONTEXT.md) proves all
37 function obligations in its generated entry context. Caller preconditions are
reported separately; `not yet implemented` warnings no longer block runners.
Independent full-contract WP remains unresolved.

The [two IPv6 getter proofs](IPV6_GETTER_PRECONDITIONS.md) add explicit separation
preconditions and prove both functions without waiving model warnings. The
[earlier IPv4/IPv6 GUI index](GUI_UNRESOLVED_IP.md) lists the then-177 functions
without recorded independent proofs, with individual GUI commands.

The [three runtime fixes and targeted replay](RUNTIME_FIXES.md) apply the spin-lock,
signed-decoder and HTTP-buffer fixes. Two functions now have independent WP proofs;
HTTP remains unresolved. Native regressions pass for all three. Earlier records
below retain their original source hashes and configurations.

The [newly compilable-file proof report](NEWLY_COMPILABLE_PROOFS.md) records the
859-function attempt, 102 new full-contract proofs, annotation-only patch and replay
commands. The [SDK search](SDK_DEPENDENCIES.md) adds 55 parsing-only profiles;
[three reproduced runtime errors](NEW_RUNTIME_FINDINGS.md) remain documented with
suggested fixes and native reproductions.

The [dependency compilation environment](COMPILE_ENV.md) provides the new
crypto/TLS include paths, POSIX filesystem selection, SNMP feature dependencies,
and a replay command for compilation failures. These prerequisite checks do not
change the historical proof counts below.

Current runner defaults are the local string model and Eva before WP. The
[completed unresolved-function replay](EVA_LOCAL_REPLAY.md) keeps full-contract WP
proofs separate from combined Eva/WP results in generated entry contexts. Its
[per-function result record](eva-local-results.json) accounts for all 6,394 retries.

The [local string-model proof of `ipv6CompPrefix`](LOCAL_STRING_PREFIX_ASSERTIONS.md)
now proves all 77 goals after adding intermediate shift assertions. This model
removes `non_escaping` and its uses from a project copy of `string.h`.
Select it explicitly with `--string-model local-no-non-escaping` (now the default);
results record which model was used.

The [Eva-before-WP experiment for `ipv6CompPrefix`](EVA_WP_PREFIX.md) establishes
both `non_escaping` checks in a documented generated entry context and completes
the remaining WP goals. Its negative control demonstrates why this does not yet
certify the existing contract for all callers; the proof counts below are unchanged.

The preceding [full CVC5/assertion replay](REPLAY_ASSERTIONS.md) covers the
complete inventory and retries every core function individually. Its source-bound
results, extended-budget retries, and CLI/GUI commands supersede the counts below.
The earlier full-codebase records and targeted [IPv4 prefix fix](PREFIX_FIX.md)
remain available under their original hashes.

The inventory contains 6,613 production function definitions in 479 C files
and inventories 970 C/header files. There are 282 definitions in `ipv4`/`ipv6`
(110/172 respectively). This is an incomplete verification effort, not a
whole-codebase theorem. See [COVERAGE.md](COVERAGE.md) for the earlier recorded results.

## Replay

Use CycloneTCP base `28b61194d167b9abc157fdcb62e0adb4c5b36db5` plus the combined
codebase patch and a clean sibling Common checkout at
`83ff49c7ae34bc1a55aaec05e77e764015a0ace9`. Tools are Frama-C 33.0 (Arsenic),
GCC 14.2.0, Why3 1.8.2, Alt-Ergo 2.4.3, Z3 4.13.3, CVC5 1.2.1 and Python 3.
The [CVC5 update](../CVC5.md) describes the additional prover and how to regenerate
GUI commands. Older full-codebase results predate that update.
The [parent instructions](../README.md) describe the installed prover setup.

From CycloneTCP:

```sh
python3 -m unittest discover -s proof/frama-c -p test_verify.py
python3 -m unittest discover -s proof/frama-c/tcp -p test_verify_tcp.py
python3 -m unittest discover -s proof/frama-c/core -p 'test_*.py'
python3 -m unittest discover -s proof/frama-c/codebase -p 'test_*.py'
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase \
  --out proof/frama-c/codebase/out-final --jobs 3 \
  --wall-timeout 45 --diagnostic-wall-timeout 15
python3 proof/frama-c/core/check_profile.py \
  --out proof/frama-c/codebase/out-core-profile
python3 proof/frama-c/core/verify_core.py \
  --out proof/frama-c/codebase/out-core-current --jobs 3 --wall-timeout 60
python3 proof/frama-c/verify.py --out proof/frama-c/codebase/out-http-current
```

Exit 1 is expected while selected coverage is incomplete. Exit 0 requires every
selected function to have an accepted reviewed proof; `complete_codebase` also
requires the entire inventory. A successful Frama-C process exit is insufficient.

Without `--all-codebase`, the default scope is IPv4/IPv6. `--dirs` selects other
directories; `--functions` selects names within that scope. Every present IPv4/IPv6
function gets its own attempt. Unreviewed functions elsewhere are attempted in
translation-unit batches. A batch that stops on a dependency/model warning does
not establish that every function in that batch individually has that warning;
its functions remain unresolved under a shared failed attempt. `--baseline`
requests per-unit diagnostic batches throughout, with no positive certificates.

Each unit directory includes native/Frama-C commands, logs, generated configuration,
parsed function presence and baseline preprocessing comparison. Each proof
subdirectory retains its exact command, log, result and report when generated.
`summary.json` records every selected identity, including compilation failures
and functions disabled by configuration. For interactive inspection with the same
settings and separate GUI outputs, use the [GUI launcher](../GUI.md):

```sh
python3 proof/frama-c/gui.py \
  proof/frama-c/codebase/out-prefix-fixed-proof/ipv4__ipv4_misc.c/ipv4CompPrefix/command.txt
```

Outputs are regenerated locally and are excluded from the patch.

The [eight recorded unproved IPv4/IPv6 functions](GUI_UNPROVED.md) have a shared
preparation command and individual copyable GUI commands, with the specific goals
or model diagnostics to inspect. The later `ipv4CompPrefix` fix is identified there.

## Configuration and assumptions

The fixed [IPv4/IPv6 configuration](config/net_config.h) extends the previous core
profile. It enables Auto-IP, IPv4/IPv6 fragmentation and statistics, IPv6 routing,
PMTU, NDP, router advertisements, SLAAC, IGMP/MLD host support, and four multicast
source slots per address family. Other capacities retain upstream defaults.
Tracing is disabled. User state-change hooks are undefined. The machine is x86_64,
with Common's real no-RTOS clock/mutex bodies inlined where required.

Other translation units receive recorded entry-feature overrides inferred from
the support guards preceding their first definition. Optional TLS callbacks and
debug translation units are explicitly enabled; HTTP authentication uses its
underlying Basic/Digest switches. These are exploratory build
configurations, not a claim that all optional branches or hardware targets are
supported. Missing external components, such as CycloneCRYPTO or vendor SDKs,
remain compilation blockers. Hardware stubs are not invented to obtain proofs.

Contracts assume live, aligned typed objects, initialized read fields, buffer/list
bounds and relevant separation. Getter contracts currently exclude aliases between
an output and the containing interface, including some harmless self-aliases.
That is a real coverage restriction. The callers have not been proved to establish
these assumptions. The NDP option-parser contracts bound length by `SIZE_MAX-2048`
and require the supplied bytes to be readable and initialized.

Twenty dump/config-display targets cover trace-disabled bodies only. Their frame
annotations are guarded by the actual trace condition. State-change annotations
are guarded against enabled user hooks. Contracts that depend on the no-RTOS
clock/mutex implementation are guarded by its actual header selection. INFO and
WARNING logging use their own thresholds rather than the DEBUG threshold. No proof is claimed for arbitrary hooks,
RTOS/concurrency behavior, every preprocessor branch, or hardware operation.

The signed-shift defect in `ipv4CompPrefix` has been fixed with unsigned literals.
The targeted replay proves the function without any prefix-length precondition.
See [PREFIX_FIX.md](PREFIX_FIX.md) for current evidence and [FINDINGS.md](FINDINGS.md)
for the original defect and remaining historical proof obstacles.

## Acceptance and integrity

Positive certificates require a reviewed manifest target, unique source variant,
compiled presence, all scheduled obligations valid, runtime-error coverage (or an
explicit reviewed zero-RTE reason), and no disqualifying model/dependency warning.
Unsupported predicates and unknown indirect callees are rejected. Typed union
warnings are not treated as proofs. Standard-library contracts, Frama-C models,
SMT solvers and their implementations remain in the trusted boundary. Frama-C
does not support the general alignment and indirect-call RTE guards used here:
object alignment is an explicit assumption, and unknown indirect calls prevent
acceptance.

Source snapshots cover every production C/header and proof input. Finalization
compares the input sets as well as hashes, generated configurations, and the clean
pinned Common dependency. Production executable tokens must match upstream plus
the six previously authorized core fixes, the authorized IPv4 prefix fix and
the three [runtime fixes](RUNTIME_FIXES.md); the checker also permits a narrowly
recognized preprocessor wrapper containing only an ACSL comment. Native
preprocessing is compared byte-for-byte with that same approved baseline.

Earlier HTTP/TCP/core records and patches remain historical, under their original
profiles and input hashes. The annotated core targets and HTTP utilities receive separate fresh replays
in their original profiles; those source-bound results are listed separately in the new
coverage record. Earlier results are not silently reused. The new combined patch retains their artifacts. The older HTTP runner reports all six
utilities valid, but the additional codebase warning gate rejects `httpEncodeHexString`
for memory-model hypotheses; only five are accepted in the combined coverage.
A pass from that older runner alone is not the stricter combined acceptance decision.
Use unittest discovery as shown above; direct execution of `test_codebase.py`
currently reaches an early entry point before defining the later test classes.

## Packet-processing follow-up

[The focused report](PACKET_FOLLOWUP.md) covers three packet processors and nine
supporting functions, explicit dependency checks, the flexible-array/inlining/From
reproducers, remaining tool/model blockers and Eva+WP GUI replay commands.
[The result index](packet-followup-results.json) preserves scope and input provenance.
