# Codebase runtime-safety attempts, starting with IPv4/IPv6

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
