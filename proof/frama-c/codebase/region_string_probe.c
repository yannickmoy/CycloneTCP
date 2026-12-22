/* SPDX-License-Identifier: GPL-2.0-or-later */
/* Diagnostic for Frama-C 33 Region; not production code or proof evidence
 * for ipv4DropMulticastAddr. See IPV4_DROP_REGION.md for replay commands. */
#ifdef INCLUDE_STRING_MODEL
#include <string.h>
#endif

/*@ assigns \nothing; ensures \result == value; */
int regionProbe(int value)
{
   return value;
}
