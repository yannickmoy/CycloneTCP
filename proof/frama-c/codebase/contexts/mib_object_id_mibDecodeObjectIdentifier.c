#include "mibs/mib_common.c"
#include <__fc_builtin.h>
#include <stdint.h>
void proofEvaGeneratedEntry(void) {
 {uint8_t in[5]={3,1,8,129,0},out[4];out[3]=91;size_t pos=0,len;error_t e=mibDecodeObjectIdentifier(in,5,&pos,out,3,&len,0);
 /*@ assert actual_decoded: e==NO_ERROR && pos==5 && len==3 && out[0]==40 && out[1]==129 && out[2]==0 && out[3]==91; */ }
 {uint8_t in[2]={1,8},out[1];size_t pos=0,len;error_t e=mibDecodeObjectIdentifier(in,2,&pos,out,1,&len,1);
 /*@ assert implied: e==NO_ERROR && pos==2 && len==1 && out[0]==40; */ }
 {uint8_t in[1]={0};size_t pos=0,len;error_t e=mibDecodeObjectIdentifier(in,1,&pos,NULL,0,&len,0);
 /*@ assert zero_nodes: e==NO_ERROR && pos==1 && len==0; */ }
 {static const size_t pos=SIZE_MAX;size_t len;error_t e=mibDecodeObjectIdentifier(NULL,0,(size_t *)&pos,NULL,SIZE_MAX,&len,-1);
 /*@ assert empty: e==NO_ERROR && pos==SIZE_MAX && len==0; */ }
 {size_t alias;error_t e=mibDecodeObjectIdentifier(NULL,0,&alias,NULL,0,&alias,1);
 /*@ assert alias_initialization: e==NO_ERROR && alias==0; */ }
 {uint8_t in[1]={0};size_t alias;error_t e=mibDecodeObjectIdentifier(in,1,&alias,NULL,0,&alias,0);
 /*@ assert alias_result_length: e==NO_ERROR && alias==1; */ }
 {static const uint8_t in[1]={128};static const size_t pos=0;size_t len=99;error_t e=mibDecodeObjectIdentifier(in,1,(size_t *)&pos,NULL,SIZE_MAX,&len,0);
 /*@ assert readonly_malformed: e==ERROR_INVALID_SYNTAX && pos==0 && len==0; */ }
 {uint8_t in[2]={1,7};size_t pos=0,len;error_t e=mibDecodeObjectIdentifier(in,2,&pos,NULL,0,&len,0);
 /*@ assert bad_first: e==ERROR_INVALID_SYNTAX && pos==2 && len==0; */ }
 {uint8_t in[3]={2,1,40},out[1];size_t pos=0,len;error_t e=mibDecodeObjectIdentifier(in,3,&pos,out,1,&len,0);
 /*@ assert bad_second: e==ERROR_INVALID_SYNTAX && pos==3 && len==1 && out[0]==40; */ }
 {uint8_t in[1]={1};size_t pos=0,len;error_t e=mibDecodeObjectIdentifier(in,1,&pos,NULL,0,&len,1);
 /*@ assert no_capacity: e==ERROR_BUFFER_OVERFLOW && pos==1 && len==0; */ }
}
