# Repaired IPv6 router/DNS investigation

Local unreviewed submission; reviewed/accepted/certified=false. No production executable/model changes. General and ordinary-caller closure is not inferred from partial schedules.

Schedules:
- primary/ipv6GetDefaultRouter: 140/141, RTE 18/18
- primary/ipv6GetDnsServer: 70/71, RTE 10/10
- primary/ipv6SetDefaultRouter: 243/251, RTE 25/25
- primary/ipv6SetDnsServer: 82/83, RTE 11/11
- primary/netLock: 5/5, RTE 1/1
- primary/netUnlock: 5/5, RTE 1/1
- primary/osAcquireMutex: 1/1, RTE 0/0
- primary/osReleaseMutex: 1/1, RTE 0/0
- evidence/combined-proofDnsPartial-ipv6SetDnsServer: 36/36, RTE 0/0
- evidence/combined-proofGetPartial-ipv6GetDefaultRouter: 43/43, RTE 0/0
- evidence/combined-proofGetPartial-ipv6GetDnsServer: 26/26, RTE 0/0
- evidence/combined-proofRouterActive-ipv6SetDefaultRouter: 123/124, RTE 0/0
- evidence/combined-proofRouterZeroPartial-ipv6SetDefaultRouter: 117/118, RTE 0/0
- evidence/false-ipv6GetDefaultRouter: 0/5, RTE 0/0
- evidence/false-ipv6GetDnsServer: 0/4, RTE 0/0
- evidence/false-ipv6SetDefaultRouter: 0/6, RTE 0/0
- evidence/false-ipv6SetDnsServer: 0/5, RTE 0/0
- evidence/false-separation-wp: 10/11, RTE 0/0
- evidence/modular-proofAlias: 62/66, RTE 6/6
- evidence/modular-proofDnsPartial: 17/19, RTE 0/0
- evidence/modular-proofErrors: 96/100, RTE 0/0
- evidence/modular-proofGetPartial: 26/31, RTE 0/0
- evidence/modular-proofReadonly: 13/21, RTE 0/0
- evidence/modular-proofReadonlyMulticast: 21/22, RTE 0/0
- evidence/modular-proofRouterActive: 11/15, RTE 0/0
- evidence/modular-proofRouterZeroPartial: 10/14, RTE 0/0

Controls: 13 effective Eva; 5 named false WP; 1 ineffective records.

Scope and limitations:
- Fresh four-target source-bound default-router/DNS investigation. No previous Prefix/Anycast helper proof or native success transferred; review/acceptance/certification flags remain false.
- Setters NULL/index errors read no interface/address payload. In-range multicast rejection reads only initialized readable addr.b0 before context; readonly/partial unused interface and uninitialized address suffix are admitted. Active copies require selected storage writable, initialized readable source and context pointer/readable context, with exact self-copy or disjoint address locations.
- Router setter copies address then writes preference0 BEFORE comparing live input against IPV6_UNSPECIFIED_ADDR. Candidate protects input against preference-write overlap; lifetime/permanent are set only after comparison, timestamp untouched. The zero/nonzero functional post is relative to Pre bytes of the actual constant; it does not silently infer literal zero from an initialization predicate under no-init-const.
- DNS setter copies selected address and then rereads context pointer at unlock; zero addresses are accepted. Both setters protect the final context-pointer reread, without blanket full-table initialization or all-interface separation. Guarded field validity remains subject to Typed object/provenance hypotheses; native fixtures use actual containing NetInterface objects.
- Router getter reaches only selected lifetime and context on expired path; address bytes needed only for positive lifetime. DNS getter always reaches selected address in range. Both preserve NULL/index early cases, readonly context/interface, exact self-copy and another-row output, while excluding partial source/output overlap and output corruption of the final context-pointer reread.
- Actual imported local string-model memcmp contract is a trusted-library boundary: valid/readable and initialized char extents, result equals logic memcmp. No independently proved C memcmp implementation or custom successful provider is claimed. Native uses real libc. Actual noRTOS mutex/locks are freshly independently selected, no allocator/clock/backend callback is reached by these four target bodies.
- Whole-address initialization, byte relations, individually written router scalar initialization and frame/termination properties remain distinct obligations. No byte-to-word initialization bridge, blanket object/padding initialization or inferred portability from native ABI observations.
- Fresh automatic IPv6/NDP/noRTOS profile: router2,DNS2,unicast3,virtual/VLAN/port-tagging enabled,MDNS responder disabled,IPv6trace0,no state-change hook. Other profiles are outside evidence. Original router baselines15s timeouts and DNS unreviewed baseline outcomes are diagnostics, including any Bytes/inlining choices; fresh target schedules use Typed modular bodies.
- Public ipv6.h unchanged under incomplete-NetInterface late-prototype convention. Four C contracts exactly match private provider declarations and parsed merged definitions. Mutex C/privateH match; relative original os_port.h can consume original bare header. No installed public field contract claim.
- Independent/helpers, modular finite callers, actual-body Eva/From and five potential saved-context target schedules remain separate. Combined results do not discharge producer alarms or general helper assumptions. Missing exports/zero goals/timeouts are never proof; actual nonempty2/4-field identities and boolean iffValid enforced.
- Typed union/Hoare model warnings, implicit memory hypotheses and unsupported alignment/function-pointer checks retained. No shared model/executable/profile edit. No RTOS behavior or physical callback closure is inferred.
- Native original/candidate select8 actual definitions in3 once-retained global/declaration prefixes. This is linkage selection, not universal execution. UBSan/GCC/x86_64 ABI only; real libc/locks, no backend substitutes/observers. Selected strict units retain only unused-parameter and original core/net.c netDefaultContext unused-variable exceptions.
- Per native view120 explicit target calls:36 NULL/index/first-byte rejections,32 setter/getter matrix calls,32 raw getter cases,8 readonly/partial and12 self/other-row alias calls. Five actual-call false/separation aborts per view. Arbitrary stored multicast addresses and raw lifetime values are initialized C states, not protocol-valid network state claims.
- Native whole-interface byte frames rely on captured aggregate-zero representation and ABI, not portable padding initialization. Partial fixtures inspect only reached/written fields. The formal negative preference-cast alias is not executed natively and is not a universal effective-type/provenance or confirmed defect witness.
- Unexecuted contract-draft1 router literal-zero relation was replaced in contract-draft2 by equality/inequality to actual Pre constant bytes before first candidate generation. Exact draft diff preserved; actual requirements/frame/body/helpers/profile unchanged. This was preparation, not a substantive refinement or retry.
- Formal intended negatives require first source-bound named alarms; false posts/separation additionally require own non-bottom return. Earlier cuts/Unknown/pruning remain ineffective. Early false witnesses do not establish consistency of every active domain. From Considered valid is not independent proof.
- All751 installed-share files and27856 nativeSDK headers, snapshot/siblings/config/resolvedtools/actualargv captured; not fullOS/shared libraries/plugin image. Literal seven-column CSV, exact recognized continuations/statuses/multiplicities retained; narrow builtin-directory normalization only, genuine solver/status/conditional-stage variance reported separately.
- Prior1223-file Prefix seal rehashed unchanged. Existing nicGetLogicalInterface continuation rules are reader logic only, independently checked against control rows; no preceding proof transferred. No new confirmed source defect or repair, no automatic general API acceptance or ordinary public/network reachability claim.

Policy31+feature15 passed under contemporaneous capture.
From CycloneTCP use baseline.py for fresh resolver profile, then candidate1/replay.py and candidate1/evidence.py --run FRESH_BASELINE --out FRESH_PHASE; native1/native_replay.py same parameters. Wrap each with full_share_freeze.py and exact generatedconfig/Why3/native/WP/runner pins. replay_validator.py accepts explicit --run --primary --evidence --native --out, optional --expect. Strict keys/argv/native identity; genuine solver/status/missing-report/conditional-stage variance retained.
