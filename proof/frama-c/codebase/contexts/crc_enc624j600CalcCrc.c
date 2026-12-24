/* SPDX-License-Identifier: GPL-2.0-or-later */
#include "drivers/eth/enc624j600_driver.c"
#define PROOF_CRC enc624j600CalcCrc
#include "proof/frama-c/codebase/contexts/crc_initialized64.h"
