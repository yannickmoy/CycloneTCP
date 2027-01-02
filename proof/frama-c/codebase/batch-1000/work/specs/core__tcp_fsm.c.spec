@@ before tcpStateListen "if(socket->synQueue == NULL)"
split socket->synQueue == \null;
@@ loop tcpStateListen 0
loop unroll 5;
@@ before tcpStateListen "if(i >= socket->synQueueSize)"
split i >= socket->synQueueSize;
