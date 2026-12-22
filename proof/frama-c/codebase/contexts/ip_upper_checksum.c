/* SPDX-License-Identifier: GPL-2.0-or-later */
#include "core/ip.c"
#include "__fc_builtin.h"

void proofEvaGeneratedEntry(size_t offset, size_t length)
{
   uint32_t words[384];
   if(offset > 3 || length > sizeof(words)-offset) return;
   Frama_C_make_unknown((char *)words, sizeof(words));
   uint32_t header[10];
   Frama_C_make_unknown((char *)header, sizeof(header));
   size_t headerLength = Frama_C_interval(0, sizeof(header));
   (void) ipCalcUpperLayerChecksum(header, headerLength, (uint8_t *)words+offset, length);
}
