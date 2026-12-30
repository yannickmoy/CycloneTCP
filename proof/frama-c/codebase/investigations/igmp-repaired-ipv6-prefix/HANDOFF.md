# Repaired IPv6 prefix investigation

Local unreviewed submission; reviewed/accepted/certified=false. No production executable/model changes. General and ordinary-caller closure is not inferred from partial schedules.

Schedules:
- primary/ipv6GetPrefix: 191/192, RTE 24/24
- primary/ipv6SetPrefix: 374/376, RTE 31/31
- primary/netLock: 5/5, RTE 1/1
- primary/netUnlock: 5/5, RTE 1/1
- primary/osAcquireMutex: 1/1, RTE 0/0
- primary/osReleaseMutex: 1/1, RTE 0/0
- evidence/combined-proofGetPartial: 53/53, RTE 0/0
- evidence/combined-proofSetPositive: 156/156, RTE 0/0
- evidence/combined-proofSetZeroPartial: 156/156, RTE 0/0
- evidence/false-ipv6GetPrefix: 0/5, RTE 0/0
- evidence/false-ipv6SetPrefix: 0/6, RTE 0/0
- evidence/false-separation-wp: 9/10, RTE 0/0
- evidence/modular-proofAlias: 39/40, RTE 5/5
- evidence/modular-proofErrors: 68/70, RTE 0/0
- evidence/modular-proofGetPartial: 26/30, RTE 0/0
- evidence/modular-proofReadonly: 8/15, RTE 0/0
- evidence/modular-proofSetPositive: incomplete/missing export; announced [11]
- evidence/modular-proofSetZeroPartial: 10/11, RTE 0/0

Controls: 11 effective Eva; 3 named false WP; 1 ineffective records.

Scope and limitations:
- Fresh two-function source-bound Prefix investigation; no previous address-family helper proof or native success transferred. All review/acceptance/certification flags remain false.
- Setter NULL/index/length>=128 errors read no interface or prefix payload. Valid length0 STILL copies all16 prefix bytes and stores prefixLen before clearing lifetimes/permanent; flags and timestamp remain untouched. Positive length sets OnLink TRUE, Autonomous FALSE, infinite lifetimes and permanent TRUE. Context pointer is reread at unlock.
- Setter requires only selected entry writable, initialized readable input address and initialized/readable context pointer with readable context. Exact self-copy is permitted; partial address overlap excluded; selected entry cannot overlap context pointer. No other table states or entry padding/flags/timestamp initialization requirement. Byte and individual written-field initialization posts are obligations, never assumed bridges.
- Getter NULL interface/prefix returns before length pointer access; length NULL alone is not checked by actual source. Bad index copies unspecified and writes0 without interface/context reads. Active expired entry reads only lifetime and context pointer. Positive lifetime copies prefix then rereads selected prefixLen, then unlock rereads context pointer after both output writes.
- Getter output-prefix and output-length separation is a functional-post restriction, not a claim every overlapping-output call is undefined. Prefix output must not overwrite live prefixLen; both outputs protect final context-pointer read. Exact self-prefix/other-row prefix and length alias to already-consumed compatible lifetime are admitted when remaining requirements hold. No blanket interface separation or full-table initialization.
- Fresh actual locks and noRTOS mutex bodies independently selected; no physical driver, allocator, volatile clock or callback is called by the target bodies. Existing helper contracts remain source-bound; any residual call/init cuts stay explicit.
- Fresh captured profile IPv6/NDP enabled, prefix2/unicast3, virtual/VLAN/port-tagging enabled, noRTOS, IPv6trace0, MDNS responder disabled and no state-change hook. Other feature profiles outside evidence. Original15s baseline diagnostic only; Typed modular schedules are distinct.
- Public ipv6.h remains unchanged under incomplete-NetInterface late-contract convention. Target C contracts exactly match private provider declarations and parsed merged definitions. Mutex C/privateH contracts match; relative original os_port.h may consume original bare header. No installed public field contract claim.
- Independent/helper, modular finite callers, actual-body Eva/From and loaded saved-context target WP remain separate. Combined outcomes do not discharge producer alarms or general callee obligations. Missing JSON/zero schedules/timeouts are never proof; exact raw2/4-field identities and boolean iffValid enforced.
- Typed union/Hoare warnings, implicit memory hypotheses and unsupported alignment/function-pointer checks retained. No initialization bridge, shared model/executable/profile edit, inferred portable provenance or whole-object/padding initialization theorem.
- Native original/candidate select6 actual definitions in3 exact once-retained global/declaration prefixes; linkage selection is not universal execution. UBSan/GCC/x86_64 ABI only. Real lock bodies and libc, no excluded backend provider or observer interposition.
- Per native view215 explicit target calls:18 NULL/index/length errors,56 setters plus56 roundtrip getters,72 raw initialized getter field cases,4 readonly/partial cases and9 alias calls. Three actual-call false/separation aborts per view. Arbitrary stored multicast prefixes and prefixLen128/255 getter inputs are raw C field cases, not protocol-valid state claims.
- One overlapping-output aligned union fixture is outside the candidate separation requirement. It records copy-then-length overwrite under captured GCC union ABI; not a universal effective-type/provenance theorem. Other aliases preserve subsequent reads as stated. Aggregate-zero representation frames are captured ABI only; partial fixtures inspect only actual written/read fields.
- Candidate1/setup1 retained strict rejection of taking address of packed Ipv6Addr.dw member in negative7. Candidate2 changes only that fixture to an aligned union overlay. Requirements/posts/loops/C/H/body/profile/oracles unchanged; setup2 repeats46 zero-goal diagnostics. Native draft1 preserved; draft2 uses the same explicit aligned overlay and candidate2 relocation before first native run. No substantive refinement/retry.
- Formal controls require intended first source-bound alarms. False posts/separation require own non-bottom return under conservative classifier; earlier cuts, Unknown or pruning remain ineffective. Early false witnesses do not establish all active domains. From Considered valid is not independent proof.
- Full751 installed-share files and27856 nativeSDK headers plus snapshot/siblings/config/resolvedtools/actualargv captured; not fullOS/shared libraries/plugin image. Raw7CSV fields, exact recognized continuations/statuses/multiplicities preserved; narrow builtin-directory normalization only. Genuine solver/status/missing-report variance remains separate.
- Prior1544-file Anycast seal rehashed unchanged. Existing six exact nicGetLogicalInterface continuation keys are reader rules only, separately tested, not inherited proof. No new confirmed production defect or repair; no ordinary public caller/network or arbitrary overlapping-output functional closure.

Policy31+feature15 passed under contemporaneous capture.
From CycloneTCP use baseline.py for fresh resolver profile, then candidate2/replay.py and candidate2/evidence.py --run FRESH_BASELINE --out FRESH_PHASE; native1/native_replay.py same parameters. Wrap each with full_share_freeze.py and exact generatedconfig/Why3/native/WP/runner pins. replay_validator.py accepts explicit --run --primary --evidence --native --out, optional --expect. Strict keys/argv/native identity; genuine solver/status/missing-report/conditional-stage variance retained.
