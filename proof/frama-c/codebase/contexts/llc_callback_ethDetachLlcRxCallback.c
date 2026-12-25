#include "core/ethernet.c"
#include <__fc_builtin.h>
#include <stdint.h>
#if ETH_LLC_SUPPORT != ENABLED
#error This caller checks enabled LLC registration
#endif
extern void proofLlcCallbackA(NetInterface *,EthHeader *,const uint8_t *,size_t,NetRxAncillary *,void *);
extern void proofLlcCallbackB(NetInterface *,EthHeader *,const uint8_t *,size_t,NetRxAncillary *,void *);
void proofEvaGeneratedEntry(void) {
 struct {uint32_t left; NetInterface interface; uint32_t right;} box;
 uint32_t marker=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 char opaque;
 void *param=&opaque+1;
 box.left=marker;box.right=marker;box.interface.id=marker;
 error_t e;
 /*@ assert callback_unwritten: !\initialized(&box.interface.llcRxCallback); */
 /*@ assert parameter_unwritten: !\initialized(&box.interface.llcRxParam); */
 e=ethDetachLlcRxCallback(NULL);
 /*@ assert null_interface: e==ERROR_INVALID_PARAMETER; */
 e=ethDetachLlcRxCallback(&box.interface);
 /*@ assert clear_unwritten: e==NO_ERROR && box.interface.llcRxCallback==\null && box.interface.llcRxParam==\null; */
 /*@ assert initialized: \initialized(&box.interface.llcRxCallback) && \initialized(&box.interface.llcRxParam); */
 box.interface.llcRxCallback=proofLlcCallbackA;box.interface.llcRxParam=param;
 e=ethDetachLlcRxCallback(&box.interface);
 /*@ assert clear_registered: e==NO_ERROR && box.interface.llcRxCallback==\null && box.interface.llcRxParam==\null; */
 e=ethDetachLlcRxCallback(&box.interface);
 /*@ assert repeated_clear: e==NO_ERROR && box.interface.llcRxCallback==\null && box.interface.llcRxParam==\null; */
 /*@ assert left_preserved: box.left==marker; */
 /*@ assert right_preserved: box.right==marker; */
 /*@ assert identifier_preserved: box.interface.id==marker; */
 /*@ assert driver_unwritten: !\initialized(&box.interface.phyDriver); */
 /*@ assert opaque_unwritten: !\initialized(&opaque); */
}
