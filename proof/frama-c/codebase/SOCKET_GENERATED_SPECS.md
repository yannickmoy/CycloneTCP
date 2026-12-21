# Default, body-refined contracts for `core/socket_misc.h`

All 11 declarations now carry contracts by default. The experimental macro and
its special executable-token-check exemption have been removed. The generated
write sets have been replaced with frames reviewed against the implementation,
including writes made by callees. Executable C and public function types are unchanged.

The contracts are partial where a complete effect or safety specification is not
available. They are not all established absence-of-runtime-errors proofs. The
[current evidence](socket-refined-contracts-results.json) separates full regression
proofs, selected frame checks and unresolved diagnostics.

## Effects by function

| Function | Current frame / limitation |
|---|---|
| `socketAllocate` | No bounded frame asserted: closing the oldest TCP connection can signal events and free nested buffers, beyond `*context`. No termination or no-exit guarantee is claimed yet. |
| `socketRegisterEvents` | In the no-RTOS port: `eventMask`, `userEvent`, `eventFlags`, the socket event and `*event`. Other OS ports retain an unspecified frame. |
| `socketUnregisterEvents` | In the no-RTOS port: only `socket->userEvent`. Other OS ports retain an unspecified frame. |
| `socketGetEvents` | In the no-RTOS port: `assigns \nothing`. Other ports may change locking/scheduler state. |
| `socketMulticastFilter` | `assigns \nothing`, despite its mutable `Socket *` parameter. |
| `socketCreateMulticastGroupEntry` | Only the multicast-group array, when enabled; no other socket fields. |
| `socketFindMulticastGroupEntry` | `assigns \nothing`, despite its mutable `Socket *` parameter. |
| `socketDeleteMulticastGroupEntry` | Only `group->addr`. |
| `socketAddMulticastSrcAddr` | Only the source count and source array, when enabled. |
| `socketRemoveMulticastSrcAddr` | Only the source count and source array, when enabled. |
| `socketFindMulticastSrcAddr` | `assigns \nothing`, despite its mutable group parameter. |

`socketRegisterEvents` really can write through the event argument: the protocol
update functions call `osSetEvent` on the registered event. Removing that location
would be incorrect. Conversely, the multicast search/filter functions only inspect
their inputs, including through `ipCompAddr`; their pointer types do not determine
their frames.

The existing event getter/unregister contracts were moved from the C file into
the header, retaining their preconditions and actual no-RTOS scope. This avoids
the previous declaration/definition merge conflicts. Feature and OS conditions
are inside the ACSL comments, so no opt-in macro is needed. Disabled multicast
branches have empty frames and no unnecessary pointer requirements.

The multicast contracts now state validity, initialization and count bounds needed
by the bodies. The source lookup's signed loop counter also bounds its count by
half the maximum `uint_t`, the corresponding unsigned type. Full `IpAddr` and
used-source initialization requirements are stronger than some path-specific
minimum requirements; callers must establish them. Local loop frames and variants
were added to the three read-only functions. No C loop or expression was changed.

## Validation and remaining work

The ordinary core runner, with Eva followed by independent WP, **reproves both
`socketGetEvents` and `socketUnregisterEvents`** after the move. These are existing
successes, not two additional functions in the cumulative count.

With the actual `ipCompAddr`, lock and no-RTOS mutex bodies inlined, the selected
write-frame/program-exit checks give:

| Function | Valid selected goals | Unknown selected goals |
|---|---:|---:|
| `socketUnregisterEvents` | 1 | 0 |
| `socketGetEvents` | 2 | 0 |
| `socketMulticastFilter` | 1,470 | 0 |
| `socketCreateMulticastGroupEntry` | 3 | 4 |
| `socketFindMulticastGroupEntry` | 115 | 0 |
| `socketDeleteMulticastGroupEntry` | 1 | 0 |
| `socketAddMulticastSrcAddr` | 9 | 0 |
| `socketRemoveMulticastSrcAddr` | 90 | 32 |
| `socketFindMulticastSrcAddr` | 115 | 0 |

These are **selected-property diagnostics**, not full RTE proofs. The Bytes model
splits effects into many obligations. Model hypotheses remain for deletion/removal
involving `IP_ADDR_UNSPECIFIED`; the create/remove loops still need adequate frames
and invariants. No full proof is inferred from a green selected-property count.
The allocator and event-registration bodies were not included in this nine-function
frame check; their transitive effects still require dedicated specification work.

The full nine-function Qed attempt reached its 60-second limit. A separate
60-second prover-portfolio attempt for `socketFindMulticastSrcAddr` also remained
incomplete; its log includes an unresolved initialization precondition from the
inlined comparison's `memcmp` call.

For `ipv6DeriveInterfaceState`, Qed now proves **314/361 goals**, leaving 47 Unknown.
The additional caller obligations include the lookup's real memory/initialization
requirements. This cannot be compared as a simple score improvement against the
old 308/349 result: the specification and obligation set have changed. The caller
still needs loop frames and effects/postconditions for `ipv6AddSrcAddr` and
`ipv6RemoveSrcAddr`, including the shrinking-loop termination argument.
Its 90-second portfolio retry also reached the wall limit without completing a report.

The diagnostic commands use `-generated-spec-custom assigns:safe` so that an absent
frame does not silently become a guessed pointer-parameter write set. Frama-C 33
cannot express `assigns \everything` in these contracts; an omitted frame represents
the remaining uncertainty. In ordinary proof runs, the warning about **neither code
nor explicit assigns** now blocks acceptance, just like a missing callee specification.
The existing policy of ignoring a “not yet implemented” warning alone is unchanged.

Native syntax and Frama-C parsing pass for `core/socket_misc.c` with multicast
sources enabled, sources disabled, and multicast groups disabled. The caller parses
in its documented feature-enabled IP profile. The approved executable-token check
passes, as do the 15 report-gate and six process-gate tests. An exploratory IP parse
with source filtering disabled still encounters its pre-existing entry contract's
references to disabled fields; that configuration is outside the documented IP profile.

## Replay and GUI

Recheck the existing full core proofs:

```sh
python3 proof/frama-c/core/verify_core.py \
  --functions socketGetEvents socketUnregisterEvents \
  --out proof/frama-c/core/out-socket-header-review \
  --jobs 1 --wall-timeout 60
```

The runner retains its full-core exit-status convention: it returns 1 for a proper
subset even when both selected functions are proved. Inspect the individual results.

Replay the refined-contract diagnostics using the recorded caller setup:

```sh
python3 proof/frama-c/codebase/socket_generated_specs.py \
  --command proof/frama-c/codebase/out-ip-wall-timeout-contracts-pass2/ipv6__ipv6_multicast.c/ipv6DeriveInterfaceState/command.txt \
  --out proof/frama-c/codebase/out-socket-refined-review \
  --wall-timeout 90
```

Use a new output directory. If the historical command directory is absent, first
produce a reference with the ordinary codebase runner, then pass its saved command:

```sh
python3 proof/frama-c/codebase/verify_codebase.py --dirs ipv6 \
  --functions ipv6DeriveInterfaceState --individual \
  --string-model local-no-non-escaping --eva-before-wp \
  --jobs 1 --wall-timeout 45 \
  --out proof/frama-c/codebase/out-socket-reference
```

That reference attempt remains unresolved. Its command is under
`ipv6__ipv6_multicast.c/ipv6DeriveInterfaceState/command.txt`. The diagnostic helper
preserves the selected includes, feature profile, library model and Why3 configuration;
it records its property selection and inlining explicitly. It never certifies a function.

Open the current caller or actual source lookup in the GUI:

```sh
python3 proof/frama-c/gui.py \
  proof/frama-c/codebase/out-socket-refined-contracts/caller-portfolio/command.txt
python3 proof/frama-c/gui.py \
  proof/frama-c/codebase/out-socket-refined-contracts/lookup-portfolio/command.txt
```

These are independent WP diagnostics. For the complete Qed caller report,
substitute `caller-qed`; for the selected frame checks, use `body-frames`. The GUI
retains per-prover settings but does not impose the diagnostic runner's outer wall
limit. Substitute your own replay output directory when appropriate.

## Earlier generated-default experiment

The [historical record](socket-generated-specs-results.json) retains the original
11 declaration-generated defaults and the comparisons of `frama-c`, `acsl` and
`safe` generation modes. Writing the defaults explicitly removed a warning but
left all 349 caller goal identifiers/verdicts unchanged (308 valid, 41 Unknown).
Those guarded defaults are superseded by the unconditional, body-refined contracts
above. Historical commands and hashes describe their original sources; the current
helper intentionally replays the refined contracts instead.
