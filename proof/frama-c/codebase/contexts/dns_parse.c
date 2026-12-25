#include "dns/dns_common.c"
#include <__fc_builtin.h>
#include <stdint.h>
_Static_assert(sizeof(DnsHeader)==12 && sizeof(size_t)==8 && sizeof(uint_t)==4,"Reviewed DNS layout and widths");
void proofEvaGeneratedEntry(void) {
 uint8_t bytes[16];
 bytes[12]=Frama_C_interval(0,255);bytes[13]=Frama_C_interval(0,255);bytes[14]=Frama_C_interval(0,255);bytes[15]=Frama_C_interval(0,255);
 uint8_t b0=bytes[12],b1=bytes[13],b2=bytes[14],b3=bytes[15];
 size_t pos=Frama_C_unsigned_long_long_interval(0,UINT64_MAX);
 uint_t level=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 size_t result=dnsParseName((const DnsHeader *)bytes,16,pos,level);
 /*@ assert returned_bound: result==0 || 12<result<=16; */
 /*@ assert input_frame: bytes[12]==b0 && bytes[13]==b1 && bytes[14]==b2 && bytes[15]==b3; */
 /*@ assert header_unwritten: !\initialized(&bytes[0]); */
 result=dnsParseName(NULL,UINT64_MAX,UINT64_MAX,UINT32_MAX);
 /*@ assert recursion_guard: result==0; */
 result=dnsParseName(NULL,0,12,0);
 /*@ assert empty_null: result==0; */
 result=dnsParseName((const DnsHeader *)(bytes+16),0,0,0);
 /*@ assert empty_one_past: result==0; */
 bytes[12]=0;result=dnsParseName((const DnsHeader *)bytes,13,12,0);
 /*@ assert root_name: result==13; */
 bytes[12]=1;bytes[13]='a';bytes[14]=0;
 result=dnsParseName((const DnsHeader *)bytes,15,12,0);
 /*@ assert one_label: result==15; */
 bytes[12]=0xC0;result=dnsParseName((const DnsHeader *)bytes,13,12,0);
 /*@ assert truncated_pointer: result==0; */
 bytes[13]=12;result=dnsParseName((const DnsHeader *)bytes,14,12,0);
 /*@ assert self_pointer_rejected: result==0; */
 bytes[13]=14;bytes[14]=0;result=dnsParseName((const DnsHeader *)bytes,15,12,0);
 /*@ assert compressed_root: result==14; */
 bytes[12]=0x40;result=dnsParseName((const DnsHeader *)bytes,16,12,0);
 /*@ assert reserved_tag_rejected: result==0; */
}
