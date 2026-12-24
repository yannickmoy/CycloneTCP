# SPI byte-promotion shift repair

The shared-blocker review found **23 expressions in 20 drivers** that shift a
`uint8_t` SPI callback result left by 24. With the verified 32-bit `int` ABI,
integer promotion makes the operand signed before shifting. A returned byte of
128 or greater produces an unrepresentable signed result, hence undefined behavior.
Assigning that result to a `uint32_t` variable happens too late to correct it.

The production repair casts the callback result **before** the shift:

```c
// Before
value = interface->spiDriver->transfer(0xFF) << 24;
// After
value = (uint32_t) interface->spiDriver->transfer(0xFF) << 24;
```

No callback invocation, input byte, register address, call order or low-byte
assembly was changed. The [executable patch](spi-byte-shift-fix.patch) is separate
from contract additions and pinned by SHA-256 in `approved_baseline.py`. It applies
to the previously approved executable baseline, preserving earlier repairs.
The [site index](spi-byte-shift-fix-index.json) retains the original locations.

## Validation

The regression extracts the actual `ksz8563ReadSwitchReg32` body, supplies explicit
deterministic SPI callbacks, and checks all 256 high-byte values with low bytes
`0x12, 0x34, 0x56`. It also checks the null-driver return path and the number of
transfer/select/deselect calls. Its before control removes only the unsigned cast.
UBSan reports `left shift of 128 by 24 places cannot be represented in type 'int'`
in that control; the repaired body passes. This tests C assembly and dispatch,
not the physical backend or device protocol.

All 20 changed translation units pass native GCC compilation, Frama-C parsing and
comparison against the pinned repaired baseline. The six annotated KSZ8563 SPI
leaf functions have separate Eva/WP attempts under explicit external SPI effects;
see [the shared-blocker report](SHARED_BLOCKERS_R2.md) for proof status and scope.
The other repairs do not imply that their complete functions are proved.

Replay from the project root, choosing a new output directory:

```sh
python3 proof/frama-c/codebase/check_spi_byte_shift.py \
  --out proof/frama-c/codebase/out-spi-byte-regression-replay
```

The reviewed run is `out-shared-blockers-r2/spi-shift-regression`; native/parse
profiles and their exact commands are in `out-shared-blockers-r2/spi-profiles`.
Raw artifacts are ignored by Git.

## Affected functions

| Source | Functions |
| --- | --- |
| `drivers/eth/adin1110_driver.c` | `adin1110ReadReg`, `adin1110ReadReg` |
| `drivers/eth/adin1111_driver.c` | `adin1111ReadReg`, `adin1111ReadReg` |
| `drivers/eth/lan8650_driver.c` | `lan8650ReadReg` |
| `drivers/eth/lan8651_driver.c` | `lan8651ReadReg` |
| `drivers/eth/lan9250_driver.c` | `lan9250ReadSysReg` |
| `drivers/eth/ncn26010_driver.c` | `ncn26010ReadReg` |
| `drivers/eth/ncv7410_driver.c` | `ncv7410ReadReg` |
| `drivers/switch/adin2111_driver.c` | `adin2111ReadReg`, `adin2111ReadReg` |
| `drivers/switch/ksz8563_driver.c` | `ksz8563ReadSwitchReg32` |
| `drivers/switch/ksz8565_driver.c` | `ksz8565ReadSwitchReg32` |
| `drivers/switch/ksz8567_driver.c` | `ksz8567ReadSwitchReg32` |
| `drivers/switch/ksz9477_driver.c` | `ksz9477ReadSwitchReg32` |
| `drivers/switch/ksz9563_driver.c` | `ksz9563ReadSwitchReg32` |
| `drivers/switch/ksz9567_driver.c` | `ksz9567ReadSwitchReg32` |
| `drivers/switch/ksz9893_driver.c` | `ksz9893ReadSwitchReg32` |
| `drivers/switch/ksz9896_driver.c` | `ksz9896ReadSwitchReg32` |
| `drivers/switch/ksz9897_driver.c` | `ksz9897ReadSwitchReg32` |
| `drivers/switch/lan9370_driver.c` | `lan9370ReadSwitchReg32` |
| `drivers/switch/lan9646_driver.c` | `lan9646ReadSwitchReg32` |
| `drivers/switch/sja1105_driver.c` | `sja1105ReadMultipleRegs` |
