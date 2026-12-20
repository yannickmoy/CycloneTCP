# Findings from the IPv4/IPv6 continuation

## Signed shifts in ipv4CompPrefix — fixed after the initial finding

The original mask expression was:

```c
mask = ((1 << length) - 1) << (32 - length);
```

The literal `1` has signed `int` type. With the verified 32-bit-int machine model,
ordinary prefix lengths 1 through 31 involve a signed left shift whose result
cannot be represented; `/31` also overflows at the first shift. GCC UBSan confirms
this for lengths 1, 16, 30 and 31 on the actual production translation unit.
The initial Frama-C run retained unresolved shift/overflow obligations. The contract
did not exclude these prefix lengths. The user subsequently authorized the fix;
all 14 obligations now pass in the [targeted replay](PREFIX_FIX.md).

Authorized change, **now applied to production**:

```c
mask = ((1U << length) - 1U) << (32 - length);
```

An isolated temporary candidate using this expression passes UBSan for lengths
0 through 33, including the zero/full-width/out-of-range branches. This is native
regression evidence, not a Frama-C certificate for the proposed change.

Run the maintained reproducer from CycloneTCP:

```sh
python3 proof/frama-c/codebase/reproduce_prefix.py
```

The updated reproducer checks the fixed production unit at lengths 0–33 and
`SIZE_MAX`, then reconstructs the old expression in a temporary copy to confirm
the original sanitizer failures. It does not modify production sources.

## Remaining proof obstacles

Missing callee specifications, loops requiring stronger invariants, byte/union
initialization reasoning, additional memory-model hypotheses, unsupported pointer
predicates and timeouts remain unresolved. Outside IPv4/IPv6, missing SDK/crypto
headers and incompatible host configurations also prevent analysis. A failed
proof attempt alone is not evidence of a source defect.

The independent review's configuration-guard and input-set integrity issues were
reproduced by regression tests and are addressed before final certification.

## Reviewed targets unresolved in the historical pre-fix run

In the pre-fix full run, 72 of 82 reviewed IPv4/IPv6 targets passed the acceptance
gates. The ten unresolved targets were listed below. `ipv4CompPrefix` has since
passed a targeted replay; the other nine were not rerun in this update:

| Function | Final obstacle |
|---|---|
| `ipv4CompPrefix` | Previously three signed-shift/overflow obligations; now fixed and proved in the targeted replay. |
| `ipv4MapMulticastAddrToMac` | Byte/union initialization obligation. |
| `ipv6CompPrefix` | Exceeded the 45-second per-target wall limit. |
| `ipv6GenerateLinkLocalAddr` | Initialization obligations in byte/union reasoning. |
| `ipv6GetCommonPrefixLength` | Signed-overflow obligation remains unresolved. |
| `ipv6GetAnycastAddr` | All 20 goals pass, but additional memory-model hypotheses prevent acceptance. |
| `ipv6GetDnsServer` | All 20 goals pass, but additional memory-model hypotheses prevent acceptance. |
| `ipv6SetPrefix` | Exceeded the 45-second per-target wall limit. |
| `ndpGetOption` | Buffer initialization obligation. |
| `ndpCheckOptions` | Buffer initialization obligation. |

The other 200 IPv4/IPv6 functions lack a reviewed target certificate and remain
unresolved. Their individual attempts have 158 blocked outcomes, 40 wall timeouts,
and two rejected reports (`ipv4SetHostAddr`: missing function/RTE coverage;
`ipv6ParseAhHeader`: missing or repeated WP schedule). These rejected reports also
have missing-frame diagnostics. None is promoted on the basis of process exit 0.
See [coverage.json](coverage.json) for every function and
[recorded-results.json](recorded-results.json) for diagnostics and report hashes.

The supplementary HTTP replay produced valid goals for all six utilities. The new
warning gate nevertheless rejects `httpEncodeHexString` for additional memory-model
hypotheses; its old proof status is not carried into the accepted combined count.
Five HTTP functions remain accepted under the stricter gate.
