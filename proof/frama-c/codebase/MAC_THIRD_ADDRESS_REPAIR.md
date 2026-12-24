# Third unicast address: index correction

The ESP32, M467 and M5531 filter functions combined the third address's first
word with the **first address's third word** when writing the third low register.
The neighboring filter entries and the third high-register assignment show the
intended packing: words 0 and 1 belong in the low register, word 2 in the high one.

The [separate patch](mac-third-address-fix.patch) changes precisely two indices
per driver:

```c
/* Before */
unicastMacAddr[2].w[0] | ((uint32_t) unicastMacAddr[0].w[2] << 16)
/* After */
unicastMacAddr[2].w[0] | ((uint32_t) unicastMacAddr[2].w[1] << 16)
```

The unsigned casts were introduced by the earlier [word-shift repair](MAC_WORD_SHIFT_REPAIR.md).
This correction addresses a wrong filter value, independently of runtime safety.
All other bytes in these three source files are preserved by this patch, which is
pinned in the executable baseline.

## Validation and remaining work

The [extracted regression](test_mac_third_address.c) compares against 64-bit
arithmetic, using all 65,536 high-word values and six low-word values. Its
**393,216 cases pass** with UBSan; the old indices fail the first case.
Independent WP proves **5/6 scheduled goals**, including all four memory and
initialization goals. The remaining arithmetic postcondition is unresolved by the
selected Alt-Ergo/Z3/CVC5 portfolio and a separate bitwise-tactic experiment.
The native sample of low words is not an exhaustive functional proof.

M467 still compiles and parses. ESP32 still lacks `esp_intr_alloc.h`, and M5531
still lacks `NuMicro.h`; their build diagnostics are byte-for-byte unchanged.
All production tokens match upstream plus approved fixes. Seventeen baseline
tests pass, including rejection of an altered index-fix patch.

The [results](mac-third-address-results.json) retain source hashes, failed goals,
commands and evidence hashes. The [successor SDK profiles](sdk-mac-packing-final-profiles.json)
contain fresh observations for these three units and explicitly retain the prior
observations for the other 79. These are build profiles, not proof certificates.
No complete driver function is newly classified as proved by this work.

## Replay

From the project root:

```sh
gcc -std=c11 -Wall -Wextra -Werror -fsanitize=undefined \
  -fno-sanitize-recover=all proof/frama-c/codebase/test_mac_third_address.c \
  -o /tmp/test-mac-third-address
/tmp/test-mac-third-address
```

Add `-DPROOF_ORIGINAL` to reproduce the value mismatch. To inspect the standalone
WP attempt and its unresolved postcondition in the same setting:

```sh
python3 proof/frama-c/gui.py \
  proof/frama-c/codebase/out-mac-third-address/final/wp-command.txt
```

Raw diagnostics remain ignored under `out-mac-third-address`. This extracted
plain-struct proof does not certify `MacAddr` union representation, hardware
register semantics, or any of the three complete driver functions.
