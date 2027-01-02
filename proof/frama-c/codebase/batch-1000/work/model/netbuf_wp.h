/* One network buffer in use at a time (true of every function that includes this model). Its descriptor is nbCell and its first chunk is nbPool:
   nbContig bytes long, at most NET_MEM_POOL_BUFFER_SIZE. Assumed from core/net_mem.c: storage of its own; requests below 1000 bytes are contiguous. */
extern uint8_t nbPool[NET_MEM_POOL_BUFFER_SIZE]; extern uint32_t nbCell; /* stands for the descriptor */ extern size_t nbContig;
#ifdef PROOF_WP
#define NB_ALLOC(OFF) requires \valid(offset); terminates \true; exits \false; assigns *offset, nbContig, \result \from length; \
    ensures \initialized(offset) && OFF; ensures \result == \null || \result == (NetBuffer *)&nbCell; \
    ensures nbContig <= NET_MEM_POOL_BUFFER_SIZE && (length <= 1000 ==> nbContig >= *offset + length);
#define NB_APART(...) requires own_storage: \separated(&nbPool[0 .. NET_MEM_POOL_BUFFER_SIZE - 1], &nbCell, &nbContig, __VA_ARGS__);
/*@ requires buffer == (NetBuffer *)&nbCell; terminates \true; exits \false; assigns \result \from &nbPool[0], offset, length, nbContig;
    ensures offset + length <= nbContig ==> \result == &nbPool[offset]; ensures offset + length > nbContig ==> \result == \null; */
void *netBufferAt(const NetBuffer *buffer, size_t offset, size_t length);
/*@ requires buffer == (NetBuffer *)&nbCell; terminates \true; exits \false; assigns nbCell \from nbCell, length; */
error_t netBufferSetLength(NetBuffer *buffer, size_t length);
/*@ requires buffer == (NetBuffer *)&nbCell; requires length > 0 ==> \valid_read((uint8_t *)src + (0 .. length - 1)) && \initialized((uint8_t *)src + (0 .. length - 1));
    terminates \true; exits \false; assigns nbCell \from nbCell, length; */
error_t netBufferAppend(NetBuffer *buffer, const void *src, size_t length);
/*@ requires buffer == (NetBuffer *)&nbCell; terminates \true; exits \false; assigns nbCell \from nbCell; */
void netBufferFree(NetBuffer *buffer);
#endif
