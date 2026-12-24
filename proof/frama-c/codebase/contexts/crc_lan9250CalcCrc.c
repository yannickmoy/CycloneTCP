/* SPDX-License-Identifier: GPL-2.0-or-later */
#include "drivers/eth/lan9250_driver.c"
#define PROOF_CRC lan9250CalcCrc
#include "proof/frama-c/codebase/contexts/crc_initialized64.h"
