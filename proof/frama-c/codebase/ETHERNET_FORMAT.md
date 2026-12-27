# MAC and EUI-64 formatting

`macAddrToString` and `eui64AddrToString` remain unreviewed. Their automatic baselines timed out. The final candidates parse, but both independent and full caller WP abort on the generated `sprintf` contract's **unbounded output range**, without producing a goal report. Production code, annotations and library models are unchanged.

The caller-owned candidates require six/eight initialized input bytes and exactly 18/24 writable output bytes, including the terminator. Input and output may overlap because the address values are evaluated before the formatter writes. General candidates retain the optional null output and actual private static buffers; no bounded frame is claimed for that private storage.

Eva validates all 12 general or eight caller-owned call preconditions and the return-pointer dependency clause for each function. The output-data dependency, bounded writes, initialization, terminator and concrete formatting assertions remain unresolved. The generated variadic contract specifies a readable format string and an unbounded destination range; no replacement formatter specification was assumed.

Selected non-null guard checks pass 1/1 each. Removing the guard fails 0/1, as do two false postconditions. These are limited control checks, not whole-function proofs.

**1,441,794 actual formatter calls pass ASan/UBSan**, with an independent hexadecimal oracle, exact terminators and complete initialized-object frames. Tests cover all byte-pair samples, four field patterns, overlapping buffers, read-only addresses, fresh outputs, static-buffer reuse and independence of the two static buffers. A deliberately wrong oracle triggers an assertion, and assertions are confirmed enabled.

Six strict callers, source/preprocessor/body audits and 31 policy plus 15 feature tests complete the controls. Initial driver, specification-syntax, header-order and static-normalization audit failures are retained. The next missing proof step is a justified finite model or actual-body proof of the formatter dependency; native success does not supply that theorem.

[Evidence](ethernet-format-results.json); candidates: [MAC general](ethernet-format-mac-general-proof.patch), [MAC owned](ethernet-format-mac-owned-proof.patch), [EUI-64 general](ethernet-format-eui64-general-proof.patch), [EUI-64 owned](ethernet-format-eui64-owned-proof.patch).

~~~sh
python3 proof/frama-c/codebase/verify_ethernet_format.py --run proof/frama-c/codebase/out-ethernet-format-baseline --kind mac --mode owned --out FRESH_MAC
python3 proof/frama-c/codebase/verify_ethernet_format.py --run proof/frama-c/codebase/out-ethernet-format-baseline --kind eui64 --mode general --out FRESH_EUI
python3 proof/frama-c/codebase/verify_ethernet_format_native.py --run proof/frama-c/codebase/out-ethernet-format-baseline --out FRESH_NATIVE
~~~
