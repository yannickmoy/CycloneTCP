"""Native callback-table operations, full port domain and byte frames; callbacks never invoked."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);a=p.parse_args();run=a.run.resolve();out=a.out.resolve();out.mkdir();results=[]
for item in json.load((b/'udp-callbacks-contexts.json').open()):
 fn=item['fn'];w=out/fn;w.mkdir();reg=fn=='udpRegisterRxCallback';profile=run/'core__udp.c';native=profile/'native-command.txt';control=w/'control.c'
 control.write_text('#define MODE_REG '+str(int(reg))+'\n'+r'''#include "core/udp.c"
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
_Static_assert(UDP_SUPPORT==ENABLED && UDP_CALLBACK_TABLE_SIZE==20,"Reviewed active profile");
static unsigned invoked=0;static unsigned long count=0;
static void cbA(NetInterface *i,const IpPseudoHeader *p,const UdpHeader *h,const NetBuffer *b,size_t n,const NetRxAncillary *a,void *v){invoked++;}
static void cbB(NetInterface *i,const IpPseudoHeader *p,const UdpHeader *h,const NetBuffer *b,size_t n,const NetRxAncillary *a,void *v){invoked++;}
static void test(uint16_t port,unsigned variant,int first_free,int match_slot){
 NetContext context,expected;NetInterface interfaces[2],saved[2];char_t bytes[2]={17,29};memset(&context,(unsigned char)(port+variant),sizeof context);memset(interfaces,0x3C,sizeof interfaces);interfaces[0].netContext=&context;interfaces[1].netContext=&context;memcpy(saved,interfaces,sizeof interfaces);
 for(unsigned k=0;k<20;k++){
  UdpRxCallbackEntry *e=&context.udpCallbackTable[k];unsigned pick=(port+k*7+variant)%5;
  e->callback=pick==0?NULL:pick%2?cbA:cbB;e->port=(uint16_t)(port+(k%3==0?0:1));e->interface=k%3==0?&interfaces[0]:k%3==1?&interfaces[1]:NULL;e->param=k%3==0?NULL:k%3==1?bytes:bytes+2;
  if(first_free>=0)e->callback=((int)k==first_free)?NULL:cbA;
  if(!MODE_REG && match_slot>=0){e->callback=cbA;e->port=(uint16_t)(port+1);e->interface=&interfaces[0];if((int)k==match_slot)e->port=port;}
 }
#if MODE_REG
 if(variant==3)for(unsigned k=0;k<20;k++)context.udpCallbackTable[k].callback=cbA;
 NetInterface *iface=variant==2?NULL:&interfaces[0];UdpRxCallback callback=variant==1?NULL:cbB;void *param=variant%3==0?NULL:variant%3==1?bytes:bytes+2;
 memcpy(&expected,&context,sizeof context);error_t want=ERROR_INVALID_PARAMETER;
 if(iface&&callback){want=ERROR_OUT_OF_RESOURCES;unsigned first=20;for(unsigned k=20;k>0;k--)if(expected.udpCallbackTable[k-1].callback==NULL)first=k-1;if(first<20){expected.udpCallbackTable[first].interface=iface;expected.udpCallbackTable[first].port=port;expected.udpCallbackTable[first].callback=callback;expected.udpCallbackTable[first].param=param;want=NO_ERROR;}}
 error_t got=udpRegisterRxCallback(iface,port,callback,param);
#else
 if(variant==3)for(unsigned k=0;k<20;k++)context.udpCallbackTable[k].callback=NULL;
 NetInterface *iface=variant==2?NULL:&interfaces[0];memcpy(&expected,&context,sizeof context);error_t want=iface?ERROR_FAILURE:ERROR_INVALID_PARAMETER;
 if(iface)for(unsigned k=0;k<20;k++)if(expected.udpCallbackTable[k].callback&&expected.udpCallbackTable[k].port==port&&expected.udpCallbackTable[k].interface==iface){expected.udpCallbackTable[k].callback=NULL;want=NO_ERROR;}
 error_t got=udpUnregisterRxCallback(iface,port);
#endif
 count++;assert(got==want);assert(memcmp(&context,&expected,sizeof context)==0);assert(memcmp(interfaces,saved,sizeof interfaces)==0);assert(bytes[0]==17&&bytes[1]==29&&invoked==0);
}
int main(void){
 for(unsigned port=0;port<65536;port++)for(unsigned variant=0;variant<4;variant++)test((uint16_t)port,variant,-1,-1);
 uint16_t boundaries[]={0,1,53,65535};for(unsigned p=0;p<4;p++)for(int slot=0;slot<=20;slot++)for(unsigned variant=0;variant<4;variant++)test(boundaries[p],variant,slot,slot<20?slot:-1);
 NetContext fresh;NetInterface iface,unused;iface.netContext=&fresh;
#if MODE_REG
 fresh.udpCallbackTable[0].callback=NULL;assert(udpRegisterRxCallback(&iface,65535,cbB,NULL)==NO_ERROR);count++;assert(fresh.udpCallbackTable[0].interface==&iface && fresh.udpCallbackTable[0].port==65535 && fresh.udpCallbackTable[0].callback==cbB && fresh.udpCallbackTable[0].param==NULL);
 char_t opaque[2]={17,29};for(unsigned k=0;k<2;k++){fresh.udpCallbackTable[0].callback=NULL;void *param=k?opaque+2:opaque;assert(udpRegisterRxCallback(&iface,53,cbA,param)==NO_ERROR);count++;assert(fresh.udpCallbackTable[0].interface==&iface && fresh.udpCallbackTable[0].port==53 && fresh.udpCallbackTable[0].callback==cbA && fresh.udpCallbackTable[0].param==param);assert(opaque[0]==17 && opaque[1]==29);}
 for(unsigned k=0;k<20;k++)fresh.udpCallbackTable[k].callback=cbA;assert(udpRegisterRxCallback(&iface,0,cbB,NULL)==ERROR_OUT_OF_RESOURCES);count++;
 assert(udpRegisterRxCallback(&unused,0,NULL,NULL)==ERROR_INVALID_PARAMETER);count++;
 assert(udpRegisterRxCallback(NULL,65535,cbA,NULL)==ERROR_INVALID_PARAMETER);count++;
#else
 for(unsigned k=0;k<20;k++)fresh.udpCallbackTable[k].callback=NULL;assert(udpUnregisterRxCallback(&iface,65535)==ERROR_FAILURE);count++;
 for(unsigned k=0;k<20;k++)if(k==0||k==10||k==19){fresh.udpCallbackTable[k].callback=cbA;fresh.udpCallbackTable[k].port=321;fresh.udpCallbackTable[k].interface=&iface;}
 assert(udpUnregisterRxCallback(&iface,321)==NO_ERROR);count++;for(unsigned k=0;k<20;k++)assert(fresh.udpCallbackTable[k].callback==NULL);
 assert(udpUnregisterRxCallback(&iface,321)==ERROR_FAILURE);count++;
 assert(udpUnregisterRxCallback(NULL,0)==ERROR_INVALID_PARAMETER);count++;
#endif
 assert(invoked==0 && count==(MODE_REG?262486:262484));printf("actual_calls=%lu; full uint16 ports, error/full/empty/matching states, each table position, fresh partial initialization, complete context/interface/opaque frames; callbacks_invoked=%u\n",count,invoked);
}
''')
 extra={native,control,profile/'config/net_config.h',pathlib.Path(__file__),run/'run-inputs.json'};before=v.inputs(extra);v.write_json(w/'inputs-before.json',before);cmd=shlex.split(native.read_text());cmd.remove('-fsyntax-only');cmd[-1]=str(control);cmd+=['-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(w/'control')]
 try:v.command_run(cmd,w,'compile');v.command_run([str(w/'control')],w,'run')
 finally:
  after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);v.write_json(w/'status.json',{'inputs_unchanged':before==after})
 assert before==after;text=(w/'run.log').read_text();m=re.search(r'actual_calls=(\d+);',text);assert m;result={'function':fn,'actual_calls':int(m[1]),'scope':'All65536 ports with four state/invalid-input modes; four boundary ports at every slot/full-table control; minimal fresh-state checks; full context/interface/opaque frames. Stored callback addresses are never invoked.'};v.write_json(w/'result.json',result);results.append(result);print(fn,text,flush=True)
v.write_json(out/'result.json',results)
