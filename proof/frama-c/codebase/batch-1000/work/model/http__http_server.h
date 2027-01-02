#include "@WORK@/model/cstr.h"
#ifdef PROOF_WP
#include "core/net.h"
#include "http/http_server.h"
#include "http/http_server_misc.h"
/*@ requires \valid(received) && \valid((char *) data + (0 .. size - 1)); terminates \true; assigns \result, *received, ((char *) data)[0 .. size - 1]; ensures \result == NO_ERROR ==> (size > 0 ==> 1 <= *received) && *received <= size; ensures \result == NO_ERROR ==> \initialized(received) && \initialized((char *) data + (0 .. *received - 1)); exits \false; */
error_t httpReceive(HttpConnection *connection, void *data, size_t size, size_t *received, uint_t flags);
/*@ requires \valid(connection); terminates \true; assigns \result, connection->request.byteCount, connection->request.firstChunk, connection->request.lastChunk; exits \false; */
error_t httpReadChunkSize(HttpConnection *connection);
#endif
