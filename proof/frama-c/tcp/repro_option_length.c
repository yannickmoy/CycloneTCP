/* SPDX-License-Identifier: GPL-2.0-or-later
 * Negative test, deliberately OUTSIDE tcpAddOption's length precondition.
 * Expected result with AddressSanitizer: heap-buffer-overflow.
 * Not part of the proof harness and never linked into CycloneTCP.
 */
#include "core/net.h"
#include "core/tcp_misc.h"
#include <stdlib.h>

int main(void)
{
   TcpHeader *segment = calloc(1, TCP_MAX_HEADER_LENGTH);
   if(segment == NULL) return 1;
   segment->dataOffset = 15;
   tcpAddOption(segment, TCP_OPTION_MAX_SEGMENT_SIZE, NULL, 254);
   free(segment);
   return 0;
}
