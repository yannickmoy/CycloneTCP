/* Proof-only Eva entry for the eight functions of core/bsd_socket_misc.c.
 * Loops are unrolled with -eva-min-loop-unroll; the file carries no ACSL so
 * that the importer pipeline accepts it. Bounded context: see codebase/bsd-socket-misc/REPORT.md for what it covers. */
#include "core/net.h"
#include "core/bsd_socket.h"
#include "core/bsd_socket_misc.h"
#include <__fc_builtin.h>
#include <stdint.h>

_Static_assert(BSD_SOCKET_SUPPORT == ENABLED, "BSD socket API must be compiled");
_Static_assert(sizeof(size_t) == 8 && sizeof(CMSGHDR) == 16 && _Alignof(CMSGHDR) == 8,
   "Recorded x86_64 ABI");

#define CONTROL_SIZE 40
static union { size_t align; uint8_t b[CONTROL_SIZE]; } control;
static Socket proofSocket;

static void firstHeader(void)
{
   MSGHDR msg;
   union { CMSGHDR h; uint8_t b[sizeof(CMSGHDR)]; } header;

   socketCmsgFirstHdr(NULL);
   //Short buffer: msg_control is deliberately left uninitialized
   msg.msg_controllen = Frama_C_unsigned_long_interval(0, sizeof(CMSGHDR) - 1);
   socketCmsgFirstHdr(&msg);
   msg.msg_controllen = Frama_C_unsigned_long_interval(sizeof(CMSGHDR), SIZE_MAX);
   msg.msg_control = Frama_C_nondet(0, 1) ? NULL : &header;
   socketCmsgFirstHdr(&msg);
}

static void nextHeader(void)
{
   MSGHDR msg;
   size_t total, offset, length;
   CMSGHDR *cmsg;

   msg.msg_control = control.b;
   msg.msg_controllen = CONTROL_SIZE;
   socketCmsgNextHdr(NULL, NULL);
   socketCmsgNextHdr(&msg, NULL);
   socketCmsgNextHdr(NULL, (CMSGHDR *) control.b);

   //Every buffer length, aligned position and declared header length
   for(total = 0; total <= CONTROL_SIZE; total++)
   {
      msg.msg_controllen = total;
      for(offset = 0; offset <= total && offset + sizeof(size_t) <= CONTROL_SIZE; offset += 8)
      {
         cmsg = (CMSGHDR *) (control.b + offset);
         for(length = 0; length <= total; length++)
         {
            cmsg->cmsg_len = length;
            socketCmsgNextHdr(&msg, cmsg);
         }
         //Hostile lengths, up to SIZE_MAX
         cmsg->cmsg_len = Frama_C_unsigned_long_interval(total + 1, SIZE_MAX);
         socketCmsgNextHdr(&msg, cmsg);
      }
   }
}

static void descriptorSets(void)
{
   int_t n, k;
   for(n = 0; n <= FD_SETSIZE; n++)
   {
      fd_set set;     //entries at and above fd_count stay uninitialized
      fd_set added, cleared;
      int_t s = Frama_C_int_interval(INT32_MIN, INT32_MAX);

      socketFdZero(&set);
      for(k = 0; k < n; k++)
      {
         set.fd_array[k] = Frama_C_int_interval(INT32_MIN, INT32_MAX);
      }
      set.fd_count = n;
      added = set;
      cleared = set;
      socketFdIsSet(&set, s);
      socketFdSet(&added, s);
      socketFdClr(&cleared, s);
   }
}

static void errorCodes(void)
{
   uint_t code = Frama_C_unsigned_int_interval(0, UINT32_MAX);
   error_t error;

   socketSetErrnoCode(NULL, code);
   socketSetErrnoCode(&proofSocket, code);
   //Every representable error_t value, including unnamed ones
   error = (error_t) Frama_C_unsigned_int_interval(0, UINT32_MAX);
   socketTranslateErrorCode(NULL, error);
   socketTranslateErrorCode(&proofSocket, error);
}

void bsdSocketMiscEntry(void)
{
   firstHeader();
   nextHeader();
   descriptorSets();
   errorCodes();
}
