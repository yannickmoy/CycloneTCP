# Checksum initialization ranges

Follow-up: [CHECKSUM_TWO.md](CHECKSUM_TWO.md) closes the ICMP slice precondition in its recorded context. This page retains its original source-bound results.

This continues [PACKET_NEXT.md](PACKET_NEXT.md). It completes the interrupted
checksum-contract refinement, with a fresh six-function replay. It is not a
whole-codebase certificate. [Machine-readable evidence](checksum-range-results.json)
contains exact reports, unresolved goals, input hashes, tools, and caller checks.

## Changes

`ipCalcChecksumEx` and `ipCalcUpperLayerChecksumEx` now require initialization of
the requested slice, clipped at the available descriptors, for requests up to
`UINT_MAX`. Unwritten reserved headers and unused suffixes are allowed. The
single-chunk predicate is nonrecursive; the multi-chunk definition decreases the
descriptor count and has explicit zero/one-chunk cases. Metadata and payload
readability requirements remain separate.

Larger `size_t` requests retain the former whole-buffer initialization requirement.
This preserves those previously accepted inputs while accounting for the `uint_t`
position accumulator. There is no new length exclusion. This pass proves runtime
obligations, not checksum-value correctness for very large requests.

The loop tracks the remaining slice only while another iteration can read it.
Four new local assertions expose the current slice, the minimum chunk length,
and the two transitions to the next descriptor. Both declaration and definition
contracts agree. WP's built-in definition tactic unfolds the range predicate;
no user axioms, admitted goals, or production writes were added.

The packet contexts now include actual timer, IPv4 multicast-mapping, and IPv4
fragmentation bodies. This avoids the missing dependency specification that
aborted the first IPv4 diagnostic replay; remaining callee alarms stay visible.

## Final evidence

Independent wrapper proofs are conditional on the checksum callees' contracts.
Green wrapper goals do not discharge the remaining `ipCalcChecksum` obligations.

| Function | Independent WP goals Valid | Combined target properties |
| --- | --- | --- |
| `ipv4ProcessDatagram` | 26/61 | 62 Valid |
| `ipCalcChecksum` | 65/68 | 10 Partially proven, 38 Valid, 3 Unknown |
| `ipCalcChecksumEx` | 72/72 | 10 Partially proven, 37 Valid, 3 Unknown |
| `ipCalcUpperLayerChecksum` | 21/21 | 12 Valid |
| `ipCalcUpperLayerChecksumEx` | 24/24 | 15 Valid |
| `nbnsProcessMessage` | 16/31 | 31 Valid |

The TCP reset checksum call (`core/tcp_misc.c:553`) and the UDP send-buffer call
(`core/udp.c:884`, reached through NBNS) each have **9/9 Valid preconditions**.
The ICMP error-message call (`ipv4/icmp.c:481`) has five Valid preconditions and
one Unknown range-initialization precondition. None of these reached call checks
is counted from a Dead path. UDP sending is Dead in the separate IPv4 datagram
context; its successful check comes from the NBNS context.

`ipCalcChecksum` retains three independent initialization goals. Its combined
context also retains alignment and loop/property qualifications. WP reports
unsupported alignment guards, so its ordinary goal count does not establish
alignment safety. Packet-handler Typed/union warnings likewise remain open.
Diagnostic target overrides are unreviewed and do not issue unconditional
certificates, even where all scheduled WP goals are Valid.

The packet inputs remain a single initialized chunk of 0–512 bytes, offset zero,
separate storage and the recorded interface/global startup states. The NBNS
hostname is empty or PROOF, with one variable IPv4 address entry. Empty caches,
zero MTU and absent active NIC backends limit transmission coverage. Actual
fragmentation code being present does not establish an ordinary successful send.

## Controls and integrity

[checksum_range_controls.c](checksum_range_controls.c) leaves bytes outside its
payload unwritten. Eva proves the five single-chunk checks: payload acceptance,
prefix rejection, suffix rejection, empty range and past-end request. Removing
the negation from the prefix rejection gives an Invalid-or-unreachable assertion;
the subsequent Dead rows are excluded. Seven recursive predicate assertions
remain Unknown in Eva. Separate Bytes/Typed control attempts were diagnostic,
not accepted as complete proofs of this concrete harness.

The final runner completed source/dependency input checks and native preprocessing
comparisons against the approved executable baseline. Production executable C
is unchanged. The proof-policy suite passed 29 tests. The incremental annotation
patch also passed a reverse-application check against the current files.

[checksum-range-annotations.patch](checksum-range-annotations.patch) is relative
to the saved pre-interruption checkpoint, whose hashes are recorded in the JSON
index; it is not a patch directly against upstream. It introduces two predicates,
two loop invariants and four assertions, and changes two unique function
preconditions, each duplicated in its header and definition. Replay support is
in `strategies.c`, `proof_policy.py` and the selection/target JSON files.

## Replay

From the CycloneTCP root, with the recorded Frama-C 33 / Why3 / prover environment,
use a new output directory:

```sh
python3 proof/frama-c/codebase/verify_codebase.py \
  --all-codebase --individual \
  --selection-file proof/frama-c/codebase/checksum-range-selection.json \
  --target-overrides proof/frama-c/codebase/checksum-range-targets.json \
  --out proof/frama-c/codebase/out-checksum-range-replay \
  --jobs 3 --prover-jobs 2 --timeout 5 --wall-timeout 180 \
  --eva-timeout 90 --context-wp-timeout 100 \
  --contract-interfaces --context-after-proved --continue-on-model-warnings \
  --string-model local-no-non-escaping --eva-before-wp
```

The batch returns a nonzero status for its unresolved or unreviewed targets.
Inspect the reports rather than treating that status as a tool crash. The local
string model is unchanged and retains its documented assumptions.

For the independent wrapper proof in the GUI:

```sh
python3 proof/frama-c/gui.py proof/frama-c/codebase/out-checksum-range-final/core__ip.c/ipCalcChecksumEx/command.txt
```

For the context-scoped packet analyses:

```sh
python3 proof/frama-c/gui.py proof/frama-c/codebase/out-checksum-range-final/ipv4__ipv4.c/ipv4ProcessDatagram/eva/ipv4ProcessDatagram/combined/command.txt
python3 proof/frama-c/gui.py proof/frama-c/codebase/out-checksum-range-final/netbios__nbns_common.c/nbnsProcessMessage/eva/nbnsProcessMessage/combined/command.txt
```

Saved states retain their original specifications. After editing a contract,
regenerate Eva before reusing its combined proof. The built-in unfolding tactic
is configured using the proof-strategy mechanism documented in the
[WP manual, §2.5](https://frama-c.com/download/wp-manual-30.0-Zinc.pdf#page=48),
and was tested here on the installed Frama-C 33.

## Next work

Investigate the remaining ICMP slice obligation across `netBufferConcat` and its
successful return, without initializing reserved headers. A return partition
experiment did not close it. Continue the base checksum byte-to-word
initialization and alignment proof. The earlier packet caller-validation,
union-model, queue-coverage and independent IPv6-parser tasks also remain open.
