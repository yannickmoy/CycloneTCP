# STM32 filter contexts: F1, F2, F4 and F7

Four `UpdateMacAddrFilter` functions now have complete **conditional Eva+WP**
results: `stm32f1xxEthUpdateMacAddrFilter`, `stm32f2xxEthUpdateMacAddrFilter`,
`stm32f4xxEthUpdateMacAddrFilter`, and `stm32f7xxEthUpdateMacAddrFilter`.
Each has **169/169 WP report goals**, **126/126 target-body properties Valid**,
and **21/21 wrapper call preconditions Valid**. Independent WP remains incomplete.

The context supplies one static interface with arbitrary initialized MAC/filter
data and both mode flags. It allows free/occupied entries, unicast/multicast
addresses, promiscuous mode and accept-all-multicast mode. Eva's final values
include `j = 0, 1, 2, 3`; unused locals can remain uninitialized on the promiscuous
branch, which never reads them. This is not all contract-allowed storage or aliasing.

Every run explicitly maps `0x40028000–0x4002805f` as ordinary volatile memory.
Each pinned SDK separately confirms the base, eleven register offsets/widths and
alignment, and the six-byte, padding-free `MacAddr` representation. The results
do not establish physical-device effects, asynchronous updates, concurrency,
the embedded ABI, or complete filter functional correctness.

## Annotations and investigation

Requirements follow the branch conditions: mode flags are initialized when read,
and address/filter initialization is required on the normal filtering path.
Interface and constant-address storage are separated from registers. Contracts
give bounded register effects, explicit dependencies and normal return. Loop
annotations bound `i` and `j`, preserve initialization, frame local writes and
use `MAC_ADDR_FILTER_SIZE - i` as the decreasing variant. Five assertions expose
word initialization, copied union initialization, CRC input bytes and hash bounds.

From validates the write frame and all twelve dependency clauses in each context.
The zero-address constant must appear as an input dependency: omitting it left
six output clauses Unknown. Register self-dependencies account for outputs left
unchanged by the mode branches. Separate F1/F2/F7 From runs also validate all
reached CRC properties with its actual, non-inlined body. Combined WP runs inline
the actual CRC instructions and runtime checks into the target; the original
standalone CRC body's Dead properties are outside that reached inlined body.

Plain `Bytes` warned about Hoare treatment of unions. Making only the global
constant addressable left warnings on the local array. The accepted setting is:

```sh
-wp-model Bytes -wp-alias-vars MAC_UNSPECIFIED_ADDR,unicastMacAddr
```

It removes the union warnings and lets Qed discharge return-value goals.
`Bytes+raw` was also tried; it expanded scalar returns into byte loads/stores and
was substantially harder. No result with the union soundness warning was accepted.

Independent runs schedule 474 goals and exhaust their budgets: 180 seconds for
the pilot, 60 seconds per additional family member. Printed obligations identify
initialization transfer from byte views to word views, through union copies and
loop frames. These are unresolved proof obligations, not established runtime
defects. The additional strategy-free pilot diagnostic also exhausted its budget
and logged an allocation failure; it did not produce an accepted complete report.

A later [initialization-hint diagnostic](byte-word-initialization-results.json)
uses an annotation-only copy of F4. Three quantified byte/address hints prove,
but their range conclusion times out (3/4 selected goals). Explicit facts for
each word prove all thirteen selected assertions; CVC5 proves the first word
in 4.72 seconds. A full strategy-free retry completes with **465/486 goals Valid**
and 21 timeouts: one station-word initialization, one copied-union assertion,
five loop-initialization obligations, one hash bound and thirteen post-loop
initialization goals. The first word times out again in that full run's five-second
prover budget. These diagnostic assertions have not been added to production, and
the complete-function status remains unresolved. The focused result cannot replace
the full schedule. LEANin now includes a separately replayed small byte/word bridge.

All four units compile and parse with tracing disabled and enabled. Compiled
contracts confirm that enabled tracing receives no register-only frame or
termination guarantee. SDK warnings about unused assembly/builtins and indirect
calls remain visible. Inlined statement-specification and global alignment/
function-pointer warnings were reviewed against the reached code and coverage.

## Evidence and scope

The [F4 pilot record](stm32-filter-results.json) and
[F1/F2/F7 record](stm32-filter-family-results.json) retain input/evidence hashes,
callee/context reviews and validation results. Their incremental patches are
[pilot](stm32-filter.patch) and [family](stm32-filter-family.patch).
Production executable tokens are unchanged by this annotation work; the earlier
[word-shift repair](MAC_WORD_SHIFT_REPAIR.md) is separate.

Source bodies match after normalizing the driver prefix. Compiled F2/F4/F7 bodies
also match after normalizing generated anonymous-field names. F1 differs only in
nineteen equivalent spellings of the offset `0x00008000UL` versus `0x8000UL`;
these differences were inspected individually. Every function was still analyzed
separately. Seventeen executable-baseline tests and 21 proof-policy tests pass.

Net annotation additions across four C/header pairs are 168 `requires`, eight
`ensures`, sixteen function `assigns` and sixteen `\from`, 28 loop invariants,
four loop frames, four variants and twenty assertions. Net `terminates` and
`exits` counts each increase by four because trace guards retain fallback clauses.
These are source clause counts, including duplicated declarations and branches,
not counts of proved obligations.

At completion of this batch the campaign recorded 87 ordinary reviewed successes, eleven conditional
independent/context successes, and four additional conditional context successes.
There remain 5,981 investigation entries and 530 scope/callee reviews. These
source-bound follow-ups are kept separate from historical cumulative totals.
The later [thirteen-filter batch](FILTER_REGISTER_FAMILY.md) supplies updated queue
counts and completes this caller cluster under explicit peripheral assumptions.

## Replay

From the project root, choose the driver and its saved run:

```sh
driver=stm32f4xx
run=out-stm32-filter/union-final
function=${driver}EthUpdateMacAddrFilter
case_dir="proof/frama-c/codebase/${run}/drivers__mac__${driver}_eth_driver.c/${function}"
python3 proof/frama-c/gui.py "$case_dir/eva/$function/combined/command.txt"
```

For `stm32f1xx`, `stm32f2xx` or `stm32f7xx`, set
`run=out-stm32-filter-family/first`. Open `"$case_dir/command.txt"` for the
incomplete independent attempt. The combined command loads the saved Eva state
and preserves the model, alias settings and three external provers.

Fresh F1/F2/F7 runs use `stm32-filter-family-selection.json` and
`sdk-stm32-filter-family-profiles.json`; F4 uses `stm32-filter-selection.json`
and `sdk-stm32-filter-union-profiles.json`. Use the options in
[the register-filter replay recipe](DRIVER_FILTER_CONTRACTS.md#replay), an output
directory that does not yet exist and the pinned SDK cache. Historical manifests
intentionally reject source changes; fresh build observations are required when
inputs change. Raw outputs remain ignored under the two `out-stm32-filter*`
directories.
