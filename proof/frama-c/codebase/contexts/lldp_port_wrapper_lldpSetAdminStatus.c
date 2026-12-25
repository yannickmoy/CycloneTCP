#include "lldp/lldp.c"
#include <__fc_builtin.h>
#include <stdint.h>
#include <limits.h>
#if LLDP_TX_MODE_SUPPORT != ENABLED
#error Check enabled indexed notifying setters
#endif
_Static_assert(sizeof(uint_t)==4 && (uint_t)-1>0 && sizeof(LldpAdminStatus)==4 && (LldpAdminStatus)-1>0,"Reviewed unsigned domains");
_Static_assert(LLDP_ADMIN_STATUS_DISABLED==0 && LLDP_ADMIN_STATUS_ENABLED_TX_ONLY==1 && LLDP_ADMIN_STATUS_ENABLED_RX_ONLY==2 && LLDP_ADMIN_STATUS_ENABLED_TX_RX==3 && LLDP_BASIC_TLV_FILTER_ALL==15,"Reviewed status and mask constants");
void proofEvaGeneratedEntry(void) {
 LldpAgentContext context,empty;LldpPortEntry ports[3];error_t result;
 uint_t index=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 LldpAdminStatus value=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 result=lldpMgmtSetAdminStatus(NULL,index,value,TRUE);
 /*@ assert callee_null: result==ERROR_WRITE_FAILED; */
 result=lldpMgmtSetAdminStatus(&context+1,0,value,TRUE);
 /*@ assert callee_zero: result==ERROR_INVALID_PORT; */
 result=lldpSetAdminStatus(NULL,index,value);
 /*@ assert null_error: result==ERROR_INVALID_PARAMETER; */
 result=lldpSetAdminStatus(&context,0,value);
 /*@ assert zero_without_metadata: result==ERROR_INVALID_PORT; */
 /*@ assert count_unwritten: !\initialized(&context.numPorts); */
 context.numPorts=3;context.ports=ports;empty.numPorts=0;
 result=lldpMgmtSetAdminStatus(&context,2,0,FALSE);
 /*@ assert validate_only: result==NO_ERROR; */
 /*@ assert validate_field: !\initialized(&ports[1].adminStatus); */
 /*@ assert validate_flags: !\initialized(&ports[1].somethingChangedLocal); */
 result=lldpSetAdminStatus(&context,1,0);
 /*@ assert first: result==NO_ERROR && ports[0].adminStatus==0; */
 /*@ assert last_unwritten: !\initialized(&ports[2].adminStatus); */
 /*@ assert all_flags: \forall integer k;0<=k<3 ==> ports[k].somethingChangedLocal==TRUE && \initialized(&ports[k].somethingChangedLocal); */
 if(index==0)result=lldpSetAdminStatus(&context,index,value);
 else if(index>3)result=lldpSetAdminStatus(&context,index,value);
 else if(value>3)result=lldpSetAdminStatus(&context,index,value);
 else if(index==1)result=lldpSetAdminStatus(&context,index,value);
 else if(index==2)result=lldpSetAdminStatus(&context,index,value);
 else result=lldpSetAdminStatus(&context,index,value);
 /*@ assert exact_code: result==(index==0 || index>3?ERROR_INVALID_PORT:(value<=3?NO_ERROR:ERROR_WRONG_VALUE)); */
 /*@ assert indexed_value: 1<=index<=3 && value<=3 ==> ports[index-1].adminStatus==value; */
 result=lldpSetAdminStatus(&context,3,3);
 /*@ assert last: result==NO_ERROR && ports[2].adminStatus==3; */
 result=lldpSetAdminStatus(&context,UINT32_MAX,value);
 /*@ assert high: result==ERROR_INVALID_PORT && ports[2].adminStatus==3; */
 result=lldpSetAdminStatus(&empty,1,value);
 /*@ assert empty: result==ERROR_INVALID_PORT; */
 /*@ assert empty_pointer: !\initialized(&empty.ports); */
 LldpAgentContext invalid;invalid.numPorts=UINT32_MAX;
 result=lldpSetAdminStatus(&invalid,UINT32_MAX,4);
 /*@ assert invalid_status: result==ERROR_WRONG_VALUE; */
 /*@ assert invalid_pointer: !\initialized(&invalid.ports); */
 /*@ assert metadata: context.numPorts==3 && context.ports==ports; */
 /*@ assert mutex_unwritten: !\initialized(&context.mutex); */
 /*@ assert socket_unwritten: !\initialized(&context.socket); */
 /*@ assert port_context_unwritten: !\initialized(&ports[0].context); */
 /*@ assert payload_unwritten: !\initialized(&ports[0].txInfo.data[0]); */
}
