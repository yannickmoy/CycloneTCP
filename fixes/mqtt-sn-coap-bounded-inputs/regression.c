#include "core/net.h"
#include "mqtt_sn/mqtt_sn_debug.h"
#include "coap/coap_server.h"
#include "coap/coap_server_observe.h"
#include <assert.h>
#include <limits.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static void ping(void)
{
   char *s = malloc(3);
   assert(s != NULL);
   memcpy(s,"abc",3);
   assert(mqttSnDumpPingReq(s,3) == NO_ERROR);
   free(s);
}
static void pingNormal(void)
{
   const char embedded[] = {'a',0,'b'};
   assert(mqttSnDumpPingReq(NULL,0) == NO_ERROR);
   assert(mqttSnDumpPingReq("ignored",0) == NO_ERROR);
   assert(mqttSnDumpPingReq("abcTAIL",3) == NO_ERROR);
   assert(mqttSnDumpPingReq(embedded,3) == NO_ERROR);
   assert(mqttSnDumpPingReq("",(size_t)INT_MAX+1) == NO_ERROR);
   puts("PING_NORMAL 5 PASS");
}
static void fill(CoapServerContext *c, CoapObserver *o, size_t count)
{
   memset(c,0,sizeof(*c));
   memset(o,0,count*sizeof(*o));
   c->numObservers = count;
   c->observers = o;
   c->remotePort = 1234;
}
static void coapNormal(void)
{
   CoapServerContext c;
   CoapObserver o[3], previous;
   CoapResource resource = {0};
   uint8_t token[8] = {1,2,3,4,5,6,7,8};
   size_t n, slot;
   for(n=0;n<=8;n++) for(slot=0;slot<3;slot++)
   {
      fill(&c,o,3);
      for(size_t j=0;j<slot;j++) o[j].state=COAP_OBSERVER_STATE_REGISTERED;
      if(slot) previous=o[0];
      CoapObserver *p=coapServerCreateObserver(&c,token,n,&resource);
      assert(p==&o[slot] && p->state==COAP_OBSERVER_STATE_REGISTERED);
      assert(p->tokenLen==n && (!n || !memcmp(p->token,token,n)));
      assert(p->resource==&resource && p->clientPort==1234 && p->type==COAP_TYPE_CON);
      if(slot) assert(!memcmp(&previous,&o[0],sizeof(previous)));
   }
   puts("COAP_NORMAL 27 PASS");
}
static void noSlot(void)
{
   CoapServerContext c;
   CoapObserver o[2];
   // Only the fields actually reached on the no-slot paths are initialized.
   c.numObservers=0;
   assert(coapServerCreateObserver(&c,NULL,SIZE_MAX,NULL)==NULL);
   c.numObservers=2;c.observers=o;
   o[0].state=COAP_OBSERVER_STATE_REGISTERED;o[1].state=COAP_OBSERVER_STATE_REGISTERED;
   assert(coapServerCreateObserver(&c,NULL,SIZE_MAX,NULL)==NULL);
   puts("NO_SLOT partial2 PASS");
}
static void oversized(void)
{
   CoapServerContext c;
   CoapObserver *o=malloc(sizeof(*o));
   size_t n=sizeof(*o)*2;
   uint8_t *token=malloc(n);
   assert(o && token);memset(token,0x44,n);fill(&c,o,1);
   CoapObserver *p=coapServerCreateObserver(&c,token,n,NULL);
   assert(p==NULL && o->state==COAP_OBSERVER_STATE_UNREGISTERED);
   free(token);free(o);puts("OVERSIZED rejected PASS");
}
static void zeroNull(void)
{
   CoapServerContext c;CoapObserver o[1];fill(&c,o,1);
   assert(coapServerCreateObserver(&c,NULL,0,NULL)==o && o->tokenLen==0);
   puts("ZERO_NULL PASS");
}
static void invalid(void)
{
   CoapServerContext c;
   CoapObserver o[1];
   uint8_t token[9]={0};
   const size_t lengths[]={9,SIZE_MAX,1};
   for(size_t i=0;i<3;i++)
   {
      fill(&c,o,1);unsigned char before[sizeof(o)];memcpy(before,o,sizeof(o));
      assert(coapServerCreateObserver(&c,i==2?NULL:token,lengths[i],NULL)==NULL);
      assert(!memcmp(before,o,sizeof(o)));
   }
   puts("INVALID token9 max null_positive 3 PASS");
}
int main(int argc,char **argv)
{
   assert(argc==2);
   if(!strcmp(argv[1],"ping"))ping();
   else if(!strcmp(argv[1],"ping-normal"))pingNormal();
   else if(!strcmp(argv[1],"coap-normal"))coapNormal();
   else if(!strcmp(argv[1],"no-slot"))noSlot();
   else if(!strcmp(argv[1],"oversized"))oversized();
   else if(!strcmp(argv[1],"invalid"))invalid();
   else if(!strcmp(argv[1],"zero-null"))zeroNull();
   else assert(0);
   return 0;
}
