/* Native regression of the actual core/bsd_socket_misc.c body (ASan + UBSan). */
#include "core/net.h"
#include "core/bsd_socket.h"
#include "core/bsd_socket_misc.h"
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define CHECK(c) do { calls++; if(!(c)) { printf("FAILED line %d\n", __LINE__); return 1; } } while(0)
static unsigned long calls;
int main(void)
{
   static const size_t hostile[] = {SIZE_MAX, SIZE_MAX - 1, SIZE_MAX - 6, SIZE_MAX - 7, SIZE_MAX - 8, (size_t) 1 << 63};
   MSGHDR msg = {0};
   size_t total, offset, length, i;
   CHECK(CMSG_FIRSTHDR(NULL) == NULL);
   CHECK(CMSG_NXTHDR(NULL, NULL) == NULL);
   for(total = 0; total <= 128; total++)
   {
      //Exact allocation, so that ASan detects a one-byte overrun
      uint8_t *buffer = malloc(total ? total : 1);
      memset(buffer, 0, total);
      msg.msg_control = buffer; msg.msg_controllen = total;
      CHECK(CMSG_FIRSTHDR(&msg) == (total >= sizeof(CMSGHDR) ? (CMSGHDR *) buffer : NULL));
      for(offset = 0; offset + sizeof(CMSGHDR) <= total; offset += sizeof(size_t))
      {
         CMSGHDR *cmsg = (CMSGHDR *) (buffer + offset);
         for(length = 0; length <= total + 9 + 6; length++)
         {
            size_t len = length <= total + 9 ? length : hostile[length - total - 10];
            size_t step = len / 8 * 8 + (len % 8 ? 8 : 0);
            int expected = len >= sizeof(CMSGHDR) && len <= total && offset + step + sizeof(CMSGHDR) <= total;
            cmsg->cmsg_len = len;
            CMSGHDR *next = CMSG_NXTHDR(&msg, cmsg);
            CHECK(next == (expected ? (CMSGHDR *) (buffer + offset + step) : NULL));
            if(next) { CHECK(next->cmsg_level == 0 && (uint8_t *) next > (uint8_t *) cmsg); }
         }
         cmsg->cmsg_len = 0;
      }
      free(buffer);
   }
   for(i = 0; i < 200000; i++)
   {
      //Random operation sequences against a reference membership table
      fd_set *set = malloc(sizeof(fd_set)); int in[12] = {0}; int n = 0, k, op;
      FD_ZERO(set);
      for(op = 0; op < 16; op++)
      {
         int s = rand() % 12;
         if(rand() % 3) { if(!in[s] && n < FD_SETSIZE) { in[s] = 1; n++; } FD_SET(s, set); }
         else { if(in[s]) { in[s] = 0; n--; } FD_CLR(s, set); }
         CHECK(set->fd_count == n);
      }
      for(k = 0; k < 12; k++) CHECK(!!FD_ISSET(k, set) == in[k]);
      free(set);
   }
   {
      Socket *socket = calloc(1, sizeof(Socket)); unsigned e;
      socketSetErrnoCode(NULL, 5); socketTranslateErrorCode(NULL, ERROR_TIMEOUT);
      socketSetErrnoCode(socket, UINT32_MAX); CHECK(socket->errnoCode == -1);
      for(e = 0; e < 1000; e++)
      {
         socketTranslateErrorCode(socket, (error_t) e);
         CHECK((socket->errnoCode == 0) == (e == NO_ERROR));
      }
      free(socket);
   }
   printf("OK %lu checks\n", calls);
   return 0;
}
