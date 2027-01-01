"""Reviewed bodies for the core/bsd_socket_misc.c sidecars (input of publish.py)."""

FIRST = r'''
   requires readable_message: msg == \null || \valid_read(msg);
   requires initialized_length: msg != \null ==> \initialized(&msg->msg_controllen);
   requires initialized_control: msg != \null && msg->msg_controllen >= sizeof(CMSGHDR) ==> \initialized(&msg->msg_control);
   //Byte view of the header storage. The header contents are never read and
   //need not be initialized.
   requires control_storage: msg != \null && msg->msg_controllen >= sizeof(CMSGHDR) ==>
      msg->msg_control == \null || \valid_read((uint8_t *)msg->msg_control + (0 .. sizeof(CMSGHDR) - 1));
   //ISO C 6.3.2.3p7: the converted pointer must be suitably aligned.
   requires control_alignment: msg != \null && msg->msg_controllen >= sizeof(CMSGHDR) ==>
      \aligned((uint8_t *)msg->msg_control, alignof(CMSGHDR));
   terminates \true;
   exits \false;
   behavior null_message:
      assumes msg == \null;
      assigns \result \from indirect:msg;
      ensures \result == \null;
   behavior short_message:
      assumes msg != \null && msg->msg_controllen < sizeof(CMSGHDR);
      assigns \result \from indirect:msg,indirect:msg->msg_controllen;
      ensures \result == \null;
   behavior header_present:
      assumes msg != \null && msg->msg_controllen >= sizeof(CMSGHDR);
      assigns \result \from msg->msg_control,indirect:msg,indirect:msg->msg_controllen;
      ensures \result == (CMSGHDR *)msg->msg_control;
   complete behaviors;
   disjoint behaviors;
'''

NEXT = r'''
   //Requirements follow the order of the reads: fields that are not reached
   //need not be readable or initialized. Any cmsg_len value is accepted.
   requires current_length: msg != \null && cmsg != \null ==>
      \valid_read(&cmsg->cmsg_len) && \initialized(&cmsg->cmsg_len);
   requires message_length: msg != \null && cmsg != \null && cmsg->cmsg_len >= sizeof(CMSGHDR) ==>
      \valid_read(&msg->msg_controllen) && \initialized(&msg->msg_controllen);
   requires message_control: msg != \null && cmsg != \null && sizeof(CMSGHDR) <= cmsg->cmsg_len <= msg->msg_controllen ==>
      \valid_read(&msg->msg_control) && \initialized(&msg->msg_control);
   requires control_buffer: msg != \null && cmsg != \null && sizeof(CMSGHDR) <= cmsg->cmsg_len <= msg->msg_controllen ==>
      \valid_read((uint8_t *)msg->msg_control + (0 .. msg->msg_controllen - 1));
   //The current header designates a position in the same ancillary buffer.
   requires same_buffer: msg != \null && cmsg != \null && sizeof(CMSGHDR) <= cmsg->cmsg_len <= msg->msg_controllen ==>
      \base_addr((uint8_t *)cmsg) == \base_addr((uint8_t *)msg->msg_control);
   requires current_offset: msg != \null && cmsg != \null && sizeof(CMSGHDR) <= cmsg->cmsg_len <= msg->msg_controllen ==>
      0 <= (uint8_t *)cmsg - (uint8_t *)msg->msg_control <= msg->msg_controllen &&
      ((uint8_t *)cmsg - (uint8_t *)msg->msg_control) % sizeof(size_t) == 0;
   requires control_alignment: msg != \null && cmsg != \null && sizeof(CMSGHDR) <= cmsg->cmsg_len <= msg->msg_controllen ==>
      \aligned((uint8_t *)msg->msg_control, alignof(CMSGHDR));
   terminates \true;
   exits \false;
   behavior null_argument:
      assumes msg == \null || cmsg == \null;
      assigns \result \from indirect:msg, indirect:cmsg;
      ensures \result == \null;
   behavior short_header:
      assumes msg != \null && cmsg != \null && cmsg->cmsg_len < sizeof(CMSGHDR);
      assigns \result \from indirect:msg, indirect:cmsg, indirect:cmsg->cmsg_len;
      ensures \result == \null;
   behavior oversized_header:
      assumes msg != \null && cmsg != \null && cmsg->cmsg_len >= sizeof(CMSGHDR) && cmsg->cmsg_len > msg->msg_controllen;
      assigns \result \from indirect:msg, indirect:cmsg, indirect:cmsg->cmsg_len, indirect:msg->msg_controllen;
      ensures \result == \null;
   behavior traversal:
      assumes msg != \null && cmsg != \null && sizeof(CMSGHDR) <= cmsg->cmsg_len <= msg->msg_controllen;
      assigns \result \from msg->msg_control, cmsg, cmsg->cmsg_len, msg->msg_controllen, indirect:msg;
      //A returned header lies entirely inside the ancillary buffer...
      ensures in_buffer: \result != \null ==>
         0 <= (uint8_t *)\result - (uint8_t *)msg->msg_control <= msg->msg_controllen - sizeof(CMSGHDR);
      ensures aligned_offset: \result != \null ==>
         ((uint8_t *)\result - (uint8_t *)msg->msg_control) % sizeof(size_t) == 0;
      //...and strictly after the current one, so CMSG_NXTHDR loops terminate.
      ensures progress: \result != \null ==>
         (uint8_t *)\result - (uint8_t *)msg->msg_control >=
         ((uint8_t *)cmsg - (uint8_t *)msg->msg_control) + cmsg->cmsg_len;
   complete behaviors;
   disjoint behaviors;
'''

ZERO = r'''
   requires valid: \valid(fds);
   terminates \true;
   exits \false;
   assigns fds->fd_count \from \nothing;
   ensures empty: fds->fd_count == 0;
   ensures initialized_count: \initialized(&fds->fd_count);
'''

SET = r'''
   requires valid: \valid(fds) && \initialized(&fds->fd_count);
   requires count: 0 <= fds->fd_count <= FD_SETSIZE;
   requires entries: \initialized(fds->fd_array + (0 .. fds->fd_count - 1));
   terminates \true;
   exits \false;
   assigns fds->fd_count, fds->fd_array[0 .. FD_SETSIZE - 1]
      \from fds->fd_count, fds->fd_array[0 .. FD_SETSIZE - 1], s, indirect:fds;
   ensures count: 0 <= fds->fd_count <= FD_SETSIZE;
   ensures growth: \old(fds->fd_count) <= fds->fd_count <= \old(fds->fd_count) + 1;
   ensures entries: \initialized(fds->fd_array + (0 .. fds->fd_count - 1));
   ensures preserved: \forall integer k; 0 <= k < \old(fds->fd_count) ==>
      fds->fd_array[k] == \old(fds->fd_array[k]);
   ensures member: \old(fds->fd_count) < FD_SETSIZE ==>
      \exists integer k; 0 <= k < fds->fd_count && fds->fd_array[k] == s;
'''

CLR = r'''
   requires valid: \valid(fds) && \initialized(&fds->fd_count);
   requires count: 0 <= fds->fd_count <= FD_SETSIZE;
   requires entries: \initialized(fds->fd_array + (0 .. fds->fd_count - 1));
   terminates \true;
   exits \false;
   assigns fds->fd_count, fds->fd_array[0 .. FD_SETSIZE - 1]
      \from fds->fd_count, fds->fd_array[0 .. FD_SETSIZE - 1], s, indirect:fds;
   ensures count: 0 <= fds->fd_count <= FD_SETSIZE;
   ensures shrink: \old(fds->fd_count) - 1 <= fds->fd_count <= \old(fds->fd_count);
   ensures entries: \initialized(fds->fd_array + (0 .. fds->fd_count - 1));
'''

ISSET = r'''
   requires valid: \valid_read(fds) && \initialized(&fds->fd_count);
   requires count: 0 <= fds->fd_count <= FD_SETSIZE;
   requires entries: \initialized(fds->fd_array + (0 .. fds->fd_count - 1));
   terminates \true;
   exits \false;
   assigns \result \from indirect:fds->fd_count, indirect:fds->fd_array[0 .. FD_SETSIZE - 1], indirect:s, indirect:fds;
   ensures boolean: \result == FALSE || \result == TRUE;
   ensures member: \result == TRUE <==>
      (\exists integer k; 0 <= k < fds->fd_count && fds->fd_array[k] == s);
'''

#Same guarantees as proof/frama-c/models/bsd_errno_default.h. They hold for the
#default (empty) BSD_SOCKET_SET_ERRNO hook; a custom hook needs its own effects.
ERRNO = r'''
   //Scope: default empty BSD_SOCKET_SET_ERRNO hook.
   requires socket: socket == \null || \valid(socket);
   terminates \true;
   exits \false;
   assigns socket->errnoCode \from errnoCode, indirect:socket;
   ensures stored: socket != \null ==> socket->errnoCode == (int_t)errnoCode;
   ensures initialized_code: socket != \null ==> \initialized(&socket->errnoCode);
'''

TRANSLATE = r'''
   //Scope: default empty BSD_SOCKET_SET_ERRNO hook.
   requires socket: socket == \null || \valid(socket);
   terminates \true;
   exits \false;
   assigns socket->errnoCode \from indirect:errorCode, indirect:socket;
   ensures initialized_code: socket != \null ==> \initialized(&socket->errnoCode);
   ensures success_code: socket != \null ==> (socket->errnoCode == 0 <==> errorCode == NO_ERROR);
'''

SCAN = r'''
      loop invariant bounds: 0 <= i <= fds->fd_count <= FD_SETSIZE;
      loop invariant initialized: \initialized(&i);
      loop invariant not_found: \forall integer k; 0 <= k < i ==> fds->fd_array[k] != s;
      loop assigns i;
      loop variant fds->fd_count - i;
   '''

CONTRACTS = {
    'core/bsd_socket_misc.c': {
        'socketCmsgFirstHdr': FIRST, 'socketCmsgNextHdr': NEXT,
        'socketFdZero': ZERO, 'socketFdSet': SET, 'socketFdClr': CLR,
        'socketFdIsSet': ISSET, 'socketSetErrnoCode': ERRNO,
        'socketTranslateErrorCode': TRANSLATE},
    #Declaration view: identical text so both merged copies agree.
    'core/bsd_socket.h': {'socketCmsgFirstHdr': FIRST, 'socketCmsgNextHdr': NEXT},
}
#Existing loop sites, by index in the annotation layer.
LOOPS = {'core/bsd_socket_misc.c': {0: SCAN, 3: SCAN}}
