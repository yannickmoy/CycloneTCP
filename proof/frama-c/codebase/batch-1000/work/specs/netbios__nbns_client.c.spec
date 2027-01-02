@@ contract nbnsResolve
requires \valid_read(interface) && \initialized(&interface->netContext) && cacheReady(interface->netContext);
requires valid_read_string(name) && \valid(ipAddr);
requires \separated(interface, interface->netContext) && \separated(ipAddr, interface, interface->netContext);
requires \separated(name + (0 .. strlen(name)), &interface->netContext->dnsCache[0 .. DNS_CACHE_SIZE - 1]);
requires own_storage: \separated(&nbPool[0 .. NET_MEM_POOL_BUFFER_SIZE - 1], &nbCell, &nbContig, interface, interface->netContext);
terminates \true; exits \false;
@@ contract nbnsSendQuery
requires \valid_read(entry) && \initialized(entry) && valid_read_string(&entry->name[0]);
requires \valid_read(entry->interface) && \initialized(&entry->interface->netContext);
requires own_storage: \separated(&nbPool[0 .. NET_MEM_POOL_BUFFER_SIZE - 1], &nbCell, &nbContig, entry, entry->interface);
terminates \true; exits \false; assigns nbPool[0 .. NET_MEM_POOL_BUFFER_SIZE - 1], nbCell, nbContig;
@@ contract nbnsProcessResponse
requires \valid_read(interface) && \initialized(&interface->netContext) && cacheReady(interface->netContext);
requires sizeof(NbnsHeader) <= length && \valid_read((uint8_t *)message + (0 .. length - 1)) && \initialized((uint8_t *)message + (0 .. length - 1));
requires \separated((uint8_t *)message + (0 .. length - 1), interface, interface->netContext);
terminates \true; exits \false; assigns interface->netContext->dnsCache[0 .. DNS_CACHE_SIZE - 1];
@@ loop nbnsProcessResponse 0
loop invariant 0 <= i <= DNS_CACHE_SIZE;
loop invariant cacheNames(context);
loop assigns i, entry, addrEntry, context->dnsCache[0 .. DNS_CACHE_SIZE - 1];
loop variant DNS_CACHE_SIZE - i;
