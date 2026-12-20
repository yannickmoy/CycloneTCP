# Eva before WP: `ipv6CompPrefix`

The experiment succeeds **in Eva's generated entry context**. Eva proves both
`memcmp` `non_escaping` preconditions at `ipv6_misc.c:1283`. Loading its saved
project into WP leaves 21 goals: Qed proves 20 and Alt-Ergo proves the remaining
index bound. This is not a certificate for every input satisfying the existing
`ipv6CompPrefix` contract, and does not change the full-codebase proof counts.

No production source, production contract, library specification, or acceptance
gate was changed. The new C file is a proof-only harness.

## Replay

From CycloneTCP, with the existing pinned Common checkout and prover installation:

```sh
python3 proof/frama-c/codebase/eva_wp_prefix.py
```

The output directory must be new. For another run, add
`--out proof/frama-c/codebase/out-eva-wp-prefix-retry`.
The script generates the existing IPv4/IPv6 feature profile and a fresh Why3
configuration; it does not depend on earlier ignored proof outputs. Each analysis
process has a 90-second wall limit; WP has a 15-second per-goal limit.
The portfolio is Qed, Alt-Ergo, Z3 and CVC5. Z3/CVC5 were not needed for this run.
Saved projects did not restore the named `Memory` strategy in the exploratory
attempt, so this replay explicitly uses the SMT portfolio without that strategy.

Outputs under `out-eva-wp-prefix/`:

- `ordinary/eva-command.txt`, `eva.log`, `eva.csv`, `eva.sav`: generate RTE
  assertions first, then analyze the wrapper with Eva and save the project.
- `ordinary/wp-command.txt`, `wp.log`, `wp.json`, `combined.csv`, `combined.sav`:
  a separate Frama-C process loads the Eva project and runs WP. It does not
  regenerate RTE assertions or request re-proving already valid properties.
- `escaped/eva-command.txt`, `eva.log`, `eva.csv`, `eva.sav`: the negative control.
- `result.json`: checked call-site statuses, tool versions, source/Common hashes,
  artifact hashes, and an explicit `full_contract_certificate: false`.

Exit zero means the diagnostic's positive checks and negative control behaved as
expected, **not** that the existing function contract is universally proved.
Dead or unreachable properties are not counted as positive proofs. Output files
are ignored by Git; the script, harness, documentation and compact result record
can be staged normally.

## Recorded result

Frama-C 33.0 (Arsenic), x86_64; GCC 14.2.0; Why3 1.8.2;
Alt-Ergo 2.4.3; Z3 4.13.3; CVC5 1.2.1.
Production checkout HEAD: `eb259a87c6be1e322b7c7787e754de289e61d1f1`.
Common: `83ff49c7ae34bc1a55aaec05e77e764015a0ace9`.
See [eva-wp-prefix-results.json](eva-wp-prefix-results.json) for compact evidence.

| Target property | After Eva | After WP |
| --- | --- | --- |
| `memcmp`: `non_escaping(s1,n)` | Valid | Retained |
| `memcmp`: `non_escaping(s2,n)` | Valid | Retained |
| Four other `memcmp` preconditions | Valid | Retained |
| One `n < 16` assertion at line 1296 | Unknown | Valid, Alt-Ergo |
| Other 17 RTE assertions | Valid | Retained |
| Scheduled WP goals | — | 21/21 valid |

The entry is `evaPrefixEntry`, with `-lib-entry -eva-precision 4`.
`-eva-no-skip-stdlib-specs` checks library preconditions and
`-eva-no-remove-redundant-alarms` preserves RTE assertions for inspection.
A wrapper avoids the WP entry-point recursion rejection encountered when using
`ipv6CompPrefix` directly as the entry in the complete translation unit.

## Why the scope remains limited

Eva's generated pointed-to objects contain ordinary initialized numeric values.
Separate pointer arguments receive separate generated objects; this is not an
enumeration of all memory/provenance and aliasing states permitted by the function
contract. The wrapper's validity precondition is assumed at entry (Eva reports it
unknown before applying it). Its initialization requirement matches the existing
function requirement. Length remains unconstrained as a `size_t`.
The [Eva manual, entry contexts](https://www.frama-c.com/download/frama-c-eva-manual.pdf#page=56)
describes the generated context and its limits.

The negative control writes a local pointer into a union containing an `Ipv6Addr`,
ends that local's lifetime, then passes the live, initialized union storage to
`ipv6CompPrefix`. Eva validates both of the target function's current entry
preconditions, but diagnoses `memcmp`'s first `non_escaping` requirement as
**invalid**. Its CSV reports `Invalid or unreachable`; the accompanying Eva alarm
explicitly reports invalid at the reached call. The second buffer's requirement
is Valid. This distinguishes readable/initialized storage from storage with no
dangling pointer contents in Frama-C's model. It is not a claim that C necessarily
forbids every byte-level operation on such storage.

Consequently, a general proof needs justified calling-context information about
the origins of these bytes, or a separately reviewed contract/model decision.
The positive generated entry context alone cannot supply that justification.

## Remaining diagnostics

Eva cannot evaluate the logical `memcmp` postcondition and conservatively ignores
that postcondition. It still checks all six call preconditions. WP still warns
that `\dangling` is unsupported when translating hypotheses, and the printed
affected goals report `Ignored Hypothesis`. The two non-escaping obligations
themselves are not scheduled by WP because Eva already established their statuses
in this context. This demonstrates result sharing, not new WP support for
`\dangling`. The existing conservative warning gate remains unchanged.
WP also reports generated default termination/exit clauses for the bodyless
library function, as in the earlier library-based analyses.

## GUI inspection

After replay, open WP with the **saved Eva results**:

```sh
python3 proof/frama-c/gui.py \
  proof/frama-c/codebase/out-eva-wp-prefix/ordinary/wp-command.txt
```

Select `ipv6CompPrefix`; inspect the two `memcmp` preconditions and their Eva
provenance, then the WP goal for the bound at line 1296. The launcher preserves
`-load ordinary/eva.sav`, the Bytes memory model and prover settings, while
redirecting newly written reports/sessions/saves to a fresh GUI directory.
This command loads a snapshot; rerun the replay script after source changes.

To analyze the negative control interactively:

```sh
python3 proof/frama-c/gui.py \
  proof/frama-c/codebase/out-eva-wp-prefix/escaped/eva-command.txt
```

Add `--print` to either GUI command to prepare and inspect the launch without
opening a window. Neither command changes the recorded batch evidence.
