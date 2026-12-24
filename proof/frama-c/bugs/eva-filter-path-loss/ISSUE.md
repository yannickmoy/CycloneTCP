# Eva equality domain loses all returning paths in a bounded first-free-slot loop

## Summary

With Frama-C 33.0 (Arsenic), Eva using `cvalue,equality` reports both `insert`
and `main` as `NON TERMINATING FUNCTION` for the attached small, terminating C
program. The final diagnostic is unreachable. The same source with `cvalue`
reaches the diagnostic and computes `reached = 1`, which agrees with both
concrete possible executions.

This seems to be a potentially unsound feasible-path loss associated with the
equality domain, rather than a false alarm/imprecise result. I have not identified
the internal implementation cause. No ACSL assumptions or contracts are present.

## Environment

- Frama-C: `33.0 (Arsenic)`; Eva shipped with that installation.
- Platform: Linux x86_64, Ubuntu 22.04.5 LTS.
- Machine model explicitly selected: `x86_64`.
- Native witness: GCC 11.4.0 (`cc`).
- No WP, external provers, external project headers, plugins or adapted libc models
  are required. No claim has been made about other Frama-C releases or platforms.
- Full tool outputs and capture hashes: `evidence/environment.json`.

## Steps to reproduce

Put the attached `repro.c` in the current directory and run:

```sh
frama-c repro.c -machdep x86_64 -main main -no-lib-entry \
  -eva -eva-precision 4 -eva-domains cvalue,equality
```

The C program has two zero-initialized tables, each with two slots. A volatile
unsigned integer is read once and masked with `1U`, selecting either table.
`insert` walks its two slots and remembers the first unused slot, then sets
`reached = 1`. The final `Frama_C_show_each_reached` is an Eva diagnostic builtin.
There are no function-contract assumptions defining a nondeterministic helper.

## Actual result

The full output in `evidence/cvalue,equality.log` includes:

```text
[eva:final-states] Values at end of function insert:
  NON TERMINATING FUNCTION
[eva:final-states] Values at end of function main:
  NON TERMINATING FUNCTION
```

No `Frama_C_show_each_reached` value is printed. Eva reports 12/20 statements
reached, no errors/warnings and zero alarms. The log confirms that precision 4
keeps the explicitly selected domains (`@default,cvalue,equality`).

## Expected result and concrete witness

Every execution reaches the final diagnostic with `reached = 1`. Both tables
start with `used = 0` in every slot. On the first iteration, `first` is null, so
it is assigned `&table->slots[0]`. It stays non-null; after two iterations the
insertion branch executes. All array indices are in bounds, both pointers refer
to live global objects, and the loop terminates without arithmetic overflow.

The attached `witness.c` includes the exact reproducer with only its entry point
renamed, implements the diagnostic function, resets the input state, and runs
both possible choices. Run:

```sh
cc -std=c11 -O0 -Wall -Wextra -pedantic witness.c -o witness
./witness
```

Output (exit status 0):

```text
choice=0 reached=1
choice=1 reached=1
```

## Controls and workaround

Changing only `-eva-domains` to `cvalue`, `cvalue,gauges`, or
`cvalue,symbolic-locations` produces `Frama_C_show_each_reached: {1}`.
The bundled `split_entry.c` uses separate calls with `&tables[0]` and `&tables[1]`
in the two branches of the choice; it preserves both possible input tables and
also produces `{1}` with `cvalue,equality`.

This was reduced from a larger first-free-entry search where some returning
paths disappeared while others remained. The attached reduction requires no
project files. It retains a two-iteration loop for clarity; it is not claimed to
be the absolute smallest example.

## Attachments

- `repro.c`: header-free reproducer.
- `reproduce.sh`: all analysis controls and native witness in one command.
- `witness.c`: concrete executions sharing the reproducer code.
- `split_entry.c`: separate-call-site control/workaround.
- `evidence/`: complete domain-comparison logs, witness output, environment and
  hashes. Each analysis uses the same precision and machine-model options.
