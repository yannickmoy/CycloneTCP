#include "core/tcp_misc.c"
#include <__fc_builtin.h>
#include <stdint.h>
#if TCP_WINDOW_SCALE_SUPPORT != ENABLED
#error This context checks enabled window scaling
#endif
_Static_assert(sizeof(size_t)==8 && sizeof(uint32_t)==4,"Reviewed size_t to window conversion");
void proofEvaGeneratedEntry(void) {
 struct {uint32_t left;Socket socket;uint32_t right;} box;
 uint32_t marker=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 box.left=marker;box.right=marker;
 size_t capacity=Frama_C_unsigned_long_long_interval(0,SIZE_MAX);
 box.socket.rxBufferSize=capacity;
 /*@ assert scale_unwritten: !\initialized(&box.socket.rcvWndShift); */
 tcpComputeWindowScaleFactor(&box.socket);
 /*@ assert scale_bounded: box.socket.rcvWndShift<=16; */
 /*@ assert fitting_window: ((uint32_t)capacity >> box.socket.rcvWndShift)<=UINT16_MAX; */
 /*@ assert least_shift: box.socket.rcvWndShift>0 ==> ((uint32_t)capacity >> (box.socket.rcvWndShift-1))>UINT16_MAX; */
 /*@ assert scale_initialized: \initialized(&box.socket.rcvWndShift); */
 /*@ assert capacity_preserved: box.socket.rxBufferSize==capacity; */
 box.socket.rxBufferSize=UINT32_MAX;
 tcpComputeWindowScaleFactor(&box.socket);
 /*@ assert full_window: box.socket.rcvWndShift==16; */
 box.socket.rxBufferSize=UINT64_C(0x100000000);
 tcpComputeWindowScaleFactor(&box.socket);
 /*@ assert truncated_window: box.socket.rcvWndShift==0; */
 box.socket.rxBufferSize=65535;
 tcpComputeWindowScaleFactor(&box.socket);
 /*@ assert unscaled: box.socket.rcvWndShift==0; */
 box.socket.rxBufferSize=65536;
 tcpComputeWindowScaleFactor(&box.socket);
 /*@ assert first_scaled: box.socket.rcvWndShift==1; */
 /*@ assert left_preserved: box.left==marker; */
 /*@ assert right_preserved: box.right==marker; */
 /*@ assert type_unwritten: !\initialized(&box.socket.type); */
}
