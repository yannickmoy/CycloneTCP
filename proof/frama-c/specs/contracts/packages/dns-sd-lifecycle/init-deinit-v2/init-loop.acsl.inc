/*@
     loop invariant index_bounds: 0 <= i <= \at(settings->numServices, Pre);
     loop invariant count_preserved: context->numServices == \at(settings->numServices, Pre);
     loop invariant list_preserved: context->services == \at(settings->services, Pre);
     loop invariant visited_initialized: \forall integer j; 0 <= j < i ==> \initialized(\at(settings->services, Pre) + j);
     loop invariant visited_backpointer: \forall integer j; 0 <= j < i ==> \at(settings->services, Pre)[j].context == context;
     loop invariant visited_state: \forall integer j; 0 <= j < i ==> \at(settings->services, Pre)[j].state == MDNS_STATE_INIT;
     loop invariant visited_names: \forall integer j; 0 <= j < i ==> (\at(settings->services, Pre)[j].instanceName[0] == 0 && \at(settings->services, Pre)[j].serviceName[0] == 0);
     loop invariant visited_metadata: \forall integer j; 0 <= j < i ==> \at(settings->services, Pre)[j].metadataLen == 0;
     loop assigns i, service, \at(settings->services, Pre)[0 .. \at(settings->numServices, Pre) - 1];
     loop variant \at(settings->numServices, Pre) - i;
   */
