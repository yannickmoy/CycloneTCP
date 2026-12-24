/* SPDX-License-Identifier: GPL-2.0-or-later */
#include "drivers/eth/adin1110_driver.c"
#define PROOF_CRC adin1110CalcCrc
#include "proof/frama-c/codebase/contexts/crc_initialized64.h"
