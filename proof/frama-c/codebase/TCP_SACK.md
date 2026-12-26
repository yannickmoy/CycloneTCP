# TCP SACK block update

`tcpUpdateSackBlocks` remains unproved generally: the strongest diagnostic closes **81/93** independent goals, with copy initialization, frames and structure/byte modeling obligations open. Production sources and library models are unchanged.

A useful **no-copy scope closes92/92 independent goals**, including62 generated runtime checks: no current block overlaps the incoming interval, and its left edge does not require insertion. The loop can execute over a nonempty list. Two checked false assertions exclude merging and insertion while retaining both original `memmove` calls. Exact32-bit signed comparisons, full-width values, field-only read requirements and aliases are preserved. Right block fields are required only when the first overlap comparison passes; an empty list permits a null right edge and unwritten block storage. The function performs no writes and terminates in this scope.

The Typed backend still warns about structure/byte casts in the excluded copies. Those warnings do not establish active-copy correctness. The unchanged `memmove` contract lacks explicit initialization propagation, and a Region experiment aborts in string logic. The earlier baseline is77/88; the refined general candidate reaches80/93, or81/93 with initialization filtering disabled. Its combined run reaches27/29.

The scoped mixed caller passes22/22 WP goals and all39 call preconditions, but its raw report is84Valid,47Dead,3InvalidOrUnreachable and3Partial. Affine full-width relationships are lost in Eva; the extra invalid-or-unreachable entries correspond to independently excluded paths. Four supplemental caller partitions span all32-bit right-edge values and each pass18/18 WP goals. They preserve count1..4, full-width next-sequence fields, an edge aliasing that field, and unwritten right block fields. Their raw partial/unreachable statuses remain in the evidence; this is composed proof evidence, not an all-Valid Eva report. The empty-only scope separately passes90/90 independent and11/11 caller goals.

Guarded validity and initialization predicates were split into separate clauses after WP filtering discarded a combined premise. This preserves the same logical requirements. Initial parse-order failures and earlier91/92 and21/22 results remain archived. Companion library-entry runs recompute Eva with broader globals; original complete-application Eva exports remain separate.

**2,293,765 ASan/UBSan calls** pass using the original function and native libc. They cover all counts, full-width patterns, seven alias modes, readonly/partial inputs and complete object/edge comparisons. The scalar-copy oracle shares the branch structure; it is not an independent TCP conformance specification. A concrete insertion changes the shifted block, and WP rejects both the corresponding false frame claim and a false scoped postcondition.

Eleven strict native caller checks and31 policy/15 feature tests pass. [Evidence](tcp-sack-results.json) includes raw attempts, hashes, tools, annotation counts and explicit limits. The [candidate/replay patch](tcp-sack-proof.patch) is scoped and is not installed as a general contract.

Replay from `CycloneTCP` with fresh output directories:

~~~sh
python3 proof/frama-c/codebase/verify_tcp_sack.py --run proof/frama-c/codebase/out-net-mac-third --scope general --out FRESH_GENERAL
python3 proof/frama-c/codebase/verify_tcp_sack.py --run proof/frama-c/codebase/out-net-mac-third --scope no-copy --out FRESH_NO_COPY
python3 proof/frama-c/codebase/verify_tcp_sack_context.py --proof-run FRESH_NO_COPY --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_tcp_sack_native.py --run proof/frama-c/codebase/out-net-mac-third --out FRESH_NATIVE
~~~
