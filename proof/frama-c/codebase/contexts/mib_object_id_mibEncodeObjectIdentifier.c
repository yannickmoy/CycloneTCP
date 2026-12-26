#include "mibs/mib_common.c"
#include <__fc_builtin.h>
#include <stdint.h>
void proofEvaGeneratedEntry(void) {
 uint8_t first=(uint8_t)Frama_C_interval(0,255);
 {uint8_t in[1]={first},out[4];out[3]=91;size_t pos=0;error_t e=mibEncodeObjectIdentifier(out,3,&pos,in,1,0);
 /*@ assert full: e==NO_ERROR && pos==3 && out[0]==2 && out[1]==first/40 && out[2]==first%40 && out[3]==91; */ }
 {uint8_t in[3]={48,129,0},out[6];out[5]=91;size_t pos=0;error_t e=mibEncodeObjectIdentifier(out,5,&pos,in,3,0);
 /*@ assert tail: e==NO_ERROR && pos==5 && out[0]==3 && out[1]==1 && out[2]==8 && out[3]==129 && out[4]==0 && out[5]==91; */ }
 {uint8_t in[2]={48,5},out[3];size_t pos=0;error_t e=mibEncodeObjectIdentifier(out,3,&pos,in,2,1);
 /*@ assert implied: e==NO_ERROR && pos==3 && out[0]==1 && out[1]==8 && out[2]==5; */ }
 {uint8_t out[1];size_t pos=0;error_t e=mibEncodeObjectIdentifier(out,1,&pos,NULL,0,0);
 /*@ assert explicit_empty: e==NO_ERROR && pos==1 && out[0]==0; */ }
 {error_t e=mibEncodeObjectIdentifier(NULL,SIZE_MAX,NULL,NULL,0,-1); /*@ assert implied_empty: e==NO_ERROR; */ }
 {static const size_t pos=0;error_t e=mibEncodeObjectIdentifier(NULL,0,(size_t *)&pos,NULL,1,0);
 /*@ assert no_source_read: e==ERROR_BUFFER_OVERFLOW && pos==0; */ }
 {uint8_t in[2];in[1]=128;error_t e=mibEncodeObjectIdentifier(NULL,SIZE_MAX,NULL,in,2,0);
 /*@ assert no_cursor_or_first_read: e==ERROR_INVALID_SYNTAX && !\initialized(in+0); */ }
 {uint8_t in[1]={48},out[2]={91,92};size_t pos=0;error_t e=mibEncodeObjectIdentifier(out,1,&pos,in,1,1);
 /*@ assert partial: e==ERROR_BUFFER_OVERFLOW && pos==1 && out[0]==1 && out[1]==92; */ }
}
