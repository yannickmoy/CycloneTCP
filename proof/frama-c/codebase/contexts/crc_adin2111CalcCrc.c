/* SPDX-License-Identifier: GPL-2.0-or-later */
#include "drivers/switch/adin2111_driver.c"
#define PROOF_CRC adin2111CalcCrc
#include "proof/frama-c/codebase/contexts/crc_initialized64.h"
