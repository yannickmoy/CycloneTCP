/* The vendor function returns a C bool, hence 0 or 1. */
/*@ terminates \true; exits \false; assigns \result \from ui32Peripheral; ensures \result == 0 || \result == 1; */ extern bool SysCtlPeripheralReady(uint32_t ui32Peripheral);
