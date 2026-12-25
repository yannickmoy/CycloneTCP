#include "core/tcp.c"
#include <__fc_builtin.h>
#include <stdint.h>
_Static_assert(sizeof(systime_t)==4 && (systime_t)-1>0,"Reviewed unsigned 32-bit RTO");
void proofEvaGeneratedEntry(void) {
 NetInterface interface;NetContext context;
 systime_t initialRto=Frama_C_unsigned_long_long_interval(1,UINT32_MAX);
 error_t error=tcpSetInitialRto(NULL,initialRto);
 /*@ assert null_rejected: error==ERROR_INVALID_PARAMETER; */
 error=tcpSetInitialRto(&interface+1,0);
 /*@ assert one_past_zero_rejected: error==ERROR_INVALID_PARAMETER; */
 error=tcpSetInitialRto(&interface,0);
 /*@ assert zero_rejected: error==ERROR_INVALID_PARAMETER; */
 /*@ assert zero_leaves_parent_unwritten: !\initialized(&interface.netContext); */
 /*@ assert zero_leaves_rto_unwritten: !\initialized(&interface.initialRto); */
 interface.netContext=&context;
 uint32_t id=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);interface.id=id;
 error=tcpSetInitialRto(&interface,initialRto);
 /*@ assert exact_clamp: error==NO_ERROR && interface.initialRto==((initialRto < TCP_MAX_RTO ? initialRto : TCP_MAX_RTO) > TCP_MIN_RTO ? (initialRto < TCP_MAX_RTO ? initialRto : TCP_MAX_RTO) : TCP_MIN_RTO); */
 /*@ assert rto_initialized: \initialized(&interface.initialRto); */
 /*@ assert id_preserved: interface.id==id; */
 /*@ assert parent_preserved: interface.netContext==&context; */
 /*@ assert mutex_unwritten: !\initialized(&context.mutex); */
 /*@ assert link_unwritten: !\initialized(&interface.linkState); */
 error=tcpSetInitialRto(&interface,1);
 /*@ assert boundary_0: error==NO_ERROR && interface.initialRto==(((1) < TCP_MAX_RTO ? (1) : TCP_MAX_RTO) > TCP_MIN_RTO ? ((1) < TCP_MAX_RTO ? (1) : TCP_MAX_RTO) : TCP_MIN_RTO); */
 error=tcpSetInitialRto(&interface,TCP_MIN_RTO-1);
 /*@ assert boundary_1: error==NO_ERROR && interface.initialRto==(((TCP_MIN_RTO-1) < TCP_MAX_RTO ? (TCP_MIN_RTO-1) : TCP_MAX_RTO) > TCP_MIN_RTO ? ((TCP_MIN_RTO-1) < TCP_MAX_RTO ? (TCP_MIN_RTO-1) : TCP_MAX_RTO) : TCP_MIN_RTO); */
 error=tcpSetInitialRto(&interface,TCP_MIN_RTO);
 /*@ assert boundary_2: error==NO_ERROR && interface.initialRto==(((TCP_MIN_RTO) < TCP_MAX_RTO ? (TCP_MIN_RTO) : TCP_MAX_RTO) > TCP_MIN_RTO ? ((TCP_MIN_RTO) < TCP_MAX_RTO ? (TCP_MIN_RTO) : TCP_MAX_RTO) : TCP_MIN_RTO); */
 error=tcpSetInitialRto(&interface,TCP_MIN_RTO+1);
 /*@ assert boundary_3: error==NO_ERROR && interface.initialRto==(((TCP_MIN_RTO+1) < TCP_MAX_RTO ? (TCP_MIN_RTO+1) : TCP_MAX_RTO) > TCP_MIN_RTO ? ((TCP_MIN_RTO+1) < TCP_MAX_RTO ? (TCP_MIN_RTO+1) : TCP_MAX_RTO) : TCP_MIN_RTO); */
 error=tcpSetInitialRto(&interface,TCP_MAX_RTO-1);
 /*@ assert boundary_4: error==NO_ERROR && interface.initialRto==(((TCP_MAX_RTO-1) < TCP_MAX_RTO ? (TCP_MAX_RTO-1) : TCP_MAX_RTO) > TCP_MIN_RTO ? ((TCP_MAX_RTO-1) < TCP_MAX_RTO ? (TCP_MAX_RTO-1) : TCP_MAX_RTO) : TCP_MIN_RTO); */
 error=tcpSetInitialRto(&interface,TCP_MAX_RTO);
 /*@ assert boundary_5: error==NO_ERROR && interface.initialRto==(((TCP_MAX_RTO) < TCP_MAX_RTO ? (TCP_MAX_RTO) : TCP_MAX_RTO) > TCP_MIN_RTO ? ((TCP_MAX_RTO) < TCP_MAX_RTO ? (TCP_MAX_RTO) : TCP_MAX_RTO) : TCP_MIN_RTO); */
 error=tcpSetInitialRto(&interface,TCP_MAX_RTO+1);
 /*@ assert boundary_6: error==NO_ERROR && interface.initialRto==(((TCP_MAX_RTO+1) < TCP_MAX_RTO ? (TCP_MAX_RTO+1) : TCP_MAX_RTO) > TCP_MIN_RTO ? ((TCP_MAX_RTO+1) < TCP_MAX_RTO ? (TCP_MAX_RTO+1) : TCP_MAX_RTO) : TCP_MIN_RTO); */
 error=tcpSetInitialRto(&interface,UINT32_MAX);
 /*@ assert boundary_7: error==NO_ERROR && interface.initialRto==(((UINT32_MAX) < TCP_MAX_RTO ? (UINT32_MAX) : TCP_MAX_RTO) > TCP_MIN_RTO ? ((UINT32_MAX) < TCP_MAX_RTO ? (UINT32_MAX) : TCP_MAX_RTO) : TCP_MIN_RTO); */
 systime_t preserved=interface.initialRto;
 error=tcpSetInitialRto(&interface,0);
 /*@ assert zero_preserves_previous: error==ERROR_INVALID_PARAMETER && interface.initialRto==preserved; */
}
