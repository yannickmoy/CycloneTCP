/* SPDX-License-Identifier: GPL-2.0-or-later */
/* Proof-only caller: check that the new separation preconditions admit null
 * interface/error-path calls, with null and writable output pointers.
 * This verifies call-site preconditions, not the getters' return values. */
#include "core/net.h"
#include "ipv6/ipv6.h"

/*@
   requires \initialized(&IPV6_UNSPECIFIED_ADDR);
   assigns \nothing;
*/
void proofIpv6GetterNullCalls(void)
{
   Ipv6Addr addr;
   (void) ipv6GetAnycastAddr(NULL, 0, NULL);
   (void) ipv6GetAnycastAddr(NULL, 0, &addr);
   (void) ipv6GetDnsServer(NULL, 0, NULL);
   (void) ipv6GetDnsServer(NULL, 0, &addr);
}
