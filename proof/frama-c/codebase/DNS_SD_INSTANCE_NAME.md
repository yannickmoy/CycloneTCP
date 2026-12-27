# DNS-SD instance renaming: range defect and open proof

`dnsSdResponderChangeInstanceName` remains unproved. A valid 32-byte-bounded name, `X (2147483647)`, becomes `X (2147483648)` after one rename. The next rename passes `2147483648)` to `atoi`, exceeding this profile's `INT_MAX`. The conversion has undefined behavior under [C11 draft N1548, §7.22.1 paragraph 1](https://www.open-std.org/jtc1/sc22/wg14/www/docs/n1548.pdf). The registration path checks name length but does not check numeric suffix representability. This is a conversion defect, not unsigned increment overflow. Production C and headers are unchanged. A future implementation fix needs bounded numeric parsing with explicit overflow handling and a defined naming policy at the boundary.

The general candidate closes **76/90 independent goals**, including **35/38 runtime checks**. Excluding names ending in `)` closes **80/95**, also 35/38 runtime checks. Combined caller runs close 44/56 and 47/59 respectively; dependencies remain Unknown. Neither scope is accepted. Open obligations include initialization, pointer validity, string bounds, formatting/concatenation effects, frames and exits. The no-suffix exclusion is a checked assertion; original executable branches remain present.

The installed `atoi` model requires a readable string but has no numeric range precondition. A separate, nonexecuted probe with `-wp-init-const` proves its call precondition for `"2147483648"`; a deliberately false assertion still fails (4/5 total). This documents a missing library requirement, not C correctness or global inconsistency. Installed library headers are hashed and unchanged. Constant initialization closes one format-literal check in the no-suffix candidate; other library obligations remain open. The sprintf infinite-region warning concerns modeled effects.

**697,328 defined-input native calls** pass ASan/UBSan and independent formatting/frame checks: 8,383 plain names and 688,945 numeric-suffix cases. Tests cover name lengths, bytes 1..255, numeric samples through INT_MAX, partial initialization and whole-service frames. Separate diagnostic binaries intercept `atoi` and abort before the out-of-range conversion for direct and repeated-renaming witnesses; a positive guard control also aborts. These diagnostic aborts are not crashes of unmodified production code, and the undefined conversion is never executed.

Nine strict caller compilations, four rejected false postconditions, source/preprocessing audits, stable input hashes, 31 policy tests and 15 feature tests pass. Earlier parse, include-order, array-string-logic and control-check failures remain archived. Raw Eva and combined statuses are retained, including the no-suffix excluded-branch status. No installed model, production implementation or accepted registry entry was changed.

[Evidence](dns-sd-instance-name-results.json), [general candidate patch](dns-sd-instance-name-proof.patch), [no-suffix candidate patch](dns-sd-instance-name-no-suffix-proof.patch).

Replay from CycloneTCP into fresh output directories:

~~~sh
python3 proof/frama-c/codebase/verify_dns_sd_instance_name.py --run proof/frama-c/codebase/out-dns-sd-instance-name-baseline --scope general --init-const --out FRESH_GENERAL
python3 proof/frama-c/codebase/verify_dns_sd_instance_name.py --run proof/frama-c/codebase/out-dns-sd-instance-name-baseline --scope no-suffix --init-const --out FRESH_NO_SUFFIX
python3 proof/frama-c/codebase/verify_dns_sd_instance_name_native.py --run proof/frama-c/codebase/out-dns-sd-instance-name-baseline --out FRESH_NATIVE
~~~
