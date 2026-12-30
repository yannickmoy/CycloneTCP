#include <stdint.h>
#include <limits.h>
#include <stdlib.h>
#include <stdio.h>
#include <string.h>
#include "core/net.h"
#include "tftp/tftp_client_misc.h"
_Static_assert(sizeof(size_t)==8 && SIZE_MAX==UINT64_MAX && CHAR_BIT==8, "measured LP64 witness");
int main(void)
{
   TftpClientContext context = {0};
   size_t count = 0;
   context.state = TFTP_CLIENT_STATE_DATA;
   context.inDataLen = 16;
   memset(context.inPacket + sizeof(TftpDataPacket), 0xFF, 16);
   error_t error = tftpClientReadFile(&context, &count, sizeof count, &count, 0);
   printf("error=%d count=%zu pos=%zu\n", error, count, context.inDataPos);
   if(error != NO_ERROR || count != sizeof count || context.inDataPos != sizeof count)
      abort();
   return 0;
}
