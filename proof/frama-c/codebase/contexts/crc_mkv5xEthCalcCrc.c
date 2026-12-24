/* SPDX-License-Identifier: GPL-2.0-or-later */
#include "drivers/mac/mkv5x_eth_driver.c"
#define PROOF_CRC mkv5xEthCalcCrc
#include "proof/frama-c/codebase/contexts/crc_initialized64.h"
