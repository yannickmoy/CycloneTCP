#define _GNU_SOURCE
#include <unistd.h>
#include "core/net.h"
#include "dns_sd/dns_sd_responder.h"
#include "debug.h"
#include <assert.h>
#include <stddef.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/mman.h>
#ifndef USE_NO_RTOS
#error The candidate is specific to the measured no-RTOS backend
#endif
#if NET_RTOS_SUPPORT != DISABLED || DNS_SD_RESPONDER_SUPPORT != ENABLED
#error Unexpected lifecycle profile
#endif
#if defined(DNS_SD_TRACE_LEVEL) && DNS_SD_TRACE_LEVEL >= TRACE_LEVEL_INFO
#error Trace-active Init needs a different frame specification
#endif

static unsigned active, phase, set_count, event_count;
static unsigned positive, init_calls, deinit_calls, helper_calls;
static DnsSdResponderContext *tracked;
static DnsSdResponderService *tracked_services;
static NetInterface *tracked_interface;
static NetContext *tracked_net;
static unsigned tracked_count;
static char events[128];
static void event(char value)
{
   if(active) {
      assert(event_count + 1 < sizeof(events));
      events[event_count++] = value; events[event_count] = 0;
   }
}
void *__real_memset(void *, int, size_t);
void *__wrap_memset(void *p, int value, size_t size)
{
   if(active) {
      assert(value == 0);
      if(phase == 1 && set_count != 0) {
         assert(set_count <= tracked_count);
         assert(p == &tracked_services[set_count - 1] && size == sizeof(*tracked_services));
      } else {
         assert(p == tracked && size == sizeof(*tracked));
      }
      set_count++; event('M');
   }
   return __real_memset(p, value, size);
}
void __real_netLock(NetContext *);
void __wrap_netLock(NetContext *n) { if(active) assert(n == tracked_net); event('L'); __real_netLock(n); }
void __real_netUnlock(NetContext *);
void __wrap_netUnlock(NetContext *n)
{
   if(active) {
      assert(n == tracked_net);
      assert(tracked_interface->dnsSdResponderContext == (phase == 1 ? tracked : NULL));
   }
   event('U'); __real_netUnlock(n);
}
void __real_osAcquireMutex(OsMutex *);
void __wrap_osAcquireMutex(OsMutex *m) { if(active) assert(m == &tracked_net->mutex); event('A'); __real_osAcquireMutex(m); }
void __real_osReleaseMutex(OsMutex *);
void __wrap_osReleaseMutex(OsMutex *m) { if(active) assert(m == &tracked_net->mutex); event('R'); __real_osReleaseMutex(m); }
#define MATCH(fn) _Static_assert(__builtin_types_compatible_p(__typeof__(&fn), __typeof__(&__real_ ## fn)), "real " #fn); _Static_assert(__builtin_types_compatible_p(__typeof__(&fn), __typeof__(&__wrap_ ## fn)), "wrap " #fn)
MATCH(memset); MATCH(netLock); MATCH(netUnlock); MATCH(osAcquireMutex); MATCH(osReleaseMutex);
static void abort_callback(DnsSdResponderService *service, NetInterface *interface, MdnsState state)
{
   (void) service; (void) interface; (void) state;
   fputs("UNEXPECTED_CALLBACK\n", stderr); abort();
}
_Static_assert(__builtin_types_compatible_p(__typeof__(&abort_callback), DnsSdStateChangeCallback), "callback type");
static void begin(unsigned kind, DnsSdResponderContext *c, NetInterface *i, NetContext *n, DnsSdResponderService *s, unsigned count)
{
   phase=kind; tracked=c; tracked_interface=i; tracked_net=n; tracked_services=s; tracked_count=count;
   set_count=event_count=0; events[0]=0; active=1;
}
static void zero_bytes(const void *p, size_t n) { const unsigned char *b=p; for(size_t k=0;k<n;k++) assert(b[k]==0); }
static void network(NetContext *n, NetInterface *i)
{
   memset(n,0xa5,sizeof(*n)); memset(i,0,sizeof(*i)); i->netContext=n;
}
static DnsSdResponderSettings settings_for(NetInterface *i, DnsSdResponderService *s, unsigned count, unsigned flags)
{
   DnsSdResponderSettings x;
   memset(&x,0,sizeof(x)); x.interface=i; x.services=s; x.numServices=count;
   x.numAnnouncements=(flags&1)?2:0; x.ttl=(flags&2)?4500:0; x.stateChangeEvent=(flags&4)?abort_callback:NULL;
   return x;
}
static void success(DnsSdResponderContext *c, const DnsSdResponderSettings *input, const DnsSdResponderSettings *saved)
{
   unsigned count=saved->numServices;
   begin(1,c,saved->interface,saved->interface->netContext,saved->services,count);
   assert(dnsSdResponderInit(c,input)==NO_ERROR); active=0; init_calls++;
   assert(set_count==count+1 && event_count==count+5);
   for(unsigned k=0;k<count+1;k++) assert(events[k]=='M');
   assert(!strcmp(events+count+1,"LAUR"));
   assert(c->interface==saved->interface && c->netContext==saved->interface->netContext);
   assert(c->numServices==count && c->services==saved->services);
   assert(c->numAnnouncements==saved->numAnnouncements && c->ttl==saved->ttl);
   assert(c->stateChangeEvent==saved->stateChangeEvent && c->running==FALSE);
   assert(saved->interface->dnsSdResponderContext==c);
   DnsSdResponderService expected;
   memset(&expected,0,sizeof(expected)); expected.context=c; expected.state=MDNS_STATE_INIT;
   for(unsigned k=0;k<count;k++) assert(!memcmp(&saved->services[k],&expected,sizeof(expected)));
   size_t extent=count*sizeof(*saved->services);
   unsigned char *before=malloc(extent); assert(before); memcpy(before,saved->services,extent);
   begin(2,c,saved->interface,c->netContext,NULL,0); dnsSdResponderDeinit(c); active=0; deinit_calls++;
   assert(set_count==1 && !strcmp(events,"LAURM")); zero_bytes(c,sizeof(*c));
   assert(saved->interface->dnsSdResponderContext==NULL);
   assert(!memcmp(before,saved->services,extent)); free(before); positive++;
}
static void matrix(void)
{
   for(unsigned n=1;n<=3;n++) for(unsigned flags=0;flags<8;flags++) {
      NetContext net; NetInterface i; DnsSdResponderContext c; DnsSdResponderService services[3];
      network(&net,&i); memset(&c,0xa5,sizeof(c)); memset(services,0xa5,sizeof(services));
      DnsSdResponderSettings s=settings_for(&i,services,n,flags); success(&c,&s,&s);
   }
}
static void settings_in_services(void)
{
   NetContext net; NetInterface i; DnsSdResponderContext c;
   network(&net,&i); memset(&c,0xa5,sizeof(c));
   void *storage=malloc(2*sizeof(DnsSdResponderService)); assert(storage);
   memset(storage,0xa5,2*sizeof(DnsSdResponderService));
   DnsSdResponderSettings saved=settings_for(&i,storage,2,7);
   memcpy(storage,&saved,sizeof(saved));
   success(&c,storage,&saved); free(storage);
}
static NetContext const_net;
static NetInterface const_interface;
static DnsSdResponderService const_services[2];
static const DnsSdResponderSettings const_settings={&const_interface,2,const_services,2,4500,abort_callback};
static const DnsSdResponderContext readonly_context={0};
static void declared_const_settings(void)
{
   DnsSdResponderContext c; network(&const_net,&const_interface); memset(&c,0xa5,sizeof(c));
   memset(const_services,0xa5,sizeof(const_services)); success(&c,&const_settings,&const_settings);
}
static void early(void)
{
   for(unsigned mode=0;mode<6;mode++) {
      DnsSdResponderSettings s; NetInterface i; DnsSdResponderService service;
      memset(&s,0xa5,sizeof(s)); memset(&i,0xa5,sizeof(i)); memset(&service,0xa5,sizeof(service));
      DnsSdResponderContext *c=(DnsSdResponderContext *)&readonly_context;
      const DnsSdResponderSettings *sp=&s;
      if(mode==0)c=NULL;
      if(mode==1)sp=NULL;
      if(mode==2){c=NULL;sp=NULL;}
      if(mode==3)s.interface=NULL;
      if(mode==4){s.interface=&i;s.services=NULL;}
      if(mode==5){s.interface=&i;s.services=&service;s.numServices=0;}
      begin(1,c,NULL,NULL,NULL,0);
      assert(dnsSdResponderInit(c,sp)==ERROR_INVALID_PARAMETER); active=0; init_calls++;
      assert(set_count==0 && event_count==0); positive++;
   }
}
static void sparse_deinit(void)
{
   NetContext net; NetInterface i; DnsSdResponderContext c,other;
   network(&net,&i); memset(&c,0xa5,sizeof(c)); c.netContext=&net; c.interface=&i;
   i.dnsSdResponderContext=&other;
   begin(2,&c,&i,&net,NULL,0); dnsSdResponderDeinit(&c); active=0; deinit_calls++;
   assert(set_count==1 && !strcmp(events,"LAURM")); zero_bytes(&c,sizeof(c));
   assert(i.dnsSdResponderContext==NULL); positive++;
   begin(2,NULL,NULL,NULL,NULL,0); dnsSdResponderDeinit(NULL); active=0; deinit_calls++;
   assert(set_count==0 && event_count==0); positive++;
}
static void helpers(void)
{
   unsigned char bytes[8]; memset(bytes,0x55,sizeof(bytes));
   osAcquireMutex(NULL); osReleaseMutex(NULL); helper_calls+=2;
   for(unsigned k=0;k<sizeof(bytes);k++)assert(bytes[k]==0x55);
}
static void controls(unsigned mode)
{
   NetContext net; NetInterface i; DnsSdResponderContext c; DnsSdResponderService service;
   network(&net,&i); memset(&c,0xa5,sizeof(c)); memset(&service,0xa5,sizeof(service));
   DnsSdResponderSettings s=settings_for(&i,&service,1,7); c.netContext=&net; c.interface=&i;
   if(mode==1){void *p=malloc(1);assert(p);dnsSdResponderInit(&c,p);}
   if(mode==2){i.netContext=NULL;dnsSdResponderInit(&c,&s);}
   if(mode==3){s.services=NULL;error_t e=dnsSdResponderInit(&c,&s);assert(e==ERROR_INVALID_PARAMETER);fputs("FALSE_EARLY_SUCCESS\n",stderr);assert(e==NO_ERROR);}
   if(mode==4){long pages=sysconf(_SC_PAGESIZE);assert(pages>0 && (size_t)pages>=sizeof(service));void*p=mmap(NULL,(size_t)pages,PROT_READ|PROT_WRITE,MAP_PRIVATE|MAP_ANONYMOUS,-1,0);assert(p!=MAP_FAILED);memset(p,0xa5,(size_t)pages);assert(mprotect(p,(size_t)pages,PROT_READ)==0);s.services=p;dnsSdResponderInit(&c,&s);}
   if(mode==5){size_t n=sizeof(c)>sizeof(s)?sizeof(c):sizeof(s);void*p=malloc(n);assert(p);memset(p,0xa5,n);memcpy(p,&s,sizeof(s));dnsSdResponderInit(p,p);}
   if(mode==6){c.interface=NULL;dnsSdResponderDeinit(&c);}
   if(mode==7){c.netContext=NULL;dnsSdResponderDeinit(&c);}
   /* Incompatible object views: an ABI observation, not a required negative result. */
   if(mode==8){size_t off=offsetof(NetInterface,dnsSdResponderContext),n=sizeof(i)>off+sizeof(c)?sizeof(i):off+sizeof(c);unsigned char*p=malloc(n);assert(p);memset(p,0xa5,n);NetInterface*ip=(NetInterface*)p;DnsSdResponderContext*cp=(DnsSdResponderContext*)(p+off);cp->netContext=&net;cp->interface=ip;dnsSdResponderDeinit(cp);fputs("ALIAS_COMPLETED\n",stdout);exit(0);}
   if(mode==9){assert(dnsSdResponderInit(&c,&s)==NO_ERROR);fputs("FALSE_INIT_RUNNING\n",stderr);assert(c.running!=FALSE);}
   if(mode==10){dnsSdResponderDeinit(NULL);fputs("FALSE_DEINIT_RETURN\n",stderr);assert(0);}
   if(mode==11){unsigned value=3;osAcquireMutex(NULL);osReleaseMutex(NULL);fputs("FALSE_MUTEX_MUTATION\n",stderr);assert(value==4);}
   if(mode==12)abort_callback(&service,&i,MDNS_STATE_INIT);
   fputs("CONTROL_RETURNED\n",stderr); exit(99);
}
int main(int argc,char **argv)
{
   assert(argc==2); unsigned mode=(unsigned)strtoul(argv[1],NULL,10);
   if(mode){controls(mode);return 99;}
   matrix(); settings_in_services(); declared_const_settings(); early(); sparse_deinit(); helpers();
   assert(positive==34 && init_calls==32 && deinit_calls==28 && helper_calls==2);
   printf("POSITIVE=%u INIT_CALLS=%u DEINIT_CALLS=%u HELPER_CALLS=%u\n",positive,init_calls,deinit_calls,helper_calls);
   return 0;
}
