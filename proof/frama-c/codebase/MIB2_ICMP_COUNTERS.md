# MIB-II ICMP statistics getters

All26 getters pass **286/286 independent Typed goals**, including130 generated runtime-safety checks. Their combined caller runs pass **104/104 goals**,1560 selected properties,182 genuine assertions,806 caller preconditions and52 dependency clauses. They remain **unreviewed for general use** because Typed explicitly warns that union access may be unsound. Production C/H files and installed models are unchanged.

| Function | Source field in icmpStats | Source bits | Independent | Caller |
| --- | --- | ---: | ---: | ---: |
| mib2GetIcmpInMsgs | inMsgs | 32 | 11/11 | 4/4 |
| mib2GetIcmpInErrors | inErrors | 32 | 11/11 | 4/4 |
| mib2GetIcmpInDestUnreachs | inPkts[ICMP_TYPE_DEST_UNREACHABLE] | 32 | 11/11 | 4/4 |
| mib2GetIcmpInTimeExcds | inPkts[ICMP_TYPE_TIME_EXCEEDED] | 32 | 11/11 | 4/4 |
| mib2GetIcmpInParmProbs | inPkts[ICMP_TYPE_PARAM_PROBLEM] | 32 | 11/11 | 4/4 |
| mib2GetIcmpInSrcQuenchs | inPkts[ICMP_TYPE_SOURCE_QUENCH] | 32 | 11/11 | 4/4 |
| mib2GetIcmpInRedirects | inPkts[ICMP_TYPE_REDIRECT] | 32 | 11/11 | 4/4 |
| mib2GetIcmpInEchos | inPkts[ICMP_TYPE_ECHO_REQUEST] | 32 | 11/11 | 4/4 |
| mib2GetIcmpInEchoReps | inPkts[ICMP_TYPE_ECHO_REPLY] | 32 | 11/11 | 4/4 |
| mib2GetIcmpInTimestamps | inPkts[ICMP_TYPE_TIMESTAMP_REQUEST] | 32 | 11/11 | 4/4 |
| mib2GetIcmpInTimestampReps | inPkts[ICMP_TYPE_TIMESTAMP_REPLY] | 32 | 11/11 | 4/4 |
| mib2GetIcmpInAddrMasks | inPkts[ICMP_TYPE_ADDR_MASK_REQUEST] | 32 | 11/11 | 4/4 |
| mib2GetIcmpInAddrMaskReps | inPkts[ICMP_TYPE_ADDR_MASK_REPLY] | 32 | 11/11 | 4/4 |
| mib2GetIcmpOutMsgs | outMsgs | 32 | 11/11 | 4/4 |
| mib2GetIcmpOutErrors | outErrors | 32 | 11/11 | 4/4 |
| mib2GetIcmpOutDestUnreachs | outPkts[ICMP_TYPE_DEST_UNREACHABLE] | 32 | 11/11 | 4/4 |
| mib2GetIcmpOutTimeExcds | outPkts[ICMP_TYPE_TIME_EXCEEDED] | 32 | 11/11 | 4/4 |
| mib2GetIcmpOutParmProbs | outPkts[ICMP_TYPE_PARAM_PROBLEM] | 32 | 11/11 | 4/4 |
| mib2GetIcmpOutSrcQuenchs | outPkts[ICMP_TYPE_SOURCE_QUENCH] | 32 | 11/11 | 4/4 |
| mib2GetIcmpOutRedirects | outPkts[ICMP_TYPE_REDIRECT] | 32 | 11/11 | 4/4 |
| mib2GetIcmpOutEchos | outPkts[ICMP_TYPE_ECHO_REQUEST] | 32 | 11/11 | 4/4 |
| mib2GetIcmpOutEchoReps | outPkts[ICMP_TYPE_ECHO_REPLY] | 32 | 11/11 | 4/4 |
| mib2GetIcmpOutTimestamps | outPkts[ICMP_TYPE_TIMESTAMP_REQUEST] | 32 | 11/11 | 4/4 |
| mib2GetIcmpOutTimestampReps | outPkts[ICMP_TYPE_TIMESTAMP_REPLY] | 32 | 11/11 | 4/4 |
| mib2GetIcmpOutAddrMasks | outPkts[ICMP_TYPE_ADDR_MASK_REQUEST] | 32 | 11/11 | 4/4 |
| mib2GetIcmpOutAddrMaskReps | outPkts[ICMP_TYPE_ADDR_MASK_REPLY] | 32 | 11/11 | 4/4 |

Each contract admits the full source integer range and specifies the exact uint32 result, with the exact selected scalar or fixed-index array value. It requires only the initialized nonnull default pointer, its object-pointer fact, the readable initialized selected field and a writable output counter32 member. Unused arguments remain unrestricted, including NULL, unread lengths and ignored pointers into the private global. No separation or whole-context/whole-output initialization is added. Callers retain partial and read-only contexts, same-storage uint32 source/output, ignored length/output aliases and exact scalar output storage.

The proof uses the real private `netDefaultContext` and actual getter body in an annotation-only amalgamation. The old helper contract requires writable context storage unnecessarily; that annotation is omitted in the final view, while its body is inlined and checked. Native preprocessing matches the original amalgamation, and both selected bodies match their separately preprocessed units. MIB2, its ICMP group, ICMP statistics, and IPv4 are enabled. `-wp-alias-vars netDefaultContext` avoids implicit separation of that private global.

The original-contract baseline passes4/8 per function and has an unsupported inlined statement contract, so it is only a diagnostic. Final independent runs contain no skipped statement contract or extra memory-model hypotheses. The five generated RTE checks per function cover field initialization, access and pointer use; tool-wide unsupported alignment/function-call checks are not counted as proved. The target bodies contain no indirect function calls. Region trials for one scalar field and one array element both abort in the existing string logic with `Attempt to load int without region`, before producing reports. Neither model is repaired or newly accepted.

Eva alone leaves the arbitrary-value equality assertion and target equality postcondition Unknown for each function; combined WP closes them. All52 From clauses are already Valid in Eva. Each caller also contains one deliberately false assertion, correctly rejected. All26 false-value postcondition controls are rejected, and52 caller files pass strict native type checks.

**11,930,074 ASan/UBSan calls** pass using the original implementations. An arithmetic modulo2^32 oracle covers65,536 fullwidth patterns and12 boundary inputs per getter, output offsets0/1/3, read-only contexts, valid uint32 source aliases, ignored global/length aliases, exact uint32 storage and complete byte frames. Finite native results do not replace the unresolved union-model review.

All31 policy and15 feature tests pass. [Evidence](mib2-icmp-counters-results.json) binds commands, source/configuration hashes, baseline and alternate-model diagnostics; [patch](mib2-icmp-counters-proof.patch) contains the maintained drivers. Replay from `CycloneTCP` with fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_mib2_icmp_counters.py --run proof/frama-c/codebase/out-net-mac-third --baseline --out FRESH_BASELINE
python3 proof/frama-c/codebase/verify_mib2_icmp_counters.py --run proof/frama-c/codebase/out-net-mac-third --out FRESH_BODY
python3 proof/frama-c/codebase/verify_mib2_icmp_counters_native.py --run proof/frama-c/codebase/out-net-mac-third --proof-run FRESH_BODY --out FRESH_NATIVE
~~~
