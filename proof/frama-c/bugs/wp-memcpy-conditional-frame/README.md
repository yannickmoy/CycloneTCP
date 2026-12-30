# WP memcpy assertion with a conditional descriptor frame

This standalone reduction makes WP fail to translate the assertion after
`memcpy` to Why3. It uses only stock `<stddef.h>` and `<string.h>`; no CycloneTCP
header, custom libc model, Eva state, or extra axiom is needed.

The initializer has this write frame:

```c
assigns v[0 .. (src != \null ? 0 : -1)];
```

Replacing it with `assigns *v;` proves all scheduled goals. The frames are
equivalent under the initializer's requirements: `n > 0` and
`valid_read_or_empty((char *)src, n)` imply a non-null source. The initializer's
body and its contract are included in both proof runs.

| Case | Frama-C 33.0 | Frama-C 34.0 |
| --- | --- | --- |
| Conditional frame | 14/16; copied assertion and memcpy separation fail in Why3 translation | Same |
| Direct frame | 16/16 | 16/16 |
| Direct frame, deliberately false `memcmp != 0` assertion | 15/16; false assertion unproved | Same |
| Parser-shaped conditional frame (`context.c`) | 17/21; four Why3 translation failures | Same |
| Parser-shaped direct frame | 21/21 | 21/21 |

The failures are internal translation errors, not prover timeouts: 33.0 reports
`anomaly: Not_found`; 34.0 reports a type mismatch between a map and the `View`
structure. The process nevertheless returns exit status zero. Counts above are
ordinary JSON scheduled goals; the console also counts terminating/unreachable
summary properties.

## Replay

From this directory:

```sh
python3 reproduce.py --out out-reproduction
```

If needed, supply `--why3-config /path/to/why3.conf` or select one installed solver
with `--provers alt-ergo`. `--frama-c /path/to/frama-c` selects another version.
The timeout defaults to five seconds per prover. Use `--context` to include the
slightly larger parser-shaped example in `context.c`.

The shortest direct command, assuming Alt-Ergo is configured, is:

```sh
frama-c repro.c -machdep x86_64 -then -wp -wp-model Bytes \
  -wp-fct reproduce,init_view -wp-prover alt-ergo -wp-timeout 5 -wp-print
```

Add `-cpp-extra-args=-DDIRECT_FRAME` before `-then` for the successful control.

## Evidence and scope

`evidence-33/` and `evidence-34/` contain commands, complete reports, printed
obligations, tool versions, and before/after hashes of inputs and libc headers.
The script refuses to overwrite an existing output directory and checks report
completeness and unique goal identifiers. It does not interpret exit zero alone
as a proof. `native-audit.json` records that the three control variants compile
and have identical preprocessed native C.

These are functional WP checks. RTE coverage is not requested; the standard
missing-RTE warning is retained. The copied assertion is a same-state comparison
in every positive case; its memory labels are not changed by the control.

This was found while reducing a larger Modbus proof that times out. The reduced
example exposes a related conditional-frame translation failure, but it does
**not** establish that the internal error causes the original timeout. See
[reduction notes](REDUCTION.md) and the [draft developer report](ISSUE.md).
No upstream report has been submitted.
