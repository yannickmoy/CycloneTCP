# Explicit separation preconditions for the two IPv6 getters

Both `ipv6GetAnycastAddr` and `ipv6GetDnsServer` now have accepted independent WP
proofs: **20 obligations each**, including **14 RTE subgoals each**. There are no
blocking memory-model warnings. Eva ran before the fresh WP processes; these are
full-contract results, not certificates restricted to Eva's generated entry state.

[The result record](ipv6-getter-preconditions-results.json) preserves input hashes,
profiles, tools and report hashes. [The patch](ipv6-getter-preconditions.patch)
contains the production annotations and the two target settings. Executable C is
unchanged; native preprocessing still matches the authorized baseline.

## Preconditions and model setting

Each existing no-RTOS contract now includes the three explicit requirements:

```c
requires unspecified_output_block:
   \separated(addr + (..), &IPV6_UNSPECIFIED_ADDR);
requires unspecified_interface_block:
   \separated(interface + (..), &IPV6_UNSPECIFIED_ADDR);
requires unspecified_output:
   \separated(addr, &IPV6_UNSPECIFIED_ADDR);
```

The unbounded ranges are deliberately the exact hypotheses previously printed
by WP. These are additional caller obligations, not properties established by
assuming them inside the getter. This remains a conditional proof under the
function contract and the documented no-RTOS configuration.

Adding the requirements alone proved all 20 anycast goals but did not remove WP's
`Memory model hypotheses` warning. Enabling `-wp-check-memory-model` also left that
warning in the diagnostic experiment. Neither result was accepted by suppressing
or exempting the warning.

The successful configuration retains `Bytes` and adds:

```text
-wp-alias-vars IPV6_UNSPECIFIED_ADDR
```

This models the constant in potentially aliased memory, removing the implicit
isolation assumptions that caused the warning. The explicit source preconditions
remain in force. The runner already supports `alias_vars` in the target manifest;
no acceptance logic or warning filter was changed, and warnings remain enabled.

## Null-call checks

The proof-only [caller](ipv6_getter_null_calls.c) checks four calls: each getter
with a null interface and either a null output or a writable local output. All
**44 call-precondition/frame obligations pass**. The caller assumes the same
initialization of `IPV6_UNSPECIFIED_ADDR` required by the getter contracts.

This confirms that those null-interface cases are not excluded by the added
separation requirements. It does not prove all downstream callers or add another
production function to the proof count. It also makes no claim about return
values beyond the existing getter contracts.

## Replay

Run from the CycloneTCP root with the documented dependencies and Frama-C 33:

```sh
python3 proof/frama-c/codebase/verify_codebase.py --dirs ipv6 \
  --functions ipv6GetAnycastAddr ipv6GetDnsServer --individual \
  --string-model local-no-non-escaping --eva-before-wp \
  --jobs 1 --prover-jobs 1 --timeout 5 --wall-timeout 90 \
  --eva-timeout 10 --context-wp-timeout 15 \
  --out proof/frama-c/codebase/out-ipv6-getter-preconditions-replay
```

Use a new output directory. Both selected functions must pass for exit 0. The
recorded portfolio is Qed/TIP, Alt-Ergo 2.4.3, Z3 4.13.3 and CVC5 1.2.1, with
Why3 1.8.2 and GCC 14.2.0. The usual library-model and unsupported-RTE limitations
remain unchanged. Existing broader proof records retain their historical hashes.

After replay, open either independent proof:

```sh
python3 proof/frama-c/gui.py \
  proof/frama-c/codebase/out-ipv6-getter-preconditions-replay/ipv6__ipv6.c/ipv6GetAnycastAddr/command.txt
```

```sh
python3 proof/frama-c/gui.py \
  proof/frama-c/codebase/out-ipv6-getter-preconditions-replay/ipv6__ipv6.c/ipv6GetDnsServer/command.txt
```

For the already completed local run, use `out-ipv6-getter-preconditions` instead
of `out-ipv6-getter-preconditions-replay`.

To regenerate the supplementary caller proof after the replay above:

```sh
python3 - <<'PY'
import os, shlex, subprocess
from pathlib import Path
base = Path('proof/frama-c/codebase/out-ipv6-getter-preconditions-replay')
out = Path('proof/frama-c/codebase/out-ipv6-getter-null-replay').resolve()
out.mkdir(exist_ok=False)
cmd = shlex.split((base/'ipv6__ipv6.c/ipv6GetAnycastAddr/command.txt').read_text())
i = cmd.index('-inline-calls')
del cmd[i:i+2]
cmd.remove('-inline-stmt-contracts')
i = cmd.index('-then')
cmd[i:i] = ['proof/frama-c/codebase/ipv6_getter_null_calls.c']
for option, value in [('-wp-fct', 'proofIpv6GetterNullCalls'),
                      ('-rte-initialized', 'proofIpv6GetterNullCalls'),
                      ('-wp-report-json', str(out/'report.json')),
                      ('-wp-session', str(out/'session'))]:
    cmd[cmd.index(option)+1] = value
(out/'command.txt').write_text(shlex.join(cmd)+'\n')
env = os.environ.copy()
env['PATH'] = os.pathsep.join((str(Path.cwd().parent/'.proof-tools/bin'),
                             str(Path.home()/'.opam/default/bin'), env['PATH']))
with (out/'proof.log').open('w') as stream:
    subprocess.run(cmd, env=env, stdout=stream, stderr=subprocess.STDOUT, check=True)
PY
```

Inspect the caller report for all 44 obligations, including the actual getter
preconditions; Frama-C process exit 0 alone is not a proof certificate. Its saved
`command.txt` also works with the GUI launcher. Raw sessions and outputs are ignored
by Git.

With these two successes, **81 of 82 reviewed IP targets** have recorded accepted
proofs; only `ipv6SetPrefix` remains unresolved in that reviewed set. Across the
282-function IP inventory, **201 functions** still lack accepted proofs. See the
[updated unresolved GUI index](GUI_UNRESOLVED_IP.md).
