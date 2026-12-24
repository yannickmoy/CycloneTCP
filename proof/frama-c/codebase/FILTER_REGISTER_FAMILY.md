# Thirteen additional register-filter proofs

Thirteen more `UpdateMacAddrFilter` functions pass **Eva+WP in their documented
entry contexts, conditional on explicit peripheral mappings**. Independent WP
times out for all thirteen. These are separate outcomes: this batch adds no
complete independent proof.

| Driver prefixes (`EthUpdateMacAddrFilter` suffix) | Combined WP goals per function | Valid target-body properties | Valid wrapper preconditions |
|---|---:|---:|---:|
| `at32f4xx`, `gd32e5xx`, `gd32f2xx`, `gd32f3xx`, `gd32f4xx` | 96/96 | 115/115 | 18/18 |
| `stm32h5xx`, `stm32h7rsxx`, `stm32h7xx`, `stm32n6xx`, `xmc4400`, `xmc4500`, `xmc4700`, `xmc4800` | 169/169 | 126/126 | 21/21 |

Together with the [eleven earlier filters](DRIVER_FILTER_CONTRACTS.md) and
[four STM32 filters](STM32_FILTERS.md), these results cover exactly the 28
CRC-calling filters from the [original caller review](review-sdk-crc-callers-results.json).
Their identities were compared, including a disjointness check. Eleven have both
independent and context proofs; the other seventeen have context proofs only.
All 28 remain conditional on their peripheral models. They are not added to the
87 ordinary reviewed successes or the historical cumulative proof totals.

## Contracts and coverage

The first five functions always construct the filter. The remaining eight also
have promiscuous and accept-all branches; initialization requirements follow the
fields actually read on each branch. Each harness supplies one static interface
with arbitrary initialized MAC addresses and filter entries, and arbitrary mode
flags where used. Both free and occupied entries and both unicast and multicast
addresses remain possible. Other storage and aliasing arrangements are outside
these constructed contexts.

Contracts describe the exact ten or eleven register outputs, dependencies,
normal return and input validity/initialization. Dependencies include the constant
zero address and, for mode branches, outputs whose old values may be retained.
Loop annotations bound the table index and the three perfect-filter slots,
preserve initialization, frame writes and supply a decreasing variant. Five
assertions per body expose initialization and hash bounds.

Separate From runs use actual non-inlined CRC bodies. Every frame and dependency
clause is Valid: twelve clauses per always-filter function, thirteen per function
with mode branches. All 26 reached CRC properties are Valid for every member;
no Unknown property remains in these From reports. Combined WP runs inline the
actual CRC body and its runtime checks. Independent WP schedules 335 or 474
goals and reaches the 60-second wall limit.

The accepted memory setting is `Bytes` with
`-wp-alias-vars MAC_UNSPECIFIED_ADDR,unicastMacAddr`, as in the STM32 pilot.
No target union soundness warning remains. The local string model omits
`non_escaping` as documented in the campaign. SDK warnings on unreached assembly,
builtins and indirect calls are retained. Unsupported inlined statement contracts
do not replace the actual body checks. Global skipped alignment/function-pointer
warnings were reviewed: register alignment is checked separately and these
target bodies make no indirect calls.

## Platform assumptions and build checks

| SDK/register family | Explicit ordinary-volatile address range |
|---|---|
| AT32 and GD32 | `0x40028000–0x4002805f` |
| STM32 H5, H7RS, H7 | `0x40028000–0x4002831f` |
| STM32 N6 | `0x48036000–0x4803631f` |
| XMC | `0x5000c000–0x5000c05f` |

Each SDK's actual register expressions were probed without reading or writing
hardware. Fresh static checks establish each address, four-byte width and
alignment, and the six-byte `MacAddr` representation with two-byte words. The
selected N6 SDK uses the address shown above. Every translation unit compiles and
parses with tracing disabled and enabled; compiled contracts confirm that enabled
tracing has no register-only frame or termination guarantee.

These proofs model registers as ordinary volatile memory. They do not prove
physical device behavior, asynchronous updates, concurrency, all build profiles,
the embedded ABI, or complete filter functional correctness. The selected host
configuration uses `MAC_ADDR_FILTER_SIZE = 12`.

## Evidence and annotation counts

[The result record](filter-register-family-results.json) preserves input and
evidence hashes, individual outcomes, register mappings and scope reviews.
The [incremental patch](filter-register-family.patch) changes annotations and
proof configuration; every production executable token matches its pre-batch
version. Earlier MAC packing repairs are separate. The source/input set, SDK
profiles, checkpoints and evidence were validated after the batch. Seventeen
baseline tests and 21 proof-policy tests pass.

Net additions across thirteen C/header pairs are 516 `requires`, 26 `ensures`,
52 function `assigns`, 52 `\from`, 86 loop invariants, thirteen loop frames,
thirteen variants and 65 assertions. `terminates` and `exits` each increase by
thirteen because guarded fallback contracts remain. Counts include duplicated
declarations and preprocessing branches; they are not proof-goal counts.

After this batch the queue has 87 ordinary reviewed successes, eleven conditional
independent/context successes, seventeen additional conditional context successes,
5,968 pending investigations and 530 pending scope/callee reviews. These follow-ups
are source-bound historical records, not a simultaneous certificate for the
whole working tree.
The later [CoAP helper review](REVIEW_COAP_ACCESSORS.md) updates the ordinary
success and pending-review counts without changing this batch's results.

## Replay

From the project root, choose any driver prefix from the table:

```sh
driver=stm32h7xx
function=${driver}EthUpdateMacAddrFilter
case_dir="proof/frama-c/codebase/out-filter-register-family/first/drivers__mac__${driver}_eth_driver.c/${function}"
python3 proof/frama-c/gui.py "$case_dir/eva/$function/combined/command.txt"
```

The command loads the saved Eva state and preserves the WP model and prover
configuration. Use `"$case_dir/command.txt"` to investigate independent WP.
Both GUI command forms were checked with `--print` for all thirteen functions.

To repeat the batch with unchanged inputs and a fresh output directory:

```sh
python3 proof/frama-c/codebase/verify_codebase.py \
  --all-codebase --individual \
  --selection-file proof/frama-c/codebase/filter-register-family-selection.json \
  --sdk-root proof/frama-c/codebase/out-eva-first-sdk-cache \
  --sdk-manifest proof/frama-c/codebase/sdk-filter-register-family-profiles.json \
  --jobs 3 --prover-jobs 2 --timeout 5 --wall-timeout 60 \
  --diagnostic-wall-timeout 20 --eva-timeout 45 --context-wp-timeout 90 \
  --eva-before-wp --eva-gate-wp --contract-interfaces --context-after-proved \
  --string-model local-no-non-escaping \
  --out proof/frama-c/codebase/out-filter-register-replay
```

Use the configured prover PATH from the campaign setup. Historical SDK manifests
deliberately reject changed sources; obtain fresh build observations rather than
relabeling old ones. Raw outputs remain ignored under `out-filter-register-family`.
