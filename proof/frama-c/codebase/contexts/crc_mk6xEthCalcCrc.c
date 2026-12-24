/* SPDX-License-Identifier: GPL-2.0-or-later */
#include "drivers/mac/mk6x_eth_driver.c"
#define PROOF_CRC mk6xEthCalcCrc
#include "proof/frama-c/codebase/contexts/crc_initialized64.h"
