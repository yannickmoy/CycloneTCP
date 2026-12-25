"""Check actual callback-table insertion, exact first-free updates and non-invocation."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();profile=run/'core__net_misc.c';native=profile/'native-command.txt';control=out/'control.c'
control.write_text(r'''#include "core/net_misc.c"
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
_Static_assert(NET_MAX_LINK_CHANGE_CALLBACKS==6 && NET_MAX_TIMER_CALLBACKS==6 && sizeof(systime_t)==4,"Reviewed six-slot and uint32 time profile");
static unsigned invoked;
static void link1(NetInterface *i,bool_t state,void *p){(void)i;(void)state;(void)p;invoked++;}
static void link2(NetInterface *i,bool_t state,void *p){(void)i;(void)state;(void)p;invoked++;}
static void timer1(void *p){(void)p;invoked++;}
static void timer2(void *p){(void)p;invoked++;}
int main(void) {
 NetContext context,want;NetInterface interfaces[2],interfaces_before[2];char payload[3],payload_before[3];
 NetInterface *ifaces[]={NULL,interfaces,interfaces+1,interfaces+2};void *params[]={NULL,payload,payload+1,payload+3,&context};
 NetLinkChangeCallback links[]={NULL,link1,link2};NetTimerCallback timers[]={NULL,timer1,timer2};
 const systime_t periods[]={0,1,2,65535,65536,0x80000000U,UINT32_MAX-1,UINT32_MAX};unsigned link_calls=0,timer_calls=0;
 memset(interfaces,0x55,sizeof interfaces);memcpy(interfaces_before,interfaces,sizeof interfaces);memset(payload,0x33,sizeof payload);memcpy(payload_before,payload,sizeof payload);
 for(unsigned pattern=0;pattern<16;pattern++)for(unsigned mask=0;mask<64;mask++)for(unsigned cb=0;cb<3;cb++)for(unsigned arg=0;arg<5;arg++) {
  int first_free=-1;for(int k=5;k>=0;k--)if(!(mask&(1U<<k)))first_free=k;
  for(unsigned iface=0;iface<4;iface++) {
   memset(&context,pattern*17,sizeof context);
   for(unsigned k=0;k<6;k++){context.linkChangeCallbacks[k].callback=(mask&(1U<<k))?(k%2?link1:link2):NULL;context.linkChangeCallbacks[k].interface=interfaces;context.linkChangeCallbacks[k].param=payload;}
   memcpy(&want,&context,sizeof context);
   if(first_free>=0){want.linkChangeCallbacks[first_free].interface=ifaces[iface];want.linkChangeCallbacks[first_free].callback=links[cb];want.linkChangeCallbacks[first_free].param=params[arg];}
   error_t result=netAttachLinkChangeCallback(&context,ifaces[iface],links[cb],params[arg]);link_calls++;
   assert(result==(first_free<0?ERROR_OUT_OF_RESOURCES:NO_ERROR));assert(memcmp(&context,&want,sizeof context)==0);assert(invoked==0);
  }
  for(unsigned period=0;period<8;period++) {
   memset(&context,pattern*17,sizeof context);
   for(unsigned k=0;k<6;k++){context.timerCallbacks[k].callback=(mask&(1U<<k))?(k%2?timer1:timer2):NULL;context.timerCallbacks[k].param=payload;}
   memcpy(&want,&context,sizeof context);
   if(first_free>=0){want.timerCallbacks[first_free].timerValue=0;want.timerCallbacks[first_free].timerPeriod=periods[period];want.timerCallbacks[first_free].callback=timers[cb];want.timerCallbacks[first_free].param=params[arg];}
   error_t result=netAttachTimerCallback(&context,periods[period],timers[cb],params[arg]);timer_calls++;
   assert(result==(first_free<0?ERROR_OUT_OF_RESOURCES:NO_ERROR));assert(memcmp(&context,&want,sizeof context)==0);assert(invoked==0);
  }
  assert(memcmp(interfaces,interfaces_before,sizeof interfaces)==0);assert(memcmp(payload,payload_before,sizeof payload)==0);
 }
 assert(link_calls==61440 && timer_calls==122880);printf("link_calls=%u; timer_calls=%u; exact first-free oracle, complete frames and no callback invocation passed\n",link_calls,timer_calls);
}
''')
extra={native,control,profile/'config/net_config.h',pathlib.Path(__file__).resolve()};before=v.inputs(extra);v.write_json(out/'inputs-before.json',before)
a=shlex.split(native.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(out/'control')]
try:v.command_run(a,out,'compile');v.command_run([str(out/'control')],out,'run')
finally:
 after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);v.write_json(out/'status.json',{'inputs_unchanged':before==after})
assert before==after;text=(out/'run.log').read_text();m=re.search(r'link_calls=(\d+); timer_calls=(\d+);',text);assert m
v.write_json(out/'result.json',{'inputs_unchanged':True,'actual_calls':int(m[1])+int(m[2]),'link_calls':int(m[1]),'timer_calls':int(m[2]),'scope':'Actual default six-slot tables. Every occupancy mask, NULL/two real callbacks, NULL/live/one-past/self opaque parameters, four interface pointers, eight uint32 timer boundaries and sixteen complete object patterns. Complete context/pointee frames and no invocation. Native cases are bounded; partial initialization and full uint32 period are covered by formal callers.'});print(text)
