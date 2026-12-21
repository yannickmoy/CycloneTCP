# Additional SDK compilation profiles

The dependency search obtained genuine vendor headers and tested **60 previously
blocked C files**. **55 files, containing all 792 inventoried function definitions,
pass both GCC syntax checking and Frama-C parsing**. Of the original 141 blocked
files / 2094 functions, **86 files / 1302 functions remain unresolved**. These
counts supplement the existing 76-file compilation environment; they do not
change its frozen proof results.

This is compilation and parsing evidence, **not an absence-of-runtime-errors
proof**. No production C code, register definitions or interrupt instructions were
replaced. The successful profiles retain parser warnings about hardware assembly
and compiler builtins.

## Versionable inputs and local evidence

[sdk-profiles.json](sdk-profiles.json) records:

- 60 exact source profiles, feature switches, device/compiler flags and observed outcomes;
- 34 upstream Git URLs and commit IDs, with selected SDK directories and license-file locations;
- 16 configuration recipes: copied vendor templates and Linux filename aliases;
- source/configuration hashes, definition renamings and remaining family inventories.

The full local evidence is in ignored `out-dependency-search/`: `summary.json`,
`sdk-header-sha256.json`, and per-file commands, logs and parsed output under
`checks/`. SDK downloads occupy about 1.6 GiB under
`out-dependency-search/sdks/`. None should be committed or staged with `git add -f`.
The successful PIC32CZ profile renames `GMAC_Handler` to `ETH_PRI_Q_0_Handler`
through the existing driver header; the definition is present, not excluded.

The versionable replay helper is [replay_sdk_profile.py](replay_sdk_profile.py).

## Replay one profile

Run from the CycloneTCP root. This command uses the downloaded SDKs, generating a fresh independent configuration:

```sh
python3 proof/frama-c/codebase/replay_sdk_profile.py \
  drivers/mac/stm32f4xx_eth_driver.c \
  --sdk-root proof/frama-c/codebase/out-dependency-search/sdks \
  --out proof/frama-c/codebase/out-sdk-f4-review --parse
```

An independent checkout can fetch just the SDK repositories needed for that profile:

```sh
python3 proof/frama-c/codebase/replay_sdk_profile.py \
  drivers/mac/stm32f4xx_eth_driver.c --fetch --parse \
  --out proof/frama-c/codebase/out-sdk-f4-review
```

`--fetch` obtains pinned Git revisions in the ignored `out-sdk-cache/` directory;
it does not install system packages or modify existing SDK checkouts. Omit it to
use an existing `--sdk-root`. `--list` lists tested profiles. Output directories
must be new. The helper checks recorded tool versions, selected source/config
hashes, Common revision and SDK revisions, regenerates the feature configuration,
and writes `native-command.txt`, `parse-command.txt`, logs and `result.json`.
It uses the current surrounding checkout; this is not a full proof-input snapshot
validator. The recorded versions are GCC 14.2.0 and Frama-C 33.0 (Arsenic).

The existing local raw commands can also be replayed directly while their paths
remain present:

```sh
sh proof/frama-c/codebase/out-dependency-search/checks/drivers__mac__stm32f4xx_eth_driver.c/native-command.txt
sh proof/frama-c/codebase/out-dependency-search/checks/drivers__mac__stm32f4xx_eth_driver.c/parse-command.txt
```

## What the successful profiles require

| Family | Files / functions | Concrete settings |
|---|---:|---|
| ST CMSIS/HAL | 8 / 120 | F107xC, F207xx, F407xx, F767xx, H563xx, H743xx, H7S7xx, N657xx; device/HAL include roots and copied HAL configuration templates |
| ST USB middleware | 4 / 42 | `Core/Inc`, F407 profile; vendor USB configuration template with its placeholder include specialized to `stm32f4xx_hal.h` |
| NXP MCUX | 15 / 225 | LPC54628, MK64F12, MKV58F24, RT1021/1042/1052/1062/1166/1176, MCXN547/947; matching `CPU_*`, core, GPIO/IOMUXC/PORT and common include paths |
| Microchip device packs | 9 / 126 | SAME53/54/70, SAMV71, SAM9X60, PIC32CK/CX/CZ; exact part macros in JSON |
| Microchip Softpack | 5 / 70 | SAMA5D2/3/4; ARMv7A, peripheral/AIC settings, genuine barrier and interrupt headers |
| Infineon XMC | 4 / 60 | XMC4400/4500/4700/4800 headers and CMSIS Core |
| GigaDevice | 4 / 60 | E50x/F20x/F30x/F4xx; connectivity-line/device flags, real peripheral/library templates |
| Nuvoton | 3 / 44 | M480, M460, NUC472/442 BSPs |
| Artery | 1 / 15 | AT32F407VGT7 and `USE_STDPERIPH_DRIVER`, vendor CMSIS/drivers/template paths |
| Silicon Labs | 1 / 14 | EFM32GG11B820F2048GL192 and emlib/common/CMSIS headers |
| PPP HDLC | 1 / 16 | `stdint.h` followed by real ARM CMSIS `cmsis_gcc.h`; actual interrupt instructions remain |

Linux case aliases are symlinks to unchanged vendor files: `xmc4400.h` →
`XMC4400.h` (likewise 4500/4700/4800), `m480.h` → `M480.h`, and
`nuc472_442.h` → `NUC472_442.h`. Softpack's `asm` spelling is mapped to
`__asm__` under strict C11; instruction bodies are retained. The complete paths,
copy recipes and device flags are in JSON, not implicit environment variables.

## Target ABI and proof limitations

GCC runs with `-fsyntax-only`: no target instructions are assembled, nothing is
linked, and no executable is run. Frama-C retains the existing `x86_64` machine
setting and the local string model without `non_escaping`. Device and architecture
macros select SDK definitions; they do not change the host's data layout.

The installed Frama-C has no ready Cortex-M, Cortex-A32 or embedded RISC-V machine
description. Host pointer-to-32-bit-address warnings, assembly memory-clobber
assumptions, undeclared `__builtin_clz`, byte-swap builtins and ignored attributes
remain visible. Real target verification needs an appropriate machine description
and contracts/models for MMIO validity, DMA ownership, interrupt state, barriers
and caches. No resulting parse should be promoted to a full-contract proof.
Alternate board, compiler and device branches are not all covered by one profile.

## Remaining dependencies

Five tested files advanced beyond their original missing-header errors:

- **AM243x/AM64x (2 files / 44 functions):** real CPSW headers are in
  `sdks/mcupsdk-core/source/networking/enet/hw_include/`; Enet LLD APIs are in
  `sdks/mcupsdk-enet-lld/`. The remaining error is `enet_soc_cfg.h`. Use a matching
  [TI SDK manifest](https://github.com/TexasInstruments/mcupsdk-core),
  [Enet LLD](https://github.com/TexasInstruments/mcupsdk-enet-lld), SoC/core and
  generated SysConfig/network configuration.
- **PolarFire (2 / 28):** `sdks/polarfire-platform/mpfs_hal/common/mss_plic.h`
  exists. After enabling real RISC-V definitions, the driver expects
  `MAC0_INT_PLIC`/`MAC1_INT_PLIC`, absent in this revision. A compatible
  [platform revision](https://github.com/polarfire-soc/platform) and FPGA-generated
  hardware configuration remain necessary.
- **WF200 (1 / 12):** Gecko SDK supplies `sl_wfx.h` and host APIs, but its selected
  host header requires Micrium `kernel/include/os.h`. The matching host/RTOS port
  must be selected; no no-op synchronization replacement was introduced.

The other 81 files lack a complete tested environment. Supplier/package mapping:

| Remaining family | Files / functions | Acquisition/configuration direction |
|---|---:|---|
| NXP | 17 / 269 | [Legacy LPC packages](https://www.nxp.com/design/design-center/software/development-software/mcuxpresso-software-and-tools-/lpcopen-libraries-and-examples%3ALPC-OPEN-LIBRARIES?tid=vanEXAMPLES); matching i.MX6UL/K70/ColdFire, MCXE/S32/MPC SDKs and CPU/compiler settings |
| TI | 11 / 187 | Above two profiles; TivaWare/StellarisWare, C2000Ware, MSP432E, StarterWare and Hercules HALCoGen for the other families |
| Renesas | 11 / 176 | [RA FSP](https://github.com/renesas/fsp), [Synergy SSP](https://www.renesas.com/en/software-tool/renesas-synergy-software-package-ssp?prerender=1), generated BSP/IRQ settings; compiler-specific RX/RZ register headers |
| Wi-Fi / ESP | 10 / 118 | [ESP-IDF](https://github.com/espressif/esp-idf), target `sdkconfig.h`/RTOS/compiler; matching [Microchip wireless](https://github.com/Microchip-MPLAB-Harmony/wireless_wifi), Gecko, BCM43362, CC33xx, ESP8266 and MRF24WG host-port revisions |
| Analog Devices | 7 / 110 | [CrossCore](https://www.analog.com/en/resources/evaluation-hardware-and-software/embedded-development-software/adswt-cces.html?order=1) processor/core headers and interrupt ABI |
| ST | 6 / 92 | STM32C5 HAL2 and MP13/MP1/MP2 CMSIS/HAL; [CubeMP13](https://github.com/STMicroelectronics/STM32CubeMP13) is a concrete untested candidate |
| Microchip SAM/PIC | 6 / 86 | Older SAM3X/SAM4E/SAM7X/SAM9263 ASF/Softpack; PIC32MX/MZ XC32/device packs and MIPS conventions |
| Microchip FPGA | 4 / 59 | PolarFire above; SmartFusion/SmartFusion2 HAL and generated FPGA configuration |
| GigaDevice | 3 / 45 | GD32F5xx/H7xx packages from the [official SDK catalog](https://github.com/GigaDevice-GD32-MCU/GD32-MCU-SDK) |
| Infineon TriCore | 2 / 29 | [AURIX iLLD](https://github.com/Infineon/illd_release_tc3x), compiler-specific `machine/intrinsics.h` and register/interrupt semantics |
| Nuvoton | 1 / 14 | Matching M5531 BSP/device support |
| Other legacy / target | 8 / 117 | [Geehy APM32F4 SDK](https://github.com/GeehySemi/APM32F4xx_SDK), [AMD Zynq headers](https://github.com/Xilinx/embeddedsw/blob/master/XilinxProcessorIPLib/drivers/emacps/src/xemacps_hw.h); older Cortus APS3, AVR32, FM3/FM4 and STR912 SDK/toolchains |

All 34 downloaded repositories were publicly accessible without authentication.
Original licenses remain with the SDKs; no SDK source trees are proposed for
vendoring. Synergy's current official download page requires login; CrossCore has
licensed toolchain distributions. Such packages remain acquisition candidates,
not falsely reported as available or tested.
