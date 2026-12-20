/* SPDX-License-Identifier: GPL-2.0-or-later */
#include "core/net.h"
#include "core/bsd_socket.h"
#include "core/bsd_socket_options.h"
#include "core/tcp_misc.h"
#include <assert.h>
#include <stdlib.h>
#include <string.h>

static void ipv6(void)
{
   Socket s = {0};
   int_t v;
   for(v = 0; v <= 1; v++)
   {
      assert(socketSetIpv6DontFragOption(&s, &v, sizeof(v)) == SOCKET_SUCCESS);
      assert(!!(s.options & SOCKET_OPTION_IPV6_DONT_FRAG) == v);
   }
   assert(socketSetIpv6DontFragOption(&s, &v, 0) == SOCKET_ERROR);
   assert(s.errnoCode == EFAULT);
}

static void keepAlive(void)
{
   int_t values[] = {INT32_MIN, -1, 0, 1, INT32_MAX / 1000,
      INT32_MAX / 1000 + 1, INT32_MAX};
   Socket s = {0};
   for(size_t i = 0; i < sizeof(values) / sizeof(values[0]); i++)
   {
      int_t v = values[i];
      int_t expected = v < 0 || v > INT32_MAX / 1000 ? SOCKET_ERROR : SOCKET_SUCCESS;
      s.keepAliveIdle = 77; s.keepAliveInterval = 77;
      assert(socketSetTcpKeepIdleOption(&s, &v, sizeof(v)) == expected);
      assert(socketSetTcpKeepIntvlOption(&s, &v, sizeof(v)) == expected);
      if(expected == SOCKET_SUCCESS)
      {
         assert(s.keepAliveIdle == (uint32_t) v * 1000);
         assert(s.keepAliveInterval == (uint32_t) v * 1000);
      }
      else
      {
         assert(s.errnoCode == EINVAL);
         assert(s.keepAliveIdle == 77 && s.keepAliveInterval == 77);
      }
   }
}

static void timeouts(void)
{
   NetContext context = {0};
   Socket s = {0}; s.netContext = &context;
   struct timeval values[] = {{-1, 0}, {0, -1}, {0, 1000000}, {INT32_MAX, 0},
      {2147483, 648000}, {2147483, 647999}, {0, 0}, {0, 1}, {1, 999999}};
   for(size_t i = 0; i < sizeof(values) / sizeof(values[0]); i++)
   {
      struct timeval *v = &values[i];
      int64_t total = (int64_t) v->tv_sec * 1000 + v->tv_usec / 1000;
      int_t expected = v->tv_sec < 0 || v->tv_usec < 0 || v->tv_usec >= 1000000 || total > INT32_MAX ? SOCKET_ERROR : SOCKET_SUCCESS;
      for(int which = 0; which < 2; which++)
      {
         s.timeout = 77;
         int_t ret = which ? socketSetSoRcvTimeoOption(&s, v, sizeof(*v)) :
            socketSetSoSndTimeoOption(&s, v, sizeof(*v));
         assert(ret == expected);
         if(ret == SOCKET_ERROR) { assert(s.errnoCode == EINVAL); assert(s.timeout == 77); }
         else assert(s.timeout == ((!v->tv_sec && !v->tv_usec) ? INFINITE_DELAY : (systime_t)total));
      }
   }
}

static void options(void)
{
   for(unsigned offset = 5; offset <= 15; offset++)
   {
      for(unsigned length = 0; length <= 255; length++)
      {
         TcpHeader *segment = calloc(1, TCP_MAX_HEADER_LENGTH);
         assert(segment != NULL);
         segment->dataOffset = offset;
         uint8_t before[TCP_MAX_HEADER_LENGTH]; memcpy(before, segment, sizeof(before));
         uint8_t *value = length ? malloc(length) : NULL;
         if(length) { assert(value != NULL); memset(value, 0xa5, length); }
         error_t ret = tcpAddOption(segment, 2, value, length);
         if(offset * 4 + length + sizeof(TcpOption) > TCP_MAX_HEADER_LENGTH)
         { assert(ret == ERROR_FAILURE); assert(memcmp(before, segment, sizeof(before)) == 0); }
         else { assert(ret == NO_ERROR); assert(segment->dataOffset <= 15); }
         free(value); free(segment);
      }
   }
}
int main(int argc, char **argv)
{
   assert(argc == 2);
   switch(atoi(argv[1])) { case 0: ipv6(); break; case 1: keepAlive(); break;
      case 2: timeouts(); break; case 3: options(); break; default: return 2; }
   return 0;
}
