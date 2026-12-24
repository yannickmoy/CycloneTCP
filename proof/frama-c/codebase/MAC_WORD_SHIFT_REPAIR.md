# MAC-word packing: signed-shift repair

On the verified 32-bit-`int` configuration, a `uint16_t` MAC-address word promotes
to signed `int` before `<< 16`. Words `0x8000` through `0xFFFF` overflow that
signed shift. Assigning the expression to a 32-bit register does not repair the
earlier undefined operation. These are legitimate address values.

The repair casts before shifting:

```c
((uint32_t) interface->macAddr.w[1] << 16)
```

This narrowly identified pattern is fixed at **310 sites in 82 driver files,
affecting 130 functions**. The [site inventory](mac-word-shift-sites.json) lists
the original expression and replacement at each location. Byte ordering, selected
word/index and all other source bytes are preserved. No restrictive input
precondition was introduced. The [patch](mac-word-shift-fix.patch) is pinned in
the approved executable baseline, separately from annotation changes and the
earlier [MAC-byte repair](MAC_BYTE_SHIFT_REPAIR.md).

## Validation and limits

- The [standalone regression](test_mac_word_shift.c) reproduces UBSan failure at
  `0x8000` with `-DPROOF_ORIGINAL`. The fixed expression passes all **65,536** word
  values against a 64-bit multiplication reference.
- Independent WP proves its arithmetic postcondition and frame: **2/2 scheduled
  report goals**. Scalar initialization and constant-safe unsigned-shift guards
  simplify. This proves the packing expression, not 130 complete driver functions.
- Before and after native/Frama-C checks cover all 82 files. **39 compile and
  parse**, and **43 retain identical normalized build-error diagnostics**. All
  39 successful native preprocessor outputs match the originals with only the
  explicitly repaired expressions changed. Missing build inputs remain unresolved.
- A constructed STM32F4 filter context uses the actual CRC body and Ethernet
  constants, arbitrary initialized MAC/filter data and both mode flags. With the
  explicit ordinary-volatile register interval `0x40028000–0x4002805f`, Eva reports
  four signed-overflow warnings before the fix and **all 87 target properties
  Valid afterward**. This is a body diagnostic. Missing function frames/variants,
  context coverage and the platform assumption still limit full-function proof.
- All production tokens match upstream plus the pinned authorized repairs.
  Fifteen baseline tests pass, including rejection of an altered repair patch.

The [source-bound results](mac-word-shift-results.json) retain source/evidence
hashes, original/repaired diagnostics, build failures and arithmetic results.
[Successor profiles](sdk-mac-word-shift-profiles.json) contain actual fresh build
observations, including failures. Raw files are ignored under `out-mac-word-shift`.
The repair does not close any whole-function entry in the proof queue.

The scan also identified three separate third-unicast-address index
inconsistencies (`esp32`, `m467`, `m5531`). They are recorded in the results;
this signed-shift patch preserves the chosen indices so its exact scope remains
reviewable. A subsequent [separate correction](MAC_THIRD_ADDRESS_REPAIR.md) fixes
those indices; the word-shift evidence above remains historical and unchanged.

## Replay

From the project root:

```sh
gcc -std=c11 -Wall -Wextra -Werror -fsanitize=undefined \
  -fno-sanitize-recover=shift proof/frama-c/codebase/test_mac_word_shift.c \
  -o /tmp/test-mac-word-shift
/tmp/test-mac-word-shift
```

Add `-DPROOF_ORIGINAL` to reproduce the failure. Open the saved standalone WP
proof or repaired driver Eva diagnostic:

```sh
python3 proof/frama-c/gui.py proof/frama-c/codebase/out-mac-word-shift/final-standalone/wp-command.txt
python3 proof/frama-c/gui.py proof/frama-c/codebase/out-mac-word-shift/driver-after/command.txt
```

Use `replay_sdk_profile.py` with `sdk-mac-word-shift-profiles.json` and the existing
`out-eva-first-sdk-cache` to repeat a changed unit's compile/parse check into a
fresh output directory. Failed profiles remain failed prerequisites, not proofs.
