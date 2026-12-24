/* SPDX-License-Identifier: GPL-2.0-or-later */
#include "drivers/eth/enc28j60_driver.c"
#define PROOF_CRC enc28j60CalcCrc
#include "proof/frama-c/codebase/contexts/crc_initialized64.h"
