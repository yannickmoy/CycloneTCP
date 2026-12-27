# Ancillary next-header traversal

`socketCmsgNextHdr` remains **unreviewed**, with a confirmed alignment problem on the configured x86_64 ABI. `CMSG_ALIGN` rounds to four bytes, but `CMSGHDR` requires eight-byte alignment. A17-byte current header in a64-byte buffer produces a next pointer at offset20. All12candidate preconditions validate in the dedicated Eva replay, which flags the return cast's alignment. A native replay observes offset20; UBSan then flags the **harness dereference** of that pointer. Production code is unchanged.

The general candidate passes36/39 independent goals, including19/20scheduled runtime checks. The remaining goals concern a pointer value and two traversal postconditions. **WP explicitly skips alignment guards**, so its scheduled counts cannot certify this defect away. Signed-byte/unsigned-byte/structure conversion warnings also remain. This candidate is rejected as a complete safety contract.

The **rejected-input scope** passes35/35 independent goals: null arguments, current header shorter than16bytes, or current length greater than advertised control length. It returnsNULL without writes. Preconditions follow actual reads, so short headers need no initialized message fields, and excessive lengths need no initialized control pointer. A checked assertion proves traversal unreachable while retaining the original code. Its full caller passes4/4 with58Valid,17Dead and one deliberate false property;25call preconditions and three dependency clauses validate.

An aligned general caller passes6/6 with146Valid properties,84call preconditions and four dependency clauses valid, plus one deliberate false assertion. It does not cover the failing17-byte case. The failing alignment replay stops before its caller assertion, which remainsDead.

**851,969 native calls** complete successfully:655361bounded/guarded/read-only/partial calls and196608malformed-metadata diagnostics. For lengthsSIZE_MAX throughSIZE_MAX-2 with advertisedSIZE_MAX, alignment arithmetic wraps to zero and the function returns the current header. These cases are outside the well-formed general candidate and show that the length guards alone do not guarantee progress; no huge allocation or invalid next-header dereference is used. A separate Eva replay validates self-return and rejects a progress assertion.

Five strict callers, two rejected false postconditions, preprocessing/body audits and31policy/15feature tests pass. No executable fix, installed-model change or production annotation adoption was made.

[Evidence](cmsg-next-results.json); [rejected-input candidate](cmsg-next-rejected-proof.patch); [general candidate, incomplete and alignment-unsafe](cmsg-next-general-proof.patch).

Replay from CycloneTCP using fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_cmsg_next.py --run proof/frama-c/codebase/out-cmsg-next-baseline --mode rejected --out FRESH_REJECTED
python3 proof/frama-c/codebase/verify_cmsg_next.py --run proof/frama-c/codebase/out-cmsg-next-baseline --mode general --out FRESH_GENERAL
python3 proof/frama-c/codebase/verify_cmsg_next_native.py --run proof/frama-c/codebase/out-cmsg-next-baseline --out FRESH_NATIVE
~~~

The native driver expects the separate alignment subprocess to fail at the harness dereference. Dedicated Eva diagnostic generators and commands are archived under out-cmsg-next-next.
