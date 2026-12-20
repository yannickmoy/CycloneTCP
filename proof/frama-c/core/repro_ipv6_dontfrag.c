/* SPDX-License-Identifier: GPL-2.0-or-later
 * Negative test with valid API arguments. Eva must report an uninitialized
 * return value from socketSetIpv6DontFragOption in the IPv6-enabled profile.
 */
#include "core/net.h"
#include "core/bsd_socket.h"
#include "core/bsd_socket_options.h"
int main(void)
{
   Socket s = {0};
   int_t enabled = 1;
   return socketSetIpv6DontFragOption(&s, &enabled, sizeof(enabled));
}
