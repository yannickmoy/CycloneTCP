/* SPDX-License-Identifier: GPL-2.0-or-later */
#include "core/ip.c"
#include "__fc_builtin.h"

void proofEvaGeneratedEntry(size_t offset, size_t length)
{
   uint32_t words[384];
   if(offset > 3 || length > sizeof(words)-offset) return;
   Frama_C_make_unknown((char *)words, sizeof(words));
   (void) ipCalcChecksum((uint8_t *)words+offset, length);
}
