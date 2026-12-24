/* SPDX-License-Identifier: GPL-2.0-or-later */
#include "drivers/eth/ksz8851_driver.c"
#define PROOF_CRC ksz8851CalcCrc
#include "proof/frama-c/codebase/contexts/crc_initialized64.h"
