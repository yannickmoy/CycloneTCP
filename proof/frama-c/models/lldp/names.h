/* Names used by the LLDP contracts, without contracts: for the importer, which needs the models in a
   source file of their own (models.c). The contracts are in mem_init.h and callback/send_callback.h. */
struct _LldpPortEntry; struct _LldpDataUnit;
extern int lldpNetworkState;
extern void lldpSendCallbackModel(struct _LldpPortEntry *port, struct _LldpDataUnit *lldpdu);
