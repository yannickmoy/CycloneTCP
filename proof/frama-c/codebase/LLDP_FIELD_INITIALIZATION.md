# Why Eva selected only the LLDP error path

The later [completion pass](COMPLETION_PASS.md) adds the required separation
precondition and records an accepted context proof for the caller. The analysis
below explains the earlier failure and is retained as historical evidence.

The error behavior is activated when **either** argument is null:

```c
context == NULL || msgTxInterval == NULL
```

The output pointer is the address of a local variable, so it is non-null. The
first argument, `lldpMibBase.lldpAgentContext`, had nevertheless been reduced to
null before the call. Instrumenting the generated wrapper confirmed this.

## Root cause and correction

The contracts required `\initialized(context)` for a non-null context. This
covers the entire structure representation, including padding. Eva's generated
non-null LLDP object contains initialized fields but uninitialized padding.
Applying that requirement eliminates this object, leaving the null alternative.
The subsequent error-only behavior is therefore consistent with the reduced
state; it is not evidence that Eva confuses the two behavior conditions.

The [minimal reproducer](initialization_padding_probe.c), containing just a
`char` followed by an `unsigned`, exhibits the same reduction:

```sh
frama-c proof/frama-c/codebase/initialization_padding_probe.c \
  -machdep x86_64 -cpp-extra-args=-DPROBE_WHOLE_OBJECT \
  -main paddingProbeEntry -lib-entry -eva \
  -eva-context-depth 1 -eva-context-width 1

frama-c proof/frama-c/codebase/initialization_padding_probe.c \
  -machdep x86_64 -main paddingProbeEntry -lib-entry -eva \
  -eva-context-depth 1 -eva-context-width 1
```

The first prints `{0}` for the pointer; the second retains null and a synthetic
non-null object. The first requires whole-object initialization, while the
second requires only initialization of the `interval` field.

The LLDP getter declaration, definition, and MIB caller now require initialization
only of `context->msgTxInterval`, the field actually read. Pointer validity
requirements remain. Conditional annotations preserve the disabled-TX build,
where this field is absent. The disabled-TX getter translation unit parses.
The full MIB translation unit still fails later at an unchanged `mgmtAddrFilter`
field access in another function when TX is disabled. Production executable
tokens are unchanged. See the [patch](lldp-field-init.patch).

## Fresh results

Eva now reaches **all six caller statements**, with both `NO_ERROR` and
`ERROR_READ_FAILED` possible. It reports ten valid target properties and one
unknown initialization check on `msgTxInterval`; there are no dead target
properties. Explicit return splitting of the specification-only helper did not
close this remaining Eva check.

Independent WP improves from 15/18 to **17/18**. Its remaining goal is initialization
of the local return-code variable `error` at `if(!error)`—distinct from Eva's
unknown check on `msgTxInterval`. The helper retains its **25/25** independent proof.

WP loading the Eva state closes **7/7** goals, but emits these additional memory
model hypotheses (shown here without Frama-C's anonymous-union field spelling):

```c
\separated(&lldpMibBase, &value->integer)
\separated(value, &lldpMibBase)
```

The runner blocks acceptance because these hypotheses have not been established
as part of the proof. Thus this remains an unresolved combined proof, despite
the closed WP goals. The warning policy was not weakened, and no new success is
added to the cumulative counts. The [record](lldp-field-init-results.json) preserves
the source hashes, reproducer output, selected properties and remaining hypotheses.

## Replay and GUI

```sh
python3 proof/frama-c/codebase/verify_codebase.py \
  --all-codebase --individual \
  --selection-file proof/frama-c/codebase/lldp-field-init-selection.json \
  --out proof/frama-c/codebase/out-lldp-field-init \
  --jobs 2 --wall-timeout 120 --diagnostic-wall-timeout 120 --timeout 5 \
  --eva-timeout 30 --context-wp-timeout 30
```

The nonzero exit reports the incomplete caller proof. Open the updated Eva+WP
attempt, which loads the corrected saved Eva state:

```sh
python3 proof/frama-c/gui.py \
  proof/frama-c/codebase/out-lldp-field-init/mibs__lldp_mib_impl_config.c/lldpMibGetLldpMessageTxInterval/eva/lldpMibGetLldpMessageTxInterval/combined/command.txt
```

To inspect Eva alone, use the `command.txt` one directory above `combined`.
