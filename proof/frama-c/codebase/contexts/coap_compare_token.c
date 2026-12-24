/* SPDX-License-Identifier: GPL-2.0-or-later */
/* Analysis storage for a flexible-array header and every four-bit token length.
 * Distinct buffers and a same-pointer call; shifted overlaps are not covered. */
#include "coap/coap_message.c"
#include "__fc_builtin.h"

void proofEvaGeneratedEntry(void)
{
   uint8_t first[sizeof(CoapMessageHeader) + 15];
   uint8_t second[sizeof(CoapMessageHeader) + 15];
   Frama_C_make_unknown((char *)first, sizeof(first));
   Frama_C_make_unknown((char *)second, sizeof(second));

   const CoapMessageHeader *header1 = (const CoapMessageHeader *)first;
   const CoapMessageHeader *header2 = (const CoapMessageHeader *)second;
   (void)coapCompareToken(header1, header2);
   (void)coapCompareToken(header1, header1);
}
