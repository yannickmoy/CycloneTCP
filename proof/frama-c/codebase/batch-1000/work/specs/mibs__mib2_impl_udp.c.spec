@@ before mib2GetUdpEntry "if(entry->callback != NULL)"
split entry->callback == \null;
@@ before mib2GetNextUdpEntry "if(entry->callback != NULL)"
split entry->callback == \null;
@@ loop mib2GetUdpEntry 1
loop unroll 20;
@@ loop mib2GetNextUdpEntry 1
loop unroll 20;
