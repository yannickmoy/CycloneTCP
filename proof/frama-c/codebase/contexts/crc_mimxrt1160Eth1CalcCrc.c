/* SPDX-License-Identifier: GPL-2.0-or-later */
#include "drivers/mac/mimxrt1160_eth1_driver.c"
#define PROOF_CRC mimxrt1160Eth1CalcCrc
#include "proof/frama-c/codebase/contexts/crc_initialized64.h"
