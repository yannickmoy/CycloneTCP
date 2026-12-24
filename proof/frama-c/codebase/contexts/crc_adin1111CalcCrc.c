/* SPDX-License-Identifier: GPL-2.0-or-later */
#include "drivers/eth/adin1111_driver.c"
#define PROOF_CRC adin1111CalcCrc
#include "proof/frama-c/codebase/contexts/crc_initialized64.h"
