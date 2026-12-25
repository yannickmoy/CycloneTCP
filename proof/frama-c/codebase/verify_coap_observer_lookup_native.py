"""Check actual observer lookup and IP comparator with a separate first-match oracle."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();profile=run/'coap__coap_server_observe.c';native=profile/'native-command.txt';control=out/'control.c'
control.write_text(r'''#include "coap/coap_server_observe.c"
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
static unsigned long calls;
static int addressEqual(const IpAddr *a,const IpAddr *b){
 if(a->length!=b->length)return 0;
 if(a->length==0)return 1;
 if(a->length==4)return a->ipv4Addr==b->ipv4Addr;
 if(a->length==16){for(unsigned j=0;j<16;j++)if(a->ipv6Addr.b[j]!=b->ipv6Addr.b[j])return 0;return 1;}
 return 0;
}
static void check(unsigned seed,unsigned count,unsigned mask,unsigned n,unsigned family,unsigned selector){
 CoapServerContext context;memset(&context,0,sizeof context);CoapObserver values[6];memset(values,(int)seed,sizeof values);NetInterface interface,other;uint8_t token[8];
 for(unsigned j=0;j<8;j++)token[j]=(uint8_t)(seed+29*j);
 context.numObservers=count;context.observers=values+1;context.localInterface=&interface;context.remotePort=(uint16_t)(seed*257U);
 context.localIpAddr.length=context.remoteIpAddr.length=family==0?0:family==1?4:16;
 if(family==1){context.localIpAddr.ipv4Addr=seed*16843009U;context.remoteIpAddr.ipv4Addr=~context.localIpAddr.ipv4Addr;}
 if(family==2)for(unsigned j=0;j<16;j++){context.localIpAddr.ipv6Addr.b[j]=(uint8_t)(seed+j);context.remoteIpAddr.ipv6Addr.b[j]=(uint8_t)(255-seed-j);}
 for(unsigned j=0;j<count;j++){
  CoapObserver *o=values+j+1;o->state=(mask&(1U<<j))?(CoapObserverState)(seed*16843009U+1U):COAP_OBSERVER_STATE_UNREGISTERED;
  o->interface=&interface;o->serverIpAddr=context.localIpAddr;o->clientIpAddr=context.remoteIpAddr;o->clientPort=context.remotePort;o->tokenLen=n;memcpy(o->token,token,8);
  unsigned change=selector==6?0:(selector+j)%6;
  if(change==1)o->interface=&other;
  if(change==2)o->serverIpAddr.length=17;
  if(change==3)o->clientIpAddr.length=17;
  if(change==4)o->clientPort^=1;
  if(change==5 && n)o->token[n-1]^=1;
 }
 CoapObserver *expected=NULL;
 for(unsigned j=count;j>0;j--){CoapObserver *o=values+j;int equal=1;for(unsigned k=0;k<n;k++)if(o->token[k]!=token[k])equal=0;
  if(o->state && o->interface==context.localInterface && addressEqual(&o->serverIpAddr,&context.localIpAddr) && addressEqual(&o->clientIpAddr,&context.remoteIpAddr) && o->clientPort==context.remotePort && o->tokenLen==n && equal)expected=o;
 }
 unsigned char contextBefore[sizeof context],tableBefore[sizeof values];memcpy(contextBefore,&context,sizeof context);memcpy(tableBefore,values,sizeof values);
 CoapObserver *result=coapServerFindObserver(&context,token,n);calls++;assert(result==expected);assert(memcmp(contextBefore,&context,sizeof context)==0 && memcmp(tableBefore,values,sizeof values)==0);
 for(unsigned j=0;j<8;j++)assert(token[j]==(uint8_t)(seed+29*j));
}
int main(void){
 _Static_assert(sizeof(CoapObserverState)==4 && (CoapObserverState)-1>0,"uint32 state domain");
 for(unsigned seed=0;seed<256;seed++)for(unsigned count=0;count<=4;count++)for(unsigned mask=0;mask<16;mask++)for(unsigned n=0;n<=8;n++)for(unsigned family=0;family<3;family++)for(unsigned selector=0;selector<7;selector++)check(seed,count,mask,n,family,selector);
 CoapServerContext empty;empty.numObservers=0;assert(coapServerFindObserver(&empty,NULL,SIZE_MAX)==NULL);calls++;
 static const CoapObserver readonly[2]={{0},{0}};CoapServerContext inactive;inactive.numObservers=2;inactive.observers=(CoapObserver *)readonly;assert(coapServerFindObserver(&inactive,NULL,SIZE_MAX)==NULL);calls++;
 CoapObserver fresh;fresh.state=0;inactive.numObservers=1;inactive.observers=&fresh;assert(coapServerFindObserver(&inactive,NULL,SIZE_MAX)==NULL);calls++;
 NetInterface interface;fresh.state=(CoapObserverState)UINT32_MAX;fresh.interface=&interface;inactive.localInterface=NULL;assert(coapServerFindObserver(&inactive,NULL,SIZE_MAX)==NULL);calls++;
 CoapServerContext match;memset(&match,0,sizeof match);memset(&fresh,0,sizeof fresh);fresh.state=(CoapObserverState)UINT32_MAX;match.numObservers=UINT32_MAX;match.observers=&fresh;uint8_t unwritten;assert(coapServerFindObserver(&match,&unwritten,0)==&fresh);calls++;
 for(unsigned seed=0;seed<256;seed++){fresh.tokenLen=8;for(unsigned j=0;j<8;j++)fresh.token[j]=(uint8_t)(seed+j);assert(coapServerFindObserver(&match,fresh.token,8)==&fresh);calls++;}
 printf("actual_calls=%lu; first-match oracle, IPv4/IPv6, frames and short circuits passed\n",calls);
}
''')
extra={native,control,run/'run-inputs.json',profile/'config/net_config.h',pathlib.Path(__file__).resolve()};before=v.inputs(extra);v.write_json(out/'inputs-before.json',before)
try:
 a=shlex.split(native.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a += ['core/ip.c','-O1','-g','-fno-builtin-memcmp','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(out/'control')];v.command_run(a,out,'compile');v.command_run([str(out/'control')],out,'run')
finally:
 after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);v.write_json(out/'status.json',{'inputs_unchanged':before==after})
assert before==after;text=(out/'run.log').read_text();m=re.search(r'actual_calls=(\d+);',text);assert m and int(m[1])==3870981;v.write_json(out/'result.json',{'actual_calls':int(m[1]),'inputs_unchanged':True,'scope':'Actual lookup and actual IP comparator; ASan/UBSan, independent reverse-walk match oracle and full byte frames. 256 token/state seeds, five counts,16 active masks,nine token lengths, unspecified/IPv4/IPv6 families, seven endpoint/token mismatch layouts. Minimal inactive, interface-mismatch and empty paths; read-only inactive table; UINT_MAX immediate match and256 self-token aliases. No libc implementation proof.'});print(text)
