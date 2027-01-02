/* Hardware assumption: converting a buffer's virtual address to a physical one and back gives an alias of the same memory (MIPS KSEG0/KSEG1). */
#undef KVA_TO_PA
#define KVA_TO_PA(v) ((uint32_t) (v))
#undef PA_TO_KVA1
#define PA_TO_KVA1(pa) ((void *) (pa))
