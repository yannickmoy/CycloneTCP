/*@
 requires name!=\null ==> valid_read_string(name);
 requires name!=\null ==> \initialized(name+(0 .. strlen(name)));
 requires \valid_read(&interface->netContext);
 requires \initialized(&interface->netContext);
 requires \object_pointer(interface->netContext);
 requires \valid_read(interface->netContext->dnsCache+(0 .. DNS_CACHE_SIZE-1));
 requires \initialized(&interface->netContext->dnsCache[0 .. DNS_CACHE_SIZE-1].state);
 requires \forall integer k;0<=k<DNS_CACHE_SIZE && (interface->netContext->dnsCache[k].state!=DNS_STATE_NONE) ==> \initialized(&interface->netContext->dnsCache[k].interface);
 requires \forall integer k;0<=k<DNS_CACHE_SIZE && (interface->netContext->dnsCache[k].state!=DNS_STATE_NONE && interface->netContext->dnsCache[k].interface==interface) ==> \initialized(&interface->netContext->dnsCache[k].type);
 requires \forall integer k;0<=k<DNS_CACHE_SIZE && (interface->netContext->dnsCache[k].state!=DNS_STATE_NONE && interface->netContext->dnsCache[k].interface==interface && (interface->netContext->dnsCache[k].type==type || type==HOST_TYPE_ANY)) ==> \initialized(&interface->netContext->dnsCache[k].protocol);
 requires \forall integer k;0<=k<DNS_CACHE_SIZE && name!=\null && (interface->netContext->dnsCache[k].state!=DNS_STATE_NONE && interface->netContext->dnsCache[k].interface==interface && (interface->netContext->dnsCache[k].type==type || type==HOST_TYPE_ANY) && (interface->netContext->dnsCache[k].protocol==protocol || protocol==HOST_NAME_RESOLVER_ANY)) ==> valid_read_string(&interface->netContext->dnsCache[k].name[0]) && 0<=strlen(&interface->netContext->dnsCache[k].name[0])<=DNS_MAX_NAME_LEN;
 requires \forall integer k;0<=k<DNS_CACHE_SIZE && name!=\null && (interface->netContext->dnsCache[k].state!=DNS_STATE_NONE && interface->netContext->dnsCache[k].interface==interface && (interface->netContext->dnsCache[k].type==type || type==HOST_TYPE_ANY) && (interface->netContext->dnsCache[k].protocol==protocol || protocol==HOST_NAME_RESOLVER_ANY)) ==> \initialized(interface->netContext->dnsCache[k].name+(0 .. strlen(&interface->netContext->dnsCache[k].name[0])));
 requires \forall integer k;0<=k<DNS_CACHE_SIZE && interface->netContext->dnsCache[k].state!=DNS_STATE_NONE ==> (interface->netContext->dnsCache[k].interface==\null || \object_pointer(interface->netContext->dnsCache[k].interface));
 terminates \true;
 exits \false;
 assigns \result \from interface->netContext,indirect:interface->netContext,indirect:name,indirect:interface,indirect:type,indirect:protocol,indirect:name[0 .. (name==\null ? -1 : strlen(name))],indirect:interface->netContext->dnsCache[0 .. DNS_CACHE_SIZE-1].name[0 .. DNS_MAX_NAME_LEN],indirect:interface->netContext->dnsCache[0 .. DNS_CACHE_SIZE-1].state,indirect:interface->netContext->dnsCache[0 .. DNS_CACHE_SIZE-1].interface,indirect:interface->netContext->dnsCache[0 .. DNS_CACHE_SIZE-1].type,indirect:interface->netContext->dnsCache[0 .. DNS_CACHE_SIZE-1].protocol;
 ensures name==\null ==> (\result==\null <==> (\forall integer k;0<=k<DNS_CACHE_SIZE ==> !(interface->netContext->dnsCache[k].state!=DNS_STATE_NONE && interface->netContext->dnsCache[k].interface==interface && (interface->netContext->dnsCache[k].type==type || type==HOST_TYPE_ANY) && (interface->netContext->dnsCache[k].protocol==protocol || protocol==HOST_NAME_RESOLVER_ANY))));
 ensures \result!=\null ==> (\exists integer k;0<=k<DNS_CACHE_SIZE && \result==&interface->netContext->dnsCache[k] && (interface->netContext->dnsCache[k].state!=DNS_STATE_NONE && interface->netContext->dnsCache[k].interface==interface && (interface->netContext->dnsCache[k].type==type || type==HOST_TYPE_ANY) && (interface->netContext->dnsCache[k].protocol==protocol || protocol==HOST_NAME_RESOLVER_ANY)) && (name!=\null || (\forall integer j;0<=j<k ==> !(interface->netContext->dnsCache[j].state!=DNS_STATE_NONE && interface->netContext->dnsCache[j].interface==interface && (interface->netContext->dnsCache[j].type==type || type==HOST_TYPE_ANY) && (interface->netContext->dnsCache[j].protocol==protocol || protocol==HOST_NAME_RESOLVER_ANY)))));
*/
DnsCacheEntry *dnsFindEntry(NetInterface *interface,const char_t *name,HostType type,HostnameResolver protocol);
