#include "ipv4/ipv4_misc.c"
#include <__fc_builtin.h>
#include <stdint.h>
void proofEvaGeneratedEntry(void) {
 Ipv4Addr first=Frama_C_unsigned_long_long_interval(0,UINT32_MAX),second=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX);bool_t result;
 if(length==0)result=ipv4CompPrefix(first,second,length);
 else if(length<32)result=ipv4CompPrefix(first,second,length);
 else if(length==32)result=ipv4CompPrefix(first,second,length);
 else result=ipv4CompPrefix(first,second,length);
 /*@ assert zero: length==0 ==> result==TRUE; */
 /*@ assert partial: \let n = (0<length<32)?length:1; 0<length<32 ==> result==(((first & (uint32_t)HTONL((uint32_t)((1 << n)-1) << (32-n))) == (second & (uint32_t)HTONL((uint32_t)((1 << n)-1) << (32-n))))?TRUE:FALSE); */
 /*@ assert full: length==32 ==> result==((first==second)?TRUE:FALSE); */
 /*@ assert oversized: length>32 ==> result==FALSE; */
 result=ipv4CompPrefix(first,first,1);
 /*@ assert same_one: result==TRUE; */
 result=ipv4CompPrefix(first,first,31);
 /*@ assert same_thirty_one: result==TRUE; */
 result=ipv4CompPrefix(first,first,32);
 /*@ assert same_full: result==TRUE; */
 result=ipv4CompPrefix(first,first,SIZE_MAX);
 /*@ assert huge: result==FALSE; */
 result=ipv4CompPrefix(IPV4_ADDR(10,0,0,1),IPV4_ADDR(10,0,0,2),24);
 /*@ assert same_subnet: result==TRUE; */
 result=ipv4CompPrefix(IPV4_ADDR(10,0,0,1),IPV4_ADDR(11,0,0,1),8);
 /*@ assert different_subnet: result==FALSE; */
}
