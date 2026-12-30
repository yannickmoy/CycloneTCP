#include <stdint.h>
#include <limits.h>
#include <stdlib.h>
#include <stdio.h>
#include <string.h>
#include "core/net.h"
#include "tftp/tftp_client_misc.h"
_Static_assert(sizeof(size_t)==8 && SIZE_MAX==UINT64_MAX && CHAR_BIT==8, "measured LP64 regression");
int main(void)
{
   unsigned checks=0;
   const unsigned patterns[]={0,1,7,255};
   for(unsigned p=0;p<4;p++) for(size_t size=0;size<=sizeof(size_t);size++)
   {
      TftpClientContext context={0};
      size_t count=123;
      context.state=TFTP_CLIENT_STATE_DATA;
      context.inDataLen=16;
      memset(context.inPacket+sizeof(TftpDataPacket), patterns[p],16);
      error_t error=tftpClientReadFile(&context,&count,size,&count,0);
      if(error!=NO_ERROR||count!=size||context.inDataPos!=size||context.state!=TFTP_CLIENT_STATE_DATA)
         abort();
      checks++;
   }
   printf("alias_capacity_checks=%u\n",checks);
   return 0;
}
