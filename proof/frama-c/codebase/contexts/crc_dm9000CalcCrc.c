/* SPDX-License-Identifier: GPL-2.0-or-later */
#include "drivers/eth/dm9000_driver.c"
#define PROOF_CRC dm9000CalcCrc
#include "proof/frama-c/codebase/contexts/crc_initialized64.h"
