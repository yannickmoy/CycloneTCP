# Eva loses parameter-entry equality after `-inline-calls`

## Versions and platform

Frama-C 33.0 Arsenic and 34.0 Selenium, Linux x86_64. Complete commands, version,
source hash, normalized AST and property CSVs are in the evidence directories.

## Reproduction

Run `reproduce.py` with the selected Frama-C executable. It compares the same
attached `repro.c` with and without `-inline-calls identity`.

Expected: `entry_value` is Valid in the reached function/body in both runs.
Observed: ordinary Eva call Valid; inlined assertion Unknown. The original unused
function's Dead property is distinct from the reached inlined assertion.

The transformed code introduces a local `x = 5` and retains `\at(x,Pre)` in the
inlined assertion. Does `Pre` need a call-entry label or saved parameter value for
Eva? Independent WP/Qed can prove this particular reduced assertion in both forms;
this report does not claim WP unsoundness or a general failure of `\at`.

## Impact and workaround

In a packet-buffer caller, inlining a buffer accessor introduces unresolved
`offset <= \at(offset,Pre)` loop goals. Keeping the accessor modular while
analyzing its real body in Eva avoids those imported caller goals. Callee proof and
reachability still need checking; changing the invariant to LoopEntry did not fix
our separate Eva loop control.

Prepared following the official bug-reporting guidelines. Local draft only.
