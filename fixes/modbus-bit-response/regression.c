#include <assert.h>
#include <limits.h>
#include "modbus/modbus_client.h"
#include "modbus/modbus_client_pdu.h"
static unsigned calls;
#define CHECK(x) assert(x)
typedef error_t (*Parser)(ModbusClientContext*,uint_t,uint8_t*);
int main(int argc,char **argv){assert(argc==2);Parser parsers[]={modbusClientParseReadCoilsResp,modbusClientParseReadDiscreteInputsResp};ModbusClientContext *c=calloc(1,sizeof(*c));CHECK(c);uint8_t out[253],before[253];for(unsigned f=0;f<2;f++){Parser parse=parsers[f];uint8_t code=(uint8_t)(f+1);
 if(!strcmp(argv[1],"ordinary")){for(uint_t q=0;q<65536;q++){size_t n=((uint64_t)q+7)/8;memset(out,0xa5,sizeof(out));memcpy(before,out,sizeof(out));c->responseAduLen=9+(n<=251?n:0);c->responseAdu[7]=code;c->responseAdu[8]=(uint8_t)(n<=251?n:0);for(size_t k=0;k<n&&k<251;k++)c->responseAdu[9+k]=(uint8_t)(q+k);error_t e=parse(c,q,out+1);calls++;if(n<=251){CHECK(e==NO_ERROR);for(size_t k=0;k<n;k++)CHECK(out[1+k]==(uint8_t)(q+k));CHECK(out[0]==0xa5);for(size_t k=n+1;k<sizeof(out);k++)CHECK(out[k]==0xa5);}else{CHECK(e==ERROR_INVALID_LENGTH);CHECK(memcmp(out,before,sizeof(out))==0);}}
 for(size_t n=1;n<=251;n++)for(unsigned pattern=0;pattern<256;pattern++){c->responseAduLen=9+n;c->responseAdu[7]=code;c->responseAdu[8]=(uint8_t)n;for(size_t k=0;k<n;k++)c->responseAdu[9+k]=(uint8_t)(pattern+k);memset(out,0xa5,sizeof(out));CHECK(parse(c,(uint_t)(n*8),out+1)==NO_ERROR);calls++;CHECK(out[0]==0xa5);for(size_t k=0;k<n;k++)CHECK(out[k+1]==(uint8_t)(pattern+k));for(size_t k=n+1;k<sizeof(out);k++)CHECK(out[k]==0xa5);}
 for(size_t n=0;n<9;n++){c->responseAduLen=n;CHECK(parse(c,UINT_MAX,NULL)==ERROR_INVALID_LENGTH);calls++;}c->responseAduLen=9;c->responseAdu[7]=0;CHECK(parse(c,UINT_MAX,NULL)==ERROR_INVALID_RESPONSE);calls++;c->responseAduLen=10;c->responseAdu[7]=code;c->responseAdu[8]=2;CHECK(parse(c,8,NULL)==ERROR_INVALID_LENGTH);calls++;
 for(unsigned k=7;k<=8;k++){c->responseAduLen=10;c->responseAdu[7]=code;c->responseAdu[8]=1;c->responseAdu[9]=0x5a;CHECK(parse(c,8,&c->responseAdu[k])==NO_ERROR);CHECK(c->responseAdu[k]==0x5a);calls++;}}
 else if(!strcmp(argv[1],"top7")){for(unsigned k=0;k<7;k++){uint_t q=UINT_MAX-6+k;c->responseAduLen=9;c->responseAdu[7]=code;c->responseAdu[8]=0;memset(out,0xa5,sizeof(out));CHECK(parse(c,q,out+sizeof(out))==ERROR_INVALID_LENGTH);calls++;for(size_t z=0;z<sizeof(out);z++)CHECK(out[z]==0xa5);}}
 else if(!strcmp(argv[1],"zero")){c->responseAduLen=9;c->responseAdu[7]=code;c->responseAdu[8]=0;memset(out,0xa5,sizeof(out));CHECK(parse(c,0,out+sizeof(out))==NO_ERROR);calls++;for(size_t z=0;z<sizeof(out);z++)CHECK(out[z]==0xa5);}
 else return 2;}
 free(c);printf("PASS %s actual_calls=%u\n",argv[1],calls);return 0;}
