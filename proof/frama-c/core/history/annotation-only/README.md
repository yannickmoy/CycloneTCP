> Historical annotation-only snapshot. This does not describe the corrected working tree. Replay it with the retained `cyclonetcp-http-core-frama-c.patch`; current documentation is in [the core README](../../README.md).

# Core runtime-safety verification — incomplete

This extends the earlier HTTP and six-function TCP work to a directory-wide
inventory and proof audit. The requested scope is **every core function in one
documented feature-enabled configuration**. It is not yet a proof of all core:
`socketSetIpv6DontFragOption` returns an uninitialized local on its normal IPv6
success path, and many other functions still lack the contracts needed for proof.
No executable production code has been changed. Proposed fixes are in
[FINDINGS.md](FINDINGS.md), with replayable negative examples.

There are 395 function definitions in 19 C files; all 20 core headers are also
inventoried. All 395 definitions are present in the selected compiled profile.
[inventory.json](inventory.json) lists source locations and conditional-directive
counts. [coverage.json](coverage.json) records every function, including failures;
[COVERAGE.md](COVERAGE.md) summarizes results by file. The 99 selected annotated
targets include the six TCP helpers from the previous batch. The remaining 296
receive a Qed-only audit, which is not counted as positive certification.

The recorded annotated batch accepts **98 of 99 functions**: 95 WP proofs
(2,889 obligations, including 1,793 RTE subgoals) and three Eva analyses
(155 target properties, including 125 RTE properties). The IPv6 setter is
the remaining annotated failure. Together with the audit-only functions,
**297 of 395 functions remain unresolved**.

## Replay

Use CycloneTCP `28b61194d167b9abc157fdcb62e0adb4c5b36db5` plus the combined patch,
and a clean sibling Common checkout at
`83ff49c7ae34bc1a55aaec05e77e764015a0ace9`. Tools used: Frama-C 33.0 (Arsenic),
Why3 1.8.2, Alt-Ergo 2.4.3, Z3 4.13.3, GCC 14.2.0 and Python 3.
The parent [README](../README.md) explains prover installation. The driver
looks on PATH and additionally in `../.proof-tools/bin` and `~/.opam/default/bin`;
it creates its own Why3 configuration without changing the user's configuration.

From the CycloneTCP directory:

```sh
python3 proof/frama-c/core/check_profile.py
python3 -m unittest discover -s proof/frama-c -p test_verify.py
python3 -m unittest discover -s proof/frama-c/tcp -p test_verify_tcp.py
python3 -m unittest discover -s proof/frama-c/core -p 'test_*.py'
python3 proof/frama-c/core/verify_core.py --out proof/frama-c/core/out-verified --jobs 3 --wall-timeout 120
```

**The last command returns 1 while the directory-wide proof is incomplete.**
Its summary still records proved and unresolved functions. Exit 0 is reserved
for all 395 functions having accepted proofs. `--functions NAME ...` selects
annotated targets; this subset also returns 1. `--common PATH`, `--timeout N`
(WP default prover seconds), and `--wall-timeout N` (per-function seconds) are
configurable. The supplied tactic strategies retain their explicit five-second
SMT allowances even if the WP default is increased.
No previous proof is reused. Do not edit proof inputs during a run: the driver
checks hashes before writing its summary and rejects changed inputs.

Audit every function, including those without contracts:

```sh
python3 proof/frama-c/core/verify_core.py --audit-all --out proof/frama-c/core/out-audit --jobs 3 --wall-timeout 25
```

This also returns 1. Audit `unproved`, `invalid_report`, `tool_error`, and
`wall_timeout` outcomes are unresolved proof work, not evidence of C defects.
`audit_discharged` is deliberately not accepted as a completed annotated proof.
Trivial functions with no generated RTE goals can be rejected by the conservative
gate; only the annotated `tcpInit` target has an explicit zero-RTE exception.

To reproduce the recorded 296-function audit without repeating the 99 annotated
targets, use the saved source inventory and target manifest:

```sh
python3 - <<'PYREPLAY'
import json, subprocess, sys
from pathlib import Path
p = Path('proof/frama-c/core')
targets = {t['name'] for t in json.loads((p / 'targets.json').read_text())}
functions = [f['name'] for f in json.loads((p / 'inventory.json').read_text())['functions']
             if f['name'] not in targets]
sys.exit(subprocess.call([sys.executable, str(p / 'verify_core.py'), '--audit-all',
                         '--out', str(p / 'out-audit-final'), '--jobs', '3',
                         '--wall-timeout', '25', '--functions', *functions]))
PYREPLAY
```

This recorded audit is bounded to 25 wall-clock seconds per function. Timeouts
and solver timing details can differ between machines; neither is a proof.
Report hashes identify the recorded outputs, not a requirement that every replay
produce byte-identical timing data.

Each output directory contains an inventory and summary, and each target has
`command.txt`, `proof.log`, `result.json`, and, when produced, a WP JSON or Eva
CSV report. Run the exact command from the CycloneTCP directory for manual replay.
Use `frama-c-gui` in place of `frama-c` to inspect interactively if the GUI is
installed. [recorded-results.json](recorded-results.json) preserves the recorded
run and input hashes; logs and generated prover sessions are local artifacts,
not a substitute for replay. Earlier HTTP/TCP records retain their historical
input hashes; they are not relabeled as records for this expanded profile.

## Configuration and trusted boundary

The profile is [config/net_config.h](config/net_config.h), inheriting the TCP
and HTTP proof configuration. It enables IPv4, IPv6, TCP, UDP, raw sockets, BSD
sockets, TCP window scaling/SACK/congestion control/keep-alive, Ethernet virtual
interfaces, VLAN, VMAN, port tagging, timestamps and LLC, and DNS/NBNS/LLMNR/mDNS
clients. It disables RTOS support, DHCP client/server, Auto-IP, IGMP host, mDNS
responder, and DNS-SD responder. Memory pools and fast table-based Ethernet CRC
are disabled by their upstream defaults. Other switches retain the pinned
upstream defaults. Most core tracing is disabled. See the exact headers and
recorded commands for the definitive configuration.

The machine model is x86_64. `-U__linux__ -U__FreeBSD__` selects Common's actual
no-RTOS bare-metal `volatile systemTicks` clock and mutex implementation.
Clock reads and mutex operations are inlined from `Common/os_port_none.c`;
there are no replacement OS implementations. This is a C analysis profile,
not a verified hardware/RTOS deployment. Other configurations, ABI variants,
concurrent execution, device drivers and external callbacks are not certified.
Every function being present does not mean every conditional branch was enabled.
For example, the memory-pool-enabled and fast-CRC implementations are outside
this profile.

The contracts state caller obligations: live, properly aligned typed objects;
initialized fields that the function reads; adequate buffer capacities; and
explicit separation where required. Descriptor sets have bounded initialized
active prefixes. Timeout setters require representable nonnegative intervals;
these range requirements are not enforced by the existing implementation.
`netBufferGetLength` requires a readable chunk array of `chunkCount` entries
with initialized lengths; its contract does not certify allocations made by
unproved buffer-management callers. Defined unsigned wrap is not an RTE failure.
No analysis of the complete call graph establishes that all callers meet these
contracts. Successful function proofs are conditional, not a whole-stack theorem.

WP targets use original function bodies, with selected direct callees inlined
according to [targets.json](targets.json). Missing callee specifications and
reported memory-model hypotheses prevent acceptance. Most targets use WP's
Typed model; clock targets use `Typed+raw` with explicit separation from
`systemTicks`, and CRC/ancillary-header helpers use Bytes. `-wp-no-init-const`
avoids unused global union-initializer assumptions; it does not initialize
arbitrary input fields. `-wp-no-pruning` retains obligations. The `Memory` and
`CoreShift` strategies invoke built-in tactics and SMT solvers, not axioms.
WP's unsupported general alignment/indirect-call guards are a limitation:
accepted WP targets have no indirect calls and require correctly aligned input
objects. Functions involving callbacks remain unresolved.

The three packet/SACK helpers use Eva with the existing nondeterministic
[TCP harness](../tcp/harness.c) and strict property/statement-coverage checks.
Their results are limited to the documented allocation/separation arrangements;
Eva does not prove ACSL frame clauses or termination. See the
[TCP assumptions](../tcp/README.md) for precise domains. WP goals and Eva
properties are reported separately because they are different counting units.

The trusted boundary includes Frama-C/RTE/WP/Eva, prover implementations, their
memory/machine models, and Frama-C standard-library contracts and builtins.
This work does not establish protocol correctness, liveness, timing, resource
policy or cryptographic properties. It analyzes runtime safety only.

## Acceptance and source preservation

The WP gate checks unique goal IDs, the full scheduled goal count, target
identity, valid status for every obligation, RTE presence, and relevant model
or dependency warnings. The Eva gate rejects assumed/unknown safety properties,
diagnostic alarms, missing caller checks and incomplete statement coverage.
The directory gate requires the exact inventoried function set and a positive
proof status for each function; a subset or an audit cannot satisfy it.

The profile check parses all 19 original translation units, compares compiled
function presence with the source inventory, checks native C11 syntax, and
compares GCC preprocessed bytes against pinned upstream. The shared source
check also compares executable tokens for every changed production C/header
file. Profile reports are deleted before a rerun and bound to source/configuration hashes,
tool versions and the pinned Common revision. A failed rerun cannot leave an older
success summary. Native preprocessing is identical; only ACSL comments were added.
