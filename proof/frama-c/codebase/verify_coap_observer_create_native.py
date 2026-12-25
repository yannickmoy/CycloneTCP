"""Check actual observer creation, byte frames and supported token aliases with sanitizers."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();profile=run/'coap__coap_server_observe.c';native=profile/'native-command.txt';control=out/'control.c'
control.write_text(r'''#include "coap/coap_server_observe.c"
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
#include <stddef.h>
static unsigned long calls;
static void check(unsigned seed,unsigned count,unsigned mask,unsigned n,unsigned alias){
 CoapServerContext context;memset(&context,0,sizeof context);
 CoapObserver values[6];unsigned char *bytes=(unsigned char *)values;
 for(size_t j=0;j<sizeof values;j++)bytes[j]=(unsigned char)(seed+37*j);
 CoapResource resource;NetInterface interface;uint8_t token[8];
 for(unsigned j=0;j<8;j++)token[j]=(uint8_t)(seed+29*j);
 context.numObservers=count;context.observers=values+1;context.localInterface=&interface;
 memset(&context.localIpAddr,seed,sizeof context.localIpAddr);memset(&context.remoteIpAddr,255-seed,sizeof context.remoteIpAddr);
 context.remotePort=(uint16_t)(seed*257U);systemTicks=seed*16843009U;
 unsigned first=count;
 for(unsigned j=0;j<count;j++){values[j+1].state=(mask&(1U<<j))?(CoapObserverState)(seed*16843009U+1U):COAP_OBSERVER_STATE_UNREGISTERED;if(values[j+1].state==0 && first==count)first=j;}
 unsigned char contextBefore[sizeof context];memcpy(contextBefore,&context,sizeof context);
 CoapObserver expected[6];memcpy(expected,values,sizeof values);
 const uint8_t *input=token;const uint8_t *expectedInput=token;
 if(first<count){
  CoapObserver *e=expected+first+1;memset(e,0,sizeof *e);
  e->resource=&resource;e->interface=&interface;e->serverIpAddr=context.localIpAddr;e->clientIpAddr=context.remoteIpAddr;e->clientPort=context.remotePort;e->retransmitTimestamp=systemTicks;e->ackTimestamp=systemTicks;
  if(alias){input=(const uint8_t *)(values+first+1);expectedInput=(const uint8_t *)e;}
  memcpy(e->token,expectedInput,n);e->tokenLen=n;e->type=COAP_TYPE_CON;e->state=COAP_OBSERVER_STATE_REGISTERED;
 }
 CoapObserver *result=coapServerCreateObserver(&context,input,n,&resource);calls++;
 assert(result==(first<count?values+first+1:NULL));assert(memcmp(values,expected,sizeof values)==0);assert(memcmp(contextBefore,&context,sizeof context)==0);
 for(unsigned j=0;j<8;j++)assert(token[j]==(uint8_t)(seed+29*j));
}
int main(void){
 _Static_assert(sizeof(CoapObserverState)==4 && (CoapObserverState)-1>0,"uint32 state domain");
 for(unsigned seed=0;seed<256;seed++)for(unsigned count=0;count<=4;count++)for(unsigned mask=0;mask<16;mask++)for(unsigned n=0;n<=8;n++)for(unsigned alias=0;alias<2;alias++)check(seed,count,mask,n,alias);
 CoapServerContext empty;empty.numObservers=0;systemTicks=UINT32_MAX;assert(coapServerCreateObserver(&empty,NULL,SIZE_MAX,NULL)==NULL);calls++;
 static const CoapObserver readonly[2]={{.state=COAP_OBSERVER_STATE_REGISTERED},{.state=COAP_OBSERVER_STATE_UPDATING}};
 CoapServerContext full;full.numObservers=2;full.observers=(CoapObserver *)readonly;assert(coapServerCreateObserver(&full,NULL,SIZE_MAX,NULL)==NULL);calls++;
 CoapObserver fresh;fresh.state=0;CoapServerContext context;memset(&context,0,sizeof context);context.numObservers=UINT32_MAX;context.observers=&fresh;uint8_t unwritten;
 assert(coapServerCreateObserver(&context,&unwritten,0,NULL)==&fresh);calls++;assert(fresh.tokenLen==0 && fresh.ackTimestamp==UINT32_MAX && fresh.retransmitTimestamp==UINT32_MAX);
 printf("actual_calls=%lu; observer_bytes=%zu; frames and token aliases passed\n",calls,sizeof(CoapObserver));
}
''')
extra={native,control,run/'run-inputs.json',profile/'config/net_config.h',pathlib.Path(__file__).resolve()};before=v.inputs(extra);v.write_json(out/'inputs-before.json',before)
try:
 a=shlex.split(native.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a += [str(r.parent/'Common/os_port_none.c'),'-O1','-g','-fno-builtin-memcpy','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(out/'control')];v.command_run(a,out,'compile');v.command_run([str(out/'control')],out,'run')
finally:
 after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);v.write_json(out/'status.json',{'inputs_unchanged':before==after})
assert before==after;text=(out/'run.log').read_text();m=re.search(r'actual_calls=(\d+);',text);assert m and int(m[1])==368643;v.write_json(out/'result.json',{'actual_calls':int(m[1]),'inputs_unchanged':True,'scope':'Actual body and no-RTOS clock with ASan/UBSan; all256 token seeds, five counts,16 state masks,nine token lengths and external/selected-object source aliases. Whole table/context frames. Read-only full table, zero count with unwritten pointer, UINT_MAX count first-slot success, nonNULL unwritten empty token. No concurrent clock writer.'});print(text)
