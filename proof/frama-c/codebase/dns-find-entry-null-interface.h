/*@
 requires name==\null;
 requires \valid_read(&interface->netContext);
 requires \initialized(&interface->netContext);
 requires \object_pointer(interface->netContext);
 requires \valid_read(interface->netContext->dnsCache+(0 .. DNS_CACHE_SIZE-1));
 requires \initialized(&interface->netContext->dnsCache[0 .. DNS_CACHE_SIZE-1].state);
 requires \forall integer k;0<=k<DNS_CACHE_SIZE && (interface->netContext->dnsCache[k].state!=DNS_STATE_NONE) ==> \initialized(&interface->netContext->dnsCache[k].interface);
 requires \forall integer k;0<=k<DNS_CACHE_SIZE && (interface->netContext->dnsCache[k].state!=DNS_STATE_NONE && interface->netContext->dnsCache[k].interface==interface) ==> \initialized(&interface->netContext->dnsCache[k].type);
 requires \forall integer k;0<=k<DNS_CACHE_SIZE && (interface->netContext->dnsCache[k].state!=DNS_STATE_NONE && interface->netContext->dnsCache[k].interface==interface && (interface->netContext->dnsCache[k].type==type || type==HOST_TYPE_ANY)) ==> \initialized(&interface->netContext->dnsCache[k].protocol);
 requires \forall integer k;0<=k<DNS_CACHE_SIZE && interface->netContext->dnsCache[k].state!=DNS_STATE_NONE ==> (interface->netContext->dnsCache[k].interface==\null || \object_pointer(interface->netContext->dnsCache[k].interface));
 terminates \true;
 exits \false;
 assigns \result \from interface->netContext,indirect:interface->netContext,indirect:name,indirect:interface,indirect:type,indirect:protocol,indirect:interface->netContext->dnsCache[0 .. DNS_CACHE_SIZE-1].state,indirect:interface->netContext->dnsCache[0 .. DNS_CACHE_SIZE-1].interface,indirect:interface->netContext->dnsCache[0 .. DNS_CACHE_SIZE-1].type,indirect:interface->netContext->dnsCache[0 .. DNS_CACHE_SIZE-1].protocol;
 ensures \result==\null <==> (\forall integer k;0<=k<DNS_CACHE_SIZE ==> !(interface->netContext->dnsCache[k].state!=DNS_STATE_NONE && interface->netContext->dnsCache[k].interface==interface && (interface->netContext->dnsCache[k].type==type || type==HOST_TYPE_ANY) && (interface->netContext->dnsCache[k].protocol==protocol || protocol==HOST_NAME_RESOLVER_ANY)));
 ensures \result!=\null ==> (\exists integer k;0<=k<DNS_CACHE_SIZE && \result==&interface->netContext->dnsCache[k] && (interface->netContext->dnsCache[k].state!=DNS_STATE_NONE && interface->netContext->dnsCache[k].interface==interface && (interface->netContext->dnsCache[k].type==type || type==HOST_TYPE_ANY) && (interface->netContext->dnsCache[k].protocol==protocol || protocol==HOST_NAME_RESOLVER_ANY)) && (\forall integer j;0<=j<k ==> !(interface->netContext->dnsCache[j].state!=DNS_STATE_NONE && interface->netContext->dnsCache[j].interface==interface && (interface->netContext->dnsCache[j].type==type || type==HOST_TYPE_ANY) && (interface->netContext->dnsCache[j].protocol==protocol || protocol==HOST_NAME_RESOLVER_ANY))));
*/
DnsCacheEntry *dnsFindEntry(NetInterface *interface,const char_t *name,HostType type,HostnameResolver protocol);
