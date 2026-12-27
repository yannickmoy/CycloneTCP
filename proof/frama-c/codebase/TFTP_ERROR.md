# TFTP ERROR processing

`tftpClientProcessErrorPacket` is reviewed with **19/19 independent goals**, including **11 runtime checks**. The production runner confirms the result. Executable C is unchanged.

The contract covers the full input domains under the existing profile where `TFTP_TRACE_LEVEL` is undefined and debug calls disappear. It proves source-port rejection, the exact error-state transition, state-only writes and conditional initialization. Short packets allow NULL context and packet pointers. Rejected ports allow NULL packets at any length. Accepted lengths4 and5 also allow NULL packets. Longer accepted packets require a valid packet base and only the terminal payload byte to be readable and initialized. There is no separation requirement or blanket initialization requirement.

The final independent proof retains the actual payload-tail read and proves its validity and initialization. It has no ignored or hidden model hypotheses. The base-pointer clause addresses the fixed-width opcode field at offset0 without reading its value. Earlier aggregate and byte-cast formulations produced flexible-array translation warnings; those attempts are preserved.

The guard caller passes4/4 goals, five assertions, one dependency and32call preconditions. Its property report is67Valid,2Dead and one deliberately false assertion. The standard canonical caller remains labelled **unproved** with17Valid/2Dead target properties because it does not enter the tail-read branch. A separate tail caller has80Valid properties, seven genuine assertions, one dependency and40valid call preconditions; its4/4 combined goals retain union/unsized-array model warnings and are supplemental evidence. Eva checks the actual tail path.

**1,376,259 native calls** pass ASan/UBSan and an independent transition oracle, including all16-bit source-port patterns, full-width state samples, NULL/readonly inputs, partial initialization,65,536 union-backed tail/state aliases and whole-object frames. A separate invalid NULL-tail probe is rejected by UBSan at the actual source expression, confirming the native build retains the read. That probe is outside the contract and is not an implementation-defect claim.

Six strict callers, two rejected false postconditions, body/preprocessing audits, stable hashes,31policy tests and15feature tests pass. The first production-run registry error and earlier model warnings remain archived. No installed model or executable source changed.

[Evidence](tftp-error-results.json); [patch](tftp-error-proof.patch).

Replay:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/tftp-error-selection.json --out FRESH_MAIN --jobs 2 --prover-jobs 2 --timeout 1 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_tftp_error.py --run proof/frama-c/codebase/out-tftp-error-baseline --baseline-tree proof/frama-c/codebase/out-tftp-error-next/before --context guards --out FRESH_GUARDS
python3 proof/frama-c/codebase/verify_tftp_error.py --run proof/frama-c/codebase/out-tftp-error-baseline --baseline-tree proof/frama-c/codebase/out-tftp-error-next/before --context tail --out FRESH_TAIL
python3 proof/frama-c/codebase/verify_tftp_error_native.py --run proof/frama-c/codebase/out-tftp-error-baseline --out FRESH_NATIVE
~~~
