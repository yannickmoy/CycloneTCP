#include "@WORK@/model/cstr.h"
#ifdef PROOF_WP
#include "core/net.h"
#include "http/http_server.h"
#include "http/http_server_misc.h"
#include "http/mime.h"
#include "http/ssi.h"
#include "fs_port.h"
/*@ requires maxLen > 0 && \valid(absolute + (0 .. maxLen - 1)); terminates \true; assigns absolute[0 .. maxLen - 1]; exits \false; */
void httpGetAbsolutePath(HttpConnection *connection, const char_t *relative, char_t *absolute, size_t maxLen);
/*@ terminates \true; assigns \result \from path; exits \false; */
FsFile *fsOpenFile(const char_t *path, uint_t mode);
/*@ terminates \true; assigns \nothing; exits \false; */
void fsCloseFile(FsFile *file);
/*@ requires \valid((char *) data + (0 .. size - 1)) && \valid(length); terminates \true; assigns \result, *length, ((char *) data)[0 .. size - 1]; ensures \result == NO_ERROR ==> *length <= size; exits \false; */
error_t fsReadFile(FsFile *file, void *data, size_t size, size_t *length);
/*@ terminates \true; assigns \result; exits \false; ensures \result == \null || (\valid((char *) \result + (0 .. size - 1)) && \fresh{Old, Here}((char *) \result, size)); */
void *proofAlloc(size_t size);
/*@ terminates \true; assigns \nothing; exits \false; */
void proofFree(void *p);
#define osAllocMem proofAlloc
#define osFreeMem proofFree
/*@ terminates \true; assigns \result; exits \false; */
const char_t *mimeGetType(const char_t *filename);
/*@ requires \valid(connection); terminates \true; assigns \result, connection->buffer[0 .. HTTP_SERVER_BUFFER_SIZE - 1]; exits \false; */
error_t httpWriteHeader(HttpConnection *connection);
/*@ requires \valid_read((char *) data + (0 .. length - 1)); terminates \true; assigns \result; exits \false; */
error_t httpWriteStream(HttpConnection *connection, const void *data, size_t length);
/*@ terminates \true; assigns \result; exits \false; */
error_t httpCloseStream(HttpConnection *connection);
#endif
