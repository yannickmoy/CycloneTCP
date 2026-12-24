# MAC-byte packing: signed-shift repair

The expression `macByte << 24` promotes a `uint8_t` byte to signed `int` on the
verified 32-bit-int configurations. Values 128..255 then overflow the signed
shift. Assigning the result to `uint32_t` afterward does not fix that earlier
undefined operation. Such byte values are legitimate in a MAC address.

The repair casts the operand before shifting:

```c
((uint32_t) interface->macAddr.b[0] << 24)
```

The same narrowly identified MAC-byte pattern was repaired at **126 sites in
64 driver files, affecting 104 functions**. The [site inventory](mac-byte-shift-sites.json)
lists every original expression and replacement. The change preserves byte
ordering and intended packed values. No input-value restriction was added.
Other shifts are outside this patch; no whole-codebase absence of similar errors
is claimed. Legacy comment encodings in four files are preserved byte-for-byte.

The [executable patch](mac-byte-shift-fix.patch) is pinned by digest in the
approved baseline, separately from the annotation patches. The baseline regression
tests reject a modified patch and unrelated executable changes. Baseline readers
and the native comparison preserve legacy comment bytes.

## Evidence

- The original expression fails UBSan at byte `0x80`. The repaired expression
  passes all 256 byte values against a 64-bit multiplication reference.
- The [standalone regression](test_mac_byte_shift.c) also has a WP proof of its
  exact arithmetic postcondition and frame: two scheduled/report goals Valid.
  The existing CoreShift tactic resolves the bit-shift arithmetic. This validates
  the packing operation; it is not proof of 104 complete driver functions.
- All 64 changed files received native/parse attempts. **36 compile and parse**;
  their native preprocessing matches the explicitly repaired baseline. The other
  **28 fail before and after the patch on the same missing dependency headers**.
  The [successor profiles](sdk-mac-byte-shift-profiles.json) retain those failures.
- In a constructed `mimxrt1020EthUpdateMacAddrFilter` context, explicitly allowing
  the peripheral address range exposes the original signed-overflow alarm.
  After the repair all 64 target body properties are Valid in Eva. This remains
  a scoped body diagnostic: the register-range assumption, missing effect/frame
  and termination work, and callee closure prevent full-driver certification.

The first address-range diagnostic allowed only the accessed register offsets.
Its base-pointer check still failed, so later code was Dead. Extending the
explicit diagnostic range to include the actual peripheral base made that code
reachable. Do not ignore pointer-value alarms or count downstream Dead checks as
proof. The recorded range models host-analysis access, not real device semantics.

The [repair results](mac-byte-shift-results.json) retain commands, source hashes,
native comparisons, original/repaired diagnostics and unresolved build inputs.
Large raw files are ignored under `out-mac-byte-shift` and the preceding
`out-review-sdk-crc/shift-probe`.

The subsequent [register-filter review](DRIVER_FILTER_CONTRACTS.md) completes
independent and Eva+WP obligations for eleven affected functions under explicit
register-mapping assumptions. It adds the missing contracts and dependency checks;
the earlier body-only diagnostic above remains historical evidence.

## Replay

From the project root:

```sh
gcc -std=c11 -Wall -Wextra -Werror -fsanitize=undefined \
  -fno-sanitize-recover=shift proof/frama-c/codebase/test_mac_byte_shift.c \
  -o /tmp/test-mac-byte-shift
/tmp/test-mac-byte-shift
```

Add `-DPROOF_ORIGINAL` to reproduce the original failure. Open the saved standalone
WP attempt or modeled driver Eva diagnostic:

```sh
python3 proof/frama-c/gui.py proof/frama-c/codebase/out-mac-byte-shift/shift-command.txt
python3 proof/frama-c/gui.py proof/frama-c/codebase/out-mac-byte-shift/driver-fixed-command.txt
```

Use the reviewed `sdk-mac-byte-shift-profiles.json` with `replay_sdk_profile.py`
to repeat a changed file's build/parse check into a new output directory.
