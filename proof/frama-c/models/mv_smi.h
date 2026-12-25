#ifndef PROOF_MV_SMI_H
#define PROOF_MV_SMI_H
#include "proof/frama-c/models/switch_bus.h"
/* The named external callback contracts are assumptions about board effects. */
/*@
 predicate proofMvSmiReadAccess{L}(NetInterface *interface) =
   \valid_read(interface) &&
   (interface->smiDriver != \null ?
      (\valid_read(interface->smiDriver) &&
       interface->smiDriver->readPhyReg == proofSwitchReadPhy) :
      (\valid_read(interface->nicDriver) &&
       interface->nicDriver->readPhyReg == proofSwitchReadPhy));
 predicate proofMvSmiReadInitialized{L}(NetInterface *interface) =
   \initialized(&interface->smiDriver) &&
   \initialized(&interface->phyAddr) &&
   (interface->smiDriver != \null ?
      \initialized(&interface->smiDriver->readPhyReg) :
      (\initialized(&interface->nicDriver) &&
       \initialized(&interface->nicDriver->readPhyReg)));
*/
/*@
 predicate proofMvSmiWriteAccess{L}(NetInterface *interface) =
   \valid_read(interface) &&
   (interface->smiDriver != \null ?
      (\valid_read(interface->smiDriver) &&
       interface->smiDriver->writePhyReg == proofSwitchWritePhy) :
      (\valid_read(interface->nicDriver) &&
       interface->nicDriver->writePhyReg == proofSwitchWritePhy));
 predicate proofMvSmiWriteInitialized{L}(NetInterface *interface) =
   \initialized(&interface->smiDriver) &&
   \initialized(&interface->phyAddr) &&
   (interface->smiDriver != \null ?
      \initialized(&interface->smiDriver->writePhyReg) :
      (\initialized(&interface->nicDriver) &&
       \initialized(&interface->nicDriver->writePhyReg)));
*/
#define FRAMAC_MV_SMI_MODEL 1
#endif
