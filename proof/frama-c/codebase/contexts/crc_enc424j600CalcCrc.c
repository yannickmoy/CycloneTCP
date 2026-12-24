/* SPDX-License-Identifier: GPL-2.0-or-later */
#include "drivers/eth/enc424j600_driver.c"
#define PROOF_CRC enc424j600CalcCrc
#include "proof/frama-c/codebase/contexts/crc_initialized64.h"
