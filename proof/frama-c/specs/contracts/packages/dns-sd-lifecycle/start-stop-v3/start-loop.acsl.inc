/*@
   loop invariant bound: 0 <= i <= \at(context->numServices,Pre);
   loop invariant count_preserved: context->numServices == \at(context->numServices,Pre);
   loop invariant count_initialized: \initialized(&context->numServices);
   loop invariant network_preserved: context->netContext == \at(context->netContext,Pre);
   loop invariant network_initialized: \initialized(&context->netContext);
   loop invariant list_preserved: \at(context->numServices,Pre) > 0 ==> context->services == \at(context->services,Pre);
   loop invariant list_initialized: \at(context->numServices,Pre) > 0 ==> \initialized(&context->services);
   loop invariant running_value: context->running == 1;
   loop invariant running_initialized: \initialized(&context->running);
   loop invariant visited_values: \forall integer j; 0 <= j < i ==> \at(context->services,Pre)[j].state == MDNS_STATE_INIT;
   loop invariant visited_initialized: \forall integer j; 0 <= j < i ==> \initialized(&\at(context->services,Pre)[j].state);
   loop assigns i, \at(context->services,Pre)[0 .. \at(context->numServices,Pre)-1].state;
   loop variant \at(context->numServices,Pre)-i;
*/
