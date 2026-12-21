# GUI commands for the eight recorded unproved IPv4/IPv6 functions

See [the current unresolved index](GUI_UNRESOLVED_IP.md) for the remaining
reviewed target and the complete 201-function unresolved list with GUI commands.

For current proof outcomes and GUI commands after the intermediate assertions,
see [the latest replay](REPLAY_ASSERTIONS.md). The eight-entry list below is historical.

These are the eight functions with status `unproved` in the historical
[codebase coverage](COVERAGE.md). `ipv4CompPrefix` was subsequently fixed and now
passes; it remains in this list to account for all eight original entries.
The two `wall_timeout` targets are a separate category and are not part of this list.

Validation of these commands reran all eight targets: **two proved, six unproved**.
Besides the fixed prefix comparison, `ipv4MapMulticastAddrToMac` passes this replay
with unchanged source, contracts and profile. Solver outcomes can vary between
runs; the original coverage records remain historical and are not overwritten.

Run all commands from the **CycloneTCP directory**. The GUI opens current sources
with the recorded proof settings; it does not restore the old signed-shift bug.

## Prepare the eight attempts

This regenerates the local configurations, Why3 configuration and saved commands
with the original codebase-run budgets. It also reruns the selected proofs:

```sh
python3 proof/frama-c/codebase/verify_codebase.py \
  --dirs ipv4 ipv6 \
  --functions ipv4CompPrefix ipv4MapMulticastAddrToMac \
    ipv6GetAnycastAddr ipv6GetDnsServer ipv6GetCommonPrefixLength \
    ipv6GenerateLinkLocalAddr ndpGetOption ndpCheckOptions \
  --out proof/frama-c/codebase/out-inspect-ip8 \
  --jobs 3 --wall-timeout 45 --timeout 5 --diagnostic-wall-timeout 15
```

Exit **1** is expected because unresolved targets remain. Run the GUI commands
below separately afterward; do not connect them to preparation with `&&`.
Output directories are ignored by Git, so repeat preparation after a fresh checkout
or after moving the repository. Existing historical proof outputs are preserved.

## Open one function at a time

### ipv4CompPrefix — fixed; all 14 goals now pass

The old run had signed-shift/overflow failures. The unsigned-literal fix removes
them without restricting the prefix-length input.

```sh
python3 proof/frama-c/gui.py \
  proof/frama-c/codebase/out-inspect-ip8/ipv4__ipv4_misc.c/ipv4CompPrefix/command.txt
```

### ipv4MapMulticastAddrToMac — historical initialization obligation; now passes

The original unresolved goal was
`bytes_ipv4MapMulticastAddrToMac_assert_rte_initialization_2`.
The fresh replay discharges all 31 goals, including 21 runtime-safety subgoals,
with no blocking warnings. The command still lets you inspect that obligation.

```sh
python3 proof/frama-c/gui.py \
  proof/frama-c/codebase/out-inspect-ip8/ipv4__ipv4_multicast.c/ipv4MapMulticastAddrToMac/command.txt
```

### ipv6GetAnycastAddr — additional memory-model hypotheses

All 20 goals pass, but the strict acceptance gate rejects the additional
`Memory model hypotheses` diagnostic. Inspect the messages as well as the goals.

```sh
python3 proof/frama-c/gui.py \
  proof/frama-c/codebase/out-inspect-ip8/ipv6__ipv6.c/ipv6GetAnycastAddr/command.txt
```

### ipv6GetDnsServer — additional memory-model hypotheses

All 20 goals pass, but the same memory-model diagnostic prevents acceptance.

```sh
python3 proof/frama-c/gui.py \
  proof/frama-c/codebase/out-inspect-ip8/ipv6__ipv6.c/ipv6GetDnsServer/command.txt
```

### ipv6GetCommonPrefixLength — signed-overflow obligation

Inspect `bytes_ipv6GetCommonPrefixLength_assert_rte_signed_overflow_part1`.
An unresolved obligation alone does not establish a source defect.

```sh
python3 proof/frama-c/gui.py \
  proof/frama-c/codebase/out-inspect-ip8/ipv6__ipv6_misc.c/ipv6GetCommonPrefixLength/command.txt
```

### ipv6GenerateLinkLocalAddr — initialization obligations

The original unresolved goals were
`bytes_ipv6GenerateLinkLocalAddr_assert_rte_initialization_2`, `_3` and `_4`.
The fresh replay resolves `_2`; `_3` and `_4` remain unresolved.

```sh
python3 proof/frama-c/gui.py \
  proof/frama-c/codebase/out-inspect-ip8/ipv6__ipv6_misc.c/ipv6GenerateLinkLocalAddr/command.txt
```

### ndpGetOption — initialization obligation

Inspect `bytes_ndpGetOption_assert_rte_initialization_4`.

```sh
python3 proof/frama-c/gui.py \
  proof/frama-c/codebase/out-inspect-ip8/ipv6__ndp_misc.c/ndpGetOption/command.txt
```

### ndpCheckOptions — initialization obligation

Inspect `bytes_ndpCheckOptions_assert_rte_initialization_4`.

```sh
python3 proof/frama-c/gui.py \
  proof/frama-c/codebase/out-inspect-ip8/ipv6__ndp_misc.c/ndpCheckOptions/command.txt
```

Each GUI invocation keeps the saved function selection, feature profile, machine
model, sources, inlining, memory model, strategies, RTE options and solver timeout.
Reports and sessions go to a fresh `proof/frama-c/out-gui-*` directory. Add `--print`
to any command to inspect its launch arguments without opening a window. The
interactive GUI has no outer batch wall-clock limit, so additional interactive
proof attempts may yield different results. See [GUI.md](../GUI.md) for details.
