# Region attempt: ipv4DropMulticastAddr

A [standalone bug-report package](../bugs/region-string-header/README.md) now
contains the minimized string-header case, fresh comparison logs and an issue draft.

**Result: unresolved, WP tool error before goal generation.** No new independent
or Eva+WP success is counted. No production C or ACSL was changed in this attempt.
Only this target was configured to use Region; the global default is unchanged.

The trial used Frama-C 33.0 (Arsenic), x86_64, the existing feature-enabled IPv4
profile, the existing local string model without `non_escaping`, Eva before WP,
and the Alt-Ergo/Z3/CVC5 portfolio. Ethernet, virtual interfaces, VLAN, VMAN,
port tagging, timestamps and LLC remain enabled. The normal runner completed
native compilation, unchanged-executable-baseline checks and input-integrity
checks. The target's `MacAddr` contains overlapping byte and word arrays.

## Findings

Both independent WP and WP loaded after Eva fail with:

```text
FRAMAC_SHARE/libc/__fc_string_axiomatic.h:62: User Error:
Attempt to load int without region (l:((shift_sint8 s_0 k_0)))
```

The diagnostic points to `reads s[0..];` on the logical `strlen` declaration,
not the following `strlen_pos_or_null` axiom or a target runtime-error obligation.
There is no WP schedule or completed goal report. The disappearance of the earlier
Typed union warning therefore does not establish a sound, completed proof.

Four diagnostic retries also fail at the same location: `-region-logic`,
`Region+raw`, `-wp-pruning`, and `-region-logic -wp-pruning`. No library axiom was
removed to bypass the error. A minimal independent reproducer confirms that
adding the **standard, unmodified** `<string.h>` is sufficient to trigger this
class of error (at line 35, the bounded `reads s[0..n - 1];` clause of the logical
`memchr` declaration, in that smaller example). Thus an unbounded range alone
does not explain the failure.

Eva completes with three target properties Valid, but that is not a certificate:
`nicGetPhysicalInterface` is analyzed using a specification missing a return
dependency; `ethDropMacAddr` has generated write effects; Eva also reports an
invalid destination in those effects on the physical-interface call. The actual
NIC traversal and Ethernet/driver bodies are absent from this modular attempt.
These obligations remain even if the Region tool error is resolved.

Further contract work must address those callees and MAC initialization. In
particular, `ipv4MapMulticastAddrToMac` only fills its output on a valid multicast
address, whereas this caller ignores its error result. This trial does not prove
the corresponding caller-domain requirement or establish a runtime defect.

## Follow-up: documented limitation and fallback

The [WP manual, section 3.9](https://www.frama-c.com/download/frama-c-wp-manual.pdf#page=61)
documents that accesses appearing only in ACSL are outside the region analysis
and suggests corresponding C/ghost accesses for field-access cases. This does
not establish a workaround for arbitrary pointer parameters in library logic
declarations. No specific public issue or fixed release for this exact error
was confirmed in the searches performed for this follow-up.

A separate diagnostic replacing Region with `Bytes+raw` successfully generates
five target goals: Qed closes three, with the initialization assertion and the
`ipv4MapMulticastAddrToMac` precondition remaining Unknown. This diagnostic uses
only Qed, without the SMT strategy; it does not claim that SMT cannot prove
those two goals. Missing target and callee effect/dependency specifications
remain. Neither the Region tool error nor a union-unsoundness warning appears.
This establishes a way past this specific tool error, not a complete proof.
The target subsequently switched to `Bytes+raw`; see the
[NIC/multicast follow-up](NIC_MULTICAST_CONTRACTS.md). The saved command below
retains the historical Region attempt.

The [Bytes documentation, section 3.8](https://www.frama-c.com/download/frama-c-wp-manual.pdf#page=60)
explains `+raw`: it avoids sending unaliased unions to the Hoare model, at the
cost of more expensive formulas. Bytes still has documented limitations,
including little-endian assumptions and abstract pointer/float representations.
The fallback diagnostic is in `out-ipv4-drop-bytes-raw-diagnostic/command.txt`.

## Replay

The current runner uses the later Bytes+raw configuration and refined contracts.
Use the [follow-up replay](NIC_MULTICAST_CONTRACTS.md#replay-and-gui) for current
sources. The saved Region state below describes the earlier source snapshot.

Open the saved Eva+WP attempt with Region:

```sh
python3 proof/frama-c/gui.py \
  proof/frama-c/codebase/out-ipv4-drop-region/ipv4__ipv4_multicast.c/ipv4DropMulticastAddr/eva/ipv4DropMulticastAddr/combined/command.txt
```

For independent WP, use the outer `ipv4DropMulticastAddr/command.txt` instead.
The commands reproduce the tool error; they do not represent successful proofs.
Regenerate Eva after editing source rather than reusing the old saved state.

The small [string-header reproducer](region_string_probe.c) needs no project
configuration or modified library model:

```sh
# Control: succeeds (two scheduled goals closed by Qed).
frama-c proof/frama-c/codebase/region_string_probe.c \
  -wp -wp-model Region -wp-fct regionProbe -wp-prover qed

# Adding the standard header triggers the Region error in Frama-C 33.
frama-c proof/frama-c/codebase/region_string_probe.c \
  -cpp-extra-args=-DINCLUDE_STRING_MODEL \
  -wp -wp-model Region -wp-fct regionProbe -wp-prover qed
```

Adding `-region-logic` to the second command still fails. This probe intentionally
checks a simple functional contract; it is not an RTE certificate for the target.

See the [source-bound result record](ipv4-drop-region-results.json). Raw logs,
saved Eva states and diagnostic variants are in ignored `out-ipv4-drop-region*`
directories. Cumulative proof totals are unchanged.
