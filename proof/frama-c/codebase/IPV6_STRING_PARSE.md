# IPv6 hexadecimal parsing — unresolved model trust failure

`ipv6StringToAddr` remains unreviewed. **Typed proves a false union byte-preservation claim.** With all bytes initially `0xa5`, the original parser successfully parses `"::"` and changes byte zero from 165 to 0 (and word zero from 42405 to 0). Typed nevertheless proves that the byte is unchanged, 1/1. The corresponding false word-preservation postcondition is rejected, 0/1. The reusable control reproduces both results and the native counterexample; Eva validates all five caller preconditions. Eva itself leaves the false postcondition Unknown.

The packed address stores byte, word and double-word views in the same 16 bytes. Typed warns about union accesses and does not preserve the required relationship between these views. Goal totals below are diagnostics, not accepted evidence of byte-view correctness. The earlier Bytes model is also untrusted. Production source/header bytes and installed models were not changed. The registry now selects Typed with `reviewed=false`; no candidate annotation patch was adopted.

| View | Independent | Full combined |
| --- | ---: | ---: |
| General first | 204/209 (74/78 runtime checks) | 32/53 |
| General refined | 217/219 (78/78 runtime checks, conditional) | 32/53 |
| Refined with explicit caller initialization | unchanged | 32/45 |

The refined view leaves establishment and preservation of `initialized_suffix` unproved. Its dependent initialization checks therefore do not close the original gap. The first view also leaves the exact error-code result open. Eight full-caller failures came from fixture initialization-loop termination; replacing those loops with explicit assignments removes them, leaving thirteen concrete result/word assertions unresolved. Both target From clauses remain Unknown, as does a prefix-length assertion. Actual `swapInt16` is inlined with its copied contracts omitted; original library string specifications remain in use.

The general contract requires an initialized valid C string, writable address and source/output separation. Existing output initialization is not required. Native validation covers **426,001 parser calls and 65,536 standalone swap calls**, with ASan/UBSan, original production bodies and an independent component grammar oracle. It checks pure-hextet parsing, every compression position/length, malformed inputs, byte mutations, input preservation, complete initialized output frames and unwritten successful output. Of these, 262,144 source/output alias calls lie outside the formal separation contract and are GCC representation diagnostics.

Four strict caller checks, two rejected false postconditions, a negative loop variant (8/10, with two outer-loop obligations rejected), 31 policy tests and 15 feature tests complete this investigation. Frozen input hashes are stable. The successful false byte-preservation proof is explicitly a **failed model trust control**. Existing unsupported alignment checks remain outside the certificate scope.

[Evidence](ipv6-string-parse-results.json), [registry patch](ipv6-string-parse-registry.patch), [first candidate](ipv6-string-parse-general-first.patch), [refined candidate](ipv6-string-parse-general-second.patch). Raw evidence is under `out-ipv6-string-parse-next`; the ordinary final retry is under `out-ipv6-string-parse-final`.

~~~sh
python3 proof/frama-c/codebase/verify_ipv6_string_parse.py --run proof/frama-c/codebase/out-ipv6-string-parse-baseline --out FRESH_GENERAL
python3 proof/frama-c/codebase/verify_ipv6_string_parse_native.py --run proof/frama-c/codebase/out-ipv6-string-parse-baseline --out FRESH_NATIVE
python3 proof/frama-c/codebase/verify_ipv6_union_control.py --run proof/frama-c/codebase/out-ipv6-string-parse-baseline --candidate proof/frama-c/codebase/out-ipv6-string-parse-next/general-first --out FRESH_UNION
~~~
