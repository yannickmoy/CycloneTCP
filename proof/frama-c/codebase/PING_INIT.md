# Ping context initialization

`pingInit` remains independently unproved: its original-contract baseline passes **5/13 goals**, and an explicit actual-body contract passes **14/23**, including **all three direct runtime-safety checks**. The `memset` call precondition remains open, so those direct RTE results do not establish complete safety. Production C/H files and installed models are unchanged.

The view uses the real private `netDefaultContext` and inlines the actual getter body in an annotation-only amalgamation. Active calls require a writable PingContext and an initialized null-or-object default pointer. They do not require its pointee to be readable or writable. NULL output remains a no-op even if the private pointer representation must not be evaluated. Read-only and one-past default pointers, and storage shared between the output and default pointee, remain admitted. The target should zero the context, copy that pointer and set the default timeout. Native preprocessing and separately preprocessed function bodies match the originals.

WP's Typed model hides the structure-to-char cast at `memset`: the proof has a49-cell structure allocation but must validate88 native bytes through an unconstrained cast result. Open obligations are the memset precondition, whole-output initialization, pointer/scalar/buffer zero-value postconditions and three byte-frame checks. Adding stronger allocation assumptions would not justify hiding this model gap. Region aborts in the existing string-model logic with an integer load lacking a region, before producing a report. Neither model is changed or newly accepted.

Final combined callers pass **6/6 WP goals**, **11 genuine assertions**, **18 caller preconditions** and **one From clause**. Their selected properties are **53 Valid and one deliberately false Invalid/unreachable assertion**. Cases include fresh output, reinitialization, null output/default, unread context fields, read-only and one-past defaults, and a union-member output/default-storage alias. A false timeout postcondition is rejected,0/1. Three caller files pass strict native typing. These constructed contexts do not close the independent cast gap.

**2,305 ASan/UBSan calls** pass using the original bodies and libc memset: all256 initial byte fills, four default-pointer cases, full output/context byte frames, allocated default/output aliases and a null call with an unread pointer representation. This is finite behavior evidence. The baseline's getter contract requires a writable entire default context and loses the read-only caller path; that diagnostic is retained, not counted as coverage.

The31 policy and15 feature tests pass. [Evidence](ping-init-results.json) binds commands, hashes, diagnostic models and controls; [patch](ping-init-proof.patch) contains maintained drivers, byte-identical to their recorded `/tmp` originals.

Replay from `CycloneTCP` with the pinned profile and fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_ping_init.py --run proof/frama-c/codebase/out-net-mac-third --baseline --out FRESH_BASELINE
python3 proof/frama-c/codebase/verify_ping_init.py --run proof/frama-c/codebase/out-net-mac-third --out FRESH_BODY
python3 proof/frama-c/codebase/verify_ping_init_context.py --run proof/frama-c/codebase/out-net-mac-third --proof-run FRESH_BODY --out FRESH_CALLERS
python3 proof/frama-c/codebase/verify_ping_init_native.py --run proof/frama-c/codebase/out-net-mac-third --proof-run FRESH_BODY --out FRESH_NATIVE
~~~
