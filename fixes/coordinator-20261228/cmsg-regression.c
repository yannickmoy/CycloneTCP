#include "core/net.h"
#include "core/bsd_socket.h"
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
int main(void)
{
   union { CMSGHDR align; uint8_t bytes[128]; } storage;
   struct msghdr msg; memset(&msg, 0, sizeof(msg));
   msg.msg_control = storage.bytes;
   const size_t alignment = _Alignof(CMSGHDR);
   _Static_assert(_Alignof(CMSGHDR) == sizeof(size_t), "recorded ancillary ABI");
   unsigned calls = 0;
   for(size_t offset = 0; offset <= 64; offset += alignment)
   for(size_t length = 0; length <= 80; length++)
   for(size_t capacity = offset; capacity <= 128; capacity++)
   {
      CMSGHDR *current = (CMSGHDR *)(storage.bytes + offset);
      current->cmsg_len = length; msg.msg_controllen = capacity;
      CMSGHDR *next = socketCmsgNextHdr(&msg, current);
      size_t step = ((length + alignment - 1) / alignment) * alignment;
      if(length >= sizeof(CMSGHDR) && offset + step + sizeof(CMSGHDR) <= capacity)
      {
         assert(next == (CMSGHDR *)(storage.bytes + offset + step));
         assert((uintptr_t)next % alignment == 0);
      }
      else assert(next == NULL);
      calls++;
   }
   for(unsigned k = 0; k < sizeof(size_t); k++)
   {
      storage.align.cmsg_len = SIZE_MAX - k; msg.msg_controllen = SIZE_MAX;
      assert(socketCmsgNextHdr(&msg, &storage.align) == NULL); calls++;
   }
   assert(socketCmsgNextHdr(NULL, NULL) == NULL);
   printf("Ancillary header regression calls=%u\n", calls + 1);
}
