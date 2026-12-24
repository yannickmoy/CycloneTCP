# SDK-backed CRC review

Twenty-eight pure CRC helpers passed individual independent WP runs and bounded
Eva+WP runs. Seventeen non-reflected implementations have 39 WP report goals
each; eleven reflected implementations have 37 each. All goals pass. The new
contracts, loop annotations and constructed contexts follow the separately
validated [nine-helper batch](REVIEW_CRC.md).

Source and compiled bodies were compared as C tokens and reviewed as two exact
families. Each member was still compiled, parsed and proved separately with its
pinned SDK configuration. A successor profile manifest records fresh native and
Frama-C parse observations; old successful observations were not relabeled by
merely updating source hashes. This batch changed annotations and proof inputs
only. The later [MAC-byte repair](MAC_BYTE_SHIFT_REPAIR.md) is a separate executable
change in some of these translation units; these earlier proofs remain historical,
source-bound evidence rather than a simultaneous certificate for the latest tree.

Contracts require readable, initialized bytes and a length representable by the
`uint_t` loop counter. Empty input and null with zero length remain permitted.
Frames, initialized-accumulator invariants, counter bounds and decreasing variants
are checked. These functions have no callees, global reads or hardware accesses.
The result establishes runtime safety and termination under their contracts,
not complete CRC functional correctness, device behavior or an embedded ABI.

From separately validates the dependency clauses over arbitrary initialized data
in one 64-byte array, all constant lengths 0..64, and null/zero. Every generated
caller precondition is Valid. Four 90-second dependency attempts timed out near
the last call sites; unchanged retries completed with a 180-second budget. Both
attempts are retained. This bounded dependency result is not a universal proof
of `\from` over all permitted memory layouts and lengths.

All 28 direct filter-update callers were retried in that batch. They were deferred in Eva
because physical peripheral pointers/accesses are invalid in the default host
entry context. Their dead CRC-call preconditions are not discharged. The
[caller record](review-sdk-crc-callers-results.json) preserves exact failed
properties, source lines and remaining scope. Inspecting beyond this obstruction
led to the separately fixed signed-shift bug. A subsequent
[register-filter follow-up](DRIVER_FILTER_CONTRACTS.md) closes eleven callers
under explicit peripheral-mapping assumptions; their conditional results remain
separate from these pure CRC proofs and the original caller diagnostics.
The later [four STM32](STM32_FILTERS.md) and [thirteen-filter](FILTER_REGISTER_FAMILY.md)
batches complete conditional Eva+WP review of all 28 original caller identities.
Seventeen of those callers still lack complete independent WP proofs.

The [source-bound results](review-sdk-crc-results.json),
[incremental annotation patch](review-sdk-crc.patch), and
[reviewed profile manifest](sdk-review-crc-profiles.json) preserve the evidence.
All 28 queue entries are reviewed independent/context successes; the 28 callers
were unresolved in this historical batch. Including the [nine IP accessor reviews](REVIEW_IP_ACCESSORS.md),
this phase has reviewed 87 such successes in total.

## Replay

The original saved commands remain under `out-review-sdk-crc/first`. For example:

```sh
python3 proof/frama-c/gui.py proof/frama-c/codebase/out-review-sdk-crc/first/drivers__mac__at32f4xx_eth_driver.c/at32f4xxEthCalcCrc/eva/at32f4xxEthCalcCrc/combined/command.txt
```

The outer function `command.txt` selects independent WP. For a fresh batch,
use `review-sdk-crc-selection.json` with `verify_codebase.py --all-codebase
--individual --eva-before-wp --eva-gate-wp --contract-interfaces
--context-after-proved --string-model local-no-non-escaping`, the pinned SDK
cache and an SDK manifest reviewed against the current sources. The original
manifest intentionally rejects source edits from the later MAC-byte repair;
do not bypass this check or overwrite its historical hashes. New build profiles
for repaired files are recorded separately by that repair.
