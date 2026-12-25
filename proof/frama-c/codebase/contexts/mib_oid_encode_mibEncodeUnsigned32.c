#include "mibs/mib_common.c"
#include <__fc_builtin.h>
#include <stdint.h>
_Static_assert(sizeof(size_t)==8 && sizeof(uint_t)==4,"Reviewed integer layouts");
void proofEvaGeneratedEntry(void) {
 uint8_t out[7];size_t pos=1;uint32_t value=(uint32_t)Frama_C_unsigned_long_long_interval(0,4294967295ULL);
 error_t error;
 if(value<128U) error=mibEncodeUnsigned32(out,6,&pos,value);
 else if(value<16384U) error=mibEncodeUnsigned32(out,6,&pos,value);
 else if(value<2097152U) error=mibEncodeUnsigned32(out,6,&pos,value);
 else if(value<268435456U) error=mibEncodeUnsigned32(out,6,&pos,value);
 else error=mibEncodeUnsigned32(out,6,&pos,value);
 /*@ assert success: error==NO_ERROR && pos==1+mibOidSubIdLength(value); */
 /*@ assert initialized_output: \initialized(out+(1..pos-1)); */
 /*@ assert prefix_unwritten: !\initialized(out+0); */
 /*@ assert suffix_unwritten: !\initialized(out+6); */
 /*@ assert encoded_bytes: \forall integer k; 0<=k<mibOidSubIdLength(value) ==> out[1+k]==(((value>>(7*(mibOidSubIdLength(value)-k-1)))&127)|(k+1<mibOidSubIdLength(value)?128:0)); */
 pos=0;error=mibEncodeUnsigned32(NULL,0,&pos,value);
 /*@ assert insufficient: error==ERROR_BUFFER_OVERFLOW && pos==0; */
 pos=SIZE_MAX-5;error=mibEncodeUnsigned32(NULL,0,&pos,value);
 /*@ assert large_error: error==ERROR_BUFFER_OVERFLOW && pos==SIZE_MAX-5; */
 const size_t readonly=0;error=mibEncodeUnsigned32(out+7,0,(size_t *)&readonly,value);
 /*@ assert readonly_error: error==ERROR_BUFFER_OVERFLOW && readonly==0; */
 pos=SIZE_MAX;error=mibEncodeUnsigned32(NULL,0,&pos,128);
 /*@ assert wrapped_but_rejected: error==ERROR_BUFFER_OVERFLOW && pos==SIZE_MAX; */
 pos=2;error=mibEncodeUnsigned32(out,7,&pos,0);
 /*@ assert zero_encoded: error==NO_ERROR && pos==3 && out[2]==0; */
}
