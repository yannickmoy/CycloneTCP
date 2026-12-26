# MIB-II IPv4 statistics getters

All16 getters pass **176/176 independent Typed goals**, including80 generated runtime-safety checks. Their combined caller runs pass **64/64 goals**,932 selected properties,108 genuine assertions,472 caller preconditions and32 dependency clauses. They remain **unreviewed for general use** because Typed explicitly warns that union access may be unsound. Production C/H files and installed models are unchanged.

| Function | Source field in ipv4SystemStats | Source bits | Independent | Caller |
| --- | --- | ---: | ---: | ---: |
| mib2GetIpInReceives | inReceives | 64 | 11/11 | 4/4 |
| mib2GetIpInHdrErrors | inHdrErrors | 32 | 11/11 | 4/4 |
| mib2GetIpInAddrErrors | inAddrErrors | 32 | 11/11 | 4/4 |
| mib2GetIpForwDatagrams | inForwDatagrams | 64 | 11/11 | 4/4 |
| mib2GetIpInUnknownProtos | inUnknownProtos | 32 | 11/11 | 4/4 |
| mib2GetIpInDiscards | inDiscards | 32 | 11/11 | 4/4 |
| mib2GetIpInDelivers | inDelivers | 64 | 11/11 | 4/4 |
| mib2GetIpOutRequests | outRequests | 64 | 11/11 | 4/4 |
| mib2GetIpOutDiscards | outDiscards | 32 | 11/11 | 4/4 |
| mib2GetIpOutNoRoutes | outNoRoutes | 32 | 11/11 | 4/4 |
| mib2GetIpReasmReqds | reasmReqds | 32 | 11/11 | 4/4 |
| mib2GetIpReasmOKs | reasmOKs | 32 | 11/11 | 4/4 |
| mib2GetIpReasmFails | reasmFails | 32 | 11/11 | 4/4 |
| mib2GetIpFragOKs | outFragOKs | 32 | 11/11 | 4/4 |
| mib2GetIpFragFails | outFragFails | 32 | 11/11 | 4/4 |
| mib2GetIpFragCreates | outFragCreates | 32 | 11/11 | 4/4 |

Each contract admits the full source integer range and specifies the exact uint32 result, including truncation of the four64-bit counters. It requires only the initialized nonnull default pointer, its object-pointer fact, the readable initialized selected field and a writable output counter32 member. Unused arguments remain unrestricted, including NULL, unread lengths and ignored pointers into the private global. No separation or whole-context/whole-output initialization is added. Callers retain partial and read-only contexts, same-storage uint32 source/output, ignored length/output aliases and exact scalar output storage.

The proof uses the real private `netDefaultContext` and actual getter body in an annotation-only amalgamation. The old helper contract requires writable context storage unnecessarily; that annotation is omitted in the final view, while its body is inlined and checked. Native preprocessing matches the original amalgamation, and both selected bodies match their separately preprocessed units. MIB2, its IP group, and IPv4 are enabled. `-wp-alias-vars netDefaultContext` avoids implicit separation of that private global.

The original-contract baseline passes4/8 per function and has an unsupported inlined statement contract, so it is only a diagnostic. Final independent runs contain no skipped statement contract or extra memory-model hypotheses. The five generated RTE checks per function cover field initialization, access and pointer use; tool-wide unsupported alignment/function-call checks are not counted as proved. The target bodies contain no indirect function calls. Region trials for one32-bit and one64-bit source both abort in the existing string logic with `Attempt to load int without region`, before producing reports. Neither model is repaired or newly accepted.

Eva alone leaves the arbitrary-value equality assertion and target equality postcondition Unknown for each function; combined WP closes them. All32 From clauses are already Valid in Eva. Each caller also contains one deliberately false assertion, correctly rejected. All16 false-value postcondition controls are rejected, and32 caller files pass strict native type checks.

**7,079,440 ASan/UBSan calls** pass using the original implementations. An arithmetic modulo2^32 oracle covers65,536 fullwidth patterns and12 boundary inputs per getter, output offsets0/1/3, read-only contexts, valid uint32 source aliases, ignored global/length aliases, exact uint32 storage and complete byte frames. Finite native results do not replace the unresolved union-model review.

All31 policy and15 feature tests pass. [Evidence](mib2-ip-counters-results.json) binds commands, source/configuration hashes, baseline and alternate-model diagnostics; [patch](mib2-ip-counters-proof.patch) contains the maintained drivers. Replay from `CycloneTCP` with fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_mib2_ip_counters.py --run proof/frama-c/codebase/out-net-mac-third --baseline --out FRESH_BASELINE
python3 proof/frama-c/codebase/verify_mib2_ip_counters.py --run proof/frama-c/codebase/out-net-mac-third --out FRESH_BODY
python3 proof/frama-c/codebase/verify_mib2_ip_counters_native.py --run proof/frama-c/codebase/out-net-mac-third --proof-run FRESH_BODY --out FRESH_NATIVE
~~~
