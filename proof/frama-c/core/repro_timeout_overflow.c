/* SPDX-License-Identifier: GPL-2.0-or-later
 * Negative test: deliberately outside the annotated timeout range.
 * Expected: UBSan signed integer overflow in the unchanged setter.
 */
#include "core/net.h"
#include "core/bsd_socket.h"
#include "core/bsd_socket_options.h"
int main(void)
{
   Socket s = {0};
   int_t seconds = INT32_MAX;
   return socketSetTcpKeepIdleOption(&s, &seconds, sizeof(seconds));
}
