# Modbus role parser: final side investigation

Integrated the configurable timeout options in `verify_modbus_role_parse_masks.py`; defaults remain 5 seconds per prover and 180 seconds per command. Generator and helper contracts match the captured candidate. Syntax and CLI-help checks passed. Production C/H annotations remain unapplied.

Validated existing 30-second Bytes results: independent **78/82**, Eva then WP **7/8**. Both runs retained all 14,657 input hashes. The `role_copy_contents` assertion proves with CVC5; the final copied-content postcondition remains open. The caller retains its short-form ASN.1 domain, modular callee contract, and `indirect:tag`. Historical callee proof is still 241/242 Typed. No acceptance or certification is granted.

Goal identifiers differ between contexts: `copied_ensures` is NUL termination at header line 67 in independent WP, but byte equality at line 69 in combined WP (independent `copied_ensures_3`). Compare formulas and source locations.

Full handoff: /home/moy/framac_modbus_role_handoff_20261229/HANDOFF.md

Preferred GUI replay:

```sh
python3 proof/frama-c/gui.py /home/moy/framac_modbus_role_handoff_20261229/runs/combined/command.txt
```

New complete driver runs can select `--wp-timeout 30 --wall-timeout 600`. Existing handoff evidence was verified during integration; the new driver was not used to rerun the solver schedules. Historical native regressions and both separate bug reproducers remain qualified as described in the handoff.
