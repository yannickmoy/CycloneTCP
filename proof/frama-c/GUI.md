# Investigate a proof attempt in frama-c-gui

The runners now include [CVC5](CVC5.md). Regenerate a saved command with an updated
runner to include it; old saved commands retain their original prover selection.

For all eight functions marked `unproved` in the IPv4/IPv6 coverage, use the
[preparation command and eight GUI commands](codebase/GUI_UNPROVED.md).
That list includes `ipv4CompPrefix`, which has since been fixed and proved.

Run the following from the CycloneTCP directory to inspect `ipv4CompPrefix`
using the settings from its recorded proof:

```sh
python3 proof/frama-c/gui.py \
  proof/frama-c/codebase/out-prefix-fixed-proof/ipv4__ipv4_misc.c/ipv4CompPrefix/command.txt
```

The command file and generated configuration must exist locally. If needed,
create them using the [prefix proof replay command](codebase/PREFIX_FIX.md).
Proof output directories are not included in exported patches; regenerate them
after applying a patch or moving the checkout.

To investigate another function, pass its saved command file. For example,
prepare a fresh attempt of the unresolved NDP option parser:

```sh
python3 proof/frama-c/codebase/verify_codebase.py \
  --dirs ipv6 --functions ndpGetOption \
  --out proof/frama-c/codebase/out-inspect-ndp --jobs 1
```

An unresolved attempt returns 1; its saved command is still usable. Then run:

```sh
python3 proof/frama-c/gui.py \
  proof/frama-c/codebase/out-inspect-ndp/ipv6__ndp_misc.c/ndpGetOption/command.txt
```

The launcher also accepts core `out/FUNCTION/command.txt` and HTTP/TCP
`out/FUNCTION.command.txt` files, including Eva attempts. Select an existing
attempt from the appropriate runner to retain that runner's feature profile.
Within the GUI, select the function and inspect its annotations, messages and
WP goals (or Eva results). A saved translation-unit batch command retains the
whole batch selection.

The launcher runs Frama-C 33's GUI with the same backend found on the proof
runner's PATH. It preserves the machine model, preprocessor arguments, sources,
inlined callees, WP memory model, strategies, RTE options, function selection,
Why3 configuration and prover timeouts exactly as recorded. It uses the repository
as the working directory. Fresh GUI settings avoid inheriting another GUI session's
analysis configuration. The batch runner's outer wall-clock and process address-space
limits are not imposed on the interactive session.

Each invocation creates a separate `proof/frama-c/out-gui-*` directory for reports,
sessions, GUI settings and `launch.json`. Existing proof reports are not overwritten.
Use `--out NEW_DIRECTORY` to choose a new output directory, or add `--print` to
prepare and print the exact launch command without opening a window. A graphical
desktop and the installed `frama-c-gui` are required to open the GUI.

This opens the **current working-tree sources** using the saved settings; it does
not restore historical source bytes or certify changes made during investigation.
Use the proof runner again to obtain an accepted, source-bound result.

Launcher tests:

```sh
python3 -m unittest discover -s proof/frama-c -p test_gui.py
```
