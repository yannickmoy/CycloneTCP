@@ before udpMibGetUdpEndpointEntry "if(entry->callback != NULL)"
split entry->callback == \null;
@@ before udpMibGetNextUdpEndpointEntry "if(entry->callback != NULL)"
split entry->callback == \null;
@@ loop udpMibGetUdpEndpointEntry 1
loop unroll 20;
@@ loop udpMibGetNextUdpEndpointEntry 1
loop unroll 20;
