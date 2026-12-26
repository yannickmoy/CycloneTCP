#include "mibs/mib_common.c"
#include <__fc_builtin.h>
#include <stdint.h>
#include <stddef.h>
_Static_assert(sizeof(size_t)==8 && offsetof(IpAddr,ipv4Addr)==sizeof(size_t),"Reviewed address layout");
void proofEvaGeneratedEntry(void) {
 IpAddr a,b;int_t result;
 size_t n=(size_t)Frama_C_unsigned_long_long_interval(1,SIZE_MAX);
 a.length=0;b.length=n;result=mibCompIpAddr(&a,&b);
 /*@ assert less: result==-1; */
 result=mibCompIpAddr(&b,&a);
 /*@ assert greater: result==1; */
 /*@ assert unused: !\initialized(&a.ipv4Addr) && !\initialized(&b.ipv4Addr); */
 b.length=0;result=mibCompIpAddr(&a,&b);
 /*@ assert empty: result==0; */
 result=mibCompIpAddr(&a,&a);
 /*@ assert empty_self: result==0; */
 a.length=1;b.length=1;
 ((uint8_t *)&a)[sizeof(size_t)]=(uint8_t)Frama_C_interval(0,255);
 ((uint8_t *)&b)[sizeof(size_t)]=((uint8_t *)&a)[sizeof(size_t)];
 result=mibCompIpAddr(&a,&b);
 /*@ assert equal: result==0; */
 result=mibCompIpAddr(&a,&a);
 /*@ assert self: result==0; */
 ((uint8_t *)&b)[sizeof(size_t)]=(uint8_t)(((uint8_t *)&a)[sizeof(size_t)]^1);
 result=mibCompIpAddr(&a,&b);
 /*@ assert different: result!=0; */
 /*@ assert suffix: !\initialized((char *)&a+sizeof(size_t)+1) && !\initialized((char *)&b+sizeof(size_t)+1); */
 /*@ assert frame: a.length==1 && b.length==1 && ((uint8_t *)&b)[sizeof(size_t)]==(uint8_t)(((uint8_t *)&a)[sizeof(size_t)]^1); */
 static const IpAddr readonly={.length=0};a.length=SIZE_MAX;
 result=mibCompIpAddr(&readonly,&a);
 /*@ assert readonly_less: result==-1; */
}
