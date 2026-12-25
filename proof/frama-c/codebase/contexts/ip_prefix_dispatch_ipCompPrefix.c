#include "core/ip.c"
#include <__fc_builtin.h>
#include <stdint.h>
_Static_assert(IPV4_SUPPORT==ENABLED && IPV6_SUPPORT==ENABLED && sizeof(size_t)==8 && sizeof(Ipv6Addr)==16,"Reviewed dual-stack profile");
void proofEvaGeneratedEntry(void) {
 IpAddr a,b;size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX);
 a.length=0;b.length=0;
 bool_t result=ipCompPrefix(&a,&b,length);
 /*@ assert unspecified_false: result==FALSE; */
 /*@ assert unspecified_unwritten: !\initialized(&a.ipv4Addr) && !\initialized(&b.ipv4Addr); */
 a.length=sizeof(Ipv6Addr);b.length=sizeof(Ipv6Addr);
 result=ipCompPrefix(&a,&b,0);
 /*@ assert ipv6_zero: result==TRUE; */
 result=ipCompPrefix(&a,&b,SIZE_MAX);
 /*@ assert ipv6_huge: result==FALSE; */
 /*@ assert ipv6_unused_unwritten: !\initialized(&a.ipv6Addr.b[0]) && !\initialized(&b.ipv6Addr.b[0]); */
 a.ipv6Addr.b[0]=0;b.ipv6Addr.b[0]=128;
 result=ipCompPrefix(&a,&b,1);
 /*@ assert ipv6_first_bit: result==FALSE; */
 /*@ assert ipv6_suffix_unwritten: !\initialized(&a.ipv6Addr.b[1]) && !\initialized(&b.ipv6Addr.b[1]); */
 a.ipv6Addr.b[0]=Frama_C_interval(0,255);b.ipv6Addr.b[0]=Frama_C_interval(0,255);
 a.ipv6Addr.b[1]=Frama_C_interval(0,255);b.ipv6Addr.b[1]=Frama_C_interval(0,255);
 a.ipv6Addr.b[2]=Frama_C_interval(0,255);b.ipv6Addr.b[2]=Frama_C_interval(0,255);
 a.ipv6Addr.b[3]=Frama_C_interval(0,255);b.ipv6Addr.b[3]=Frama_C_interval(0,255);
 a.ipv6Addr.b[4]=Frama_C_interval(0,255);b.ipv6Addr.b[4]=Frama_C_interval(0,255);
 a.ipv6Addr.b[5]=Frama_C_interval(0,255);b.ipv6Addr.b[5]=Frama_C_interval(0,255);
 a.ipv6Addr.b[6]=Frama_C_interval(0,255);b.ipv6Addr.b[6]=Frama_C_interval(0,255);
 a.ipv6Addr.b[7]=Frama_C_interval(0,255);b.ipv6Addr.b[7]=Frama_C_interval(0,255);
 a.ipv6Addr.b[8]=Frama_C_interval(0,255);b.ipv6Addr.b[8]=Frama_C_interval(0,255);
 a.ipv6Addr.b[9]=Frama_C_interval(0,255);b.ipv6Addr.b[9]=Frama_C_interval(0,255);
 a.ipv6Addr.b[10]=Frama_C_interval(0,255);b.ipv6Addr.b[10]=Frama_C_interval(0,255);
 a.ipv6Addr.b[11]=Frama_C_interval(0,255);b.ipv6Addr.b[11]=Frama_C_interval(0,255);
 a.ipv6Addr.b[12]=Frama_C_interval(0,255);b.ipv6Addr.b[12]=Frama_C_interval(0,255);
 a.ipv6Addr.b[13]=Frama_C_interval(0,255);b.ipv6Addr.b[13]=Frama_C_interval(0,255);
 a.ipv6Addr.b[14]=Frama_C_interval(0,255);b.ipv6Addr.b[14]=Frama_C_interval(0,255);
 a.ipv6Addr.b[15]=Frama_C_interval(0,255);b.ipv6Addr.b[15]=Frama_C_interval(0,255);
 if(length==0)result=ipCompPrefix(&a,&b,length);
 else if(length<128)result=ipCompPrefix(&a,&b,length);
 else if(length==128)result=ipCompPrefix(&a,&b,length);
 else result=ipCompPrefix(&a,&b,length);
 /*@ assert ipv6_boolean: result==FALSE || result==TRUE; */
 /*@ assert ipv6_zero_general: length==0 ==> result==TRUE; */
 /*@ assert ipv6_oversized: length>128 ==> result==FALSE; */
 result=ipCompPrefix(&a,&a,128);
 /*@ assert ipv6_self: result==TRUE; */
 a.length=sizeof(Ipv4Addr);b.length=sizeof(Ipv4Addr);
 a.ipv4Addr=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 b.ipv4Addr=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 if(length==0)result=ipCompPrefix(&a,&b,length);
 else if(length<32)result=ipCompPrefix(&a,&b,length);
 else if(length==32)result=ipCompPrefix(&a,&b,length);
 else result=ipCompPrefix(&a,&b,length);
 /*@ assert ipv4_boolean: result==FALSE || result==TRUE; */
 /*@ assert ipv4_zero: length==0 ==> result==TRUE; */
 /*@ assert ipv4_oversized: length>32 ==> result==FALSE; */
 result=ipCompPrefix(&a,&a,32);
 /*@ assert ipv4_self: result==TRUE; */
 a.length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX);
 b.length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX);
 if(a.length<4)result=ipCompPrefix(&a,&b,length);
 else if(a.length==4) {
   if(b.length<4)result=ipCompPrefix(&a,&b,length);
   else if(b.length>4)result=ipCompPrefix(&a,&b,length);
   else return;
 }
 else if(a.length<16)result=ipCompPrefix(&a,&b,length);
 else if(a.length==16) {
   if(b.length<16)result=ipCompPrefix(&a,&b,length);
   else if(b.length>16)result=ipCompPrefix(&a,&b,length);
   else return;
 }
 else result=ipCompPrefix(&a,&b,length);
 /*@ assert mismatched_false: result==FALSE; */
}
