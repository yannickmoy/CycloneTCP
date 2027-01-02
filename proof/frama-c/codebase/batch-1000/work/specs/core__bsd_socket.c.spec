@@ before sendmsg "cmsg = (CMSGHDR *) ((uint8_t *) msg->msg_control + n);"
split n;
@@ loop select 0
loop unroll 12;
@@ loop select 1
loop unroll 12;
@@ loop select 2
loop unroll 12;
@@ loop select 3
loop unroll 12;
@@ loop select 4
loop unroll 12;
@@ loop select 5
loop unroll 12;
@@ contract sendmsg
requires msg == \null || (\valid(msg) && (msg->msg_name == \null || \object_pointer((char *) msg->msg_name)) && (msg->msg_control == \null || \object_pointer((char *) msg->msg_control)));
requires msg == \null || msg->msg_iovlen != 1 || (\valid(msg->msg_iov) && (msg->msg_iov->iov_base == \null || \object_pointer((char *) msg->msg_iov->iov_base)));
@@ contract recvmsg
requires msg == \null || (\valid(msg) && (msg->msg_name == \null || \object_pointer((char *) msg->msg_name)) && (msg->msg_control == \null || \object_pointer((char *) msg->msg_control)));
requires msg == \null || msg->msg_iovlen != 1 || (\valid(msg->msg_iov) && (msg->msg_iov->iov_base == \null || \object_pointer((char *) msg->msg_iov->iov_base)));
