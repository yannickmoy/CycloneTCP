"""ASan/UBSan original pre-allocation retransmission paths, with typed traps for excluded callees."""
import argparse,pathlib,json,sys,shlex,subprocess,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v;import inventory
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();profile=run/'core__net.c';src=profile/'native-command.txt';control=w/'control.c';control.write_text(r'''#include "core/net.h"
#include "core/tcp_misc.h"
#include "core/ip.h"
#include <assert.h>
#include <stdint.h>
#include <stddef.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
_Static_assert(sizeof(uint_t)==4 && sizeof(((Socket *)0)->smss)==2 && TCP_TRACE_LEVEL==0,"Reviewed profile");
_Noreturn static void trap(const char *name){fprintf(stderr,"excluded callee: %s\n",name);abort();}
NetBuffer *ipAllocBuffer(size_t length,size_t *offset){trap("ipAllocBuffer");}
void *netBufferAt(const NetBuffer *buffer,size_t offset,size_t length){trap("netBufferAt");}
error_t netBufferSetLength(NetBuffer *buffer,size_t length){trap("netBufferSetLength");}
void netBufferFree(NetBuffer *buffer){trap("netBufferFree");}
error_t tcpReadTxBuffer(Socket *socket,uint32_t seq,NetBuffer *buffer,size_t length){trap("tcpReadTxBuffer");}
uint16_t ipCalcUpperLayerChecksumEx(const void *p,size_t pl,const NetBuffer *b,size_t o,size_t l){trap("ipCalcUpperLayerChecksumEx");}
error_t ipSendDatagram(NetInterface *i,const IpPseudoHeader *p,NetBuffer *b,size_t o,NetTxAncillary *a){trap("ipSendDatagram");}
static Socket socket_state,socket_expected;static TcpQueueItem item,item_expected;static unsigned long calls;
static void check(void){memcpy(&socket_expected,&socket_state,sizeof socket_state);memcpy(&item_expected,&item,sizeof item);assert(tcpRetransmitSegment(&socket_state)==NO_ERROR);assert(!memcmp(&socket_state,&socket_expected,sizeof socket_state));assert(!memcmp(&item,&item_expected,sizeof item));calls++;}
int main(int argc,char **argv){
 memset(&socket_state,0x39,sizeof socket_state);memset(&item,0x75,sizeof item);
 if(argc==2){socket_state.retransmitQueue=&item;socket_state.smss=1;item.length=1;tcpRetransmitSegment(&socket_state);return 77;}(void)argv;
 for(uint32_t smss=0;smss<65536;smss++){
  socket_state.smss=(uint16_t)smss;socket_state.retransmitQueue=NULL;check();
  socket_state.retransmitQueue=&item;
  uint32_t lengths[]={smss+1,65536U+smss,UINT32_MAX-smss,UINT32_MAX};
  for(unsigned j=0;j<4;j++){item.length=lengths[j];assert(item.length>smss);check();}
 }
 Socket partial;partial.retransmitQueue=NULL;assert(tcpRetransmitSegment(&partial)==NO_ERROR);calls++;
 TcpQueueItem partial_item;partial_item.length=1;partial.smss=0;partial.retransmitQueue=&partial_item;assert(tcpRetransmitSegment(&partial)==NO_ERROR);calls++;
 static const Socket readonly_empty={.retransmitQueue=NULL};assert(tcpRetransmitSegment((Socket *)&readonly_empty)==NO_ERROR);calls++;
 static const TcpQueueItem readonly_item={.length=UINT32_MAX};static const Socket readonly_large={.retransmitQueue=(TcpQueueItem *)&readonly_item,.smss=UINT16_MAX};assert(tcpRetransmitSegment((Socket *)&readonly_large)==NO_ERROR);calls++;
 printf("actual_calls=%lu; every16bit smss,32bit length patterns,empty/oversized queues,readonly/partial inputs,complete frames passed\n",calls);
}
''');native_unit=w/'tcp_misc.c';original=(r/'core/tcp_misc.c').read_text();f=next(x for x in inventory.definitions(original) if x['name']=='tcpReadTxBuffer');native_unit.write_text(original[:f['start']]+f['signature']+';'+original[f['end']:])
a=shlex.split(src.read_text());a.remove('-fsyntax-only');a[1:1]=['-E','-P'];a[-1]='core/tcp_misc.c';old=subprocess.check_output(a,cwd=r).decode();a[-1]=str(native_unit);new=subprocess.check_output(a,cwd=r).decode()
for fn in ['tcpRetransmitSegment']:
 f=next(x for x in inventory.definitions(old) if x['name']==fn);g=next(x for x in inventory.definitions(new) if x['name']==fn);assert v.verify.tokens(old[f['start']:f['end']])==v.verify.tokens(new[g['start']:g['end']])
v.write_json(w/'native-view.json',{'selected_function_preprocessed_tokens_identical':['tcpRetransmitSegment'],'omitted_definition':'tcpReadTxBuffer','typed_traps':['ipAllocBuffer','netBufferAt','netBufferSetLength','netBufferFree','tcpReadTxBuffer','ipCalcUpperLayerChecksumEx','ipSendDatagram'],'reason':'All trapped callees follow the independently excluded allocation branch. No proof of the active transmit chain.'})
extra={src,control,native_unit,pathlib.Path(__file__),run/'run-inputs.json',profile/'config/net_config.h'};before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
try:
 a=shlex.split(src.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=[str(native_unit),'core/net_misc.c','../Common/cpu_endian.c','-O1','-g','-fno-inline','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(w/'control')];v.command_run(a,w,'compile');v.command_run([str(w/'control')],w,'run');text=(w/'run.log').read_text();m=re.search(r'actual_calls=(\d+);',text);assert m
 a=[str(w/'control'),'allocation-control'];v.write_json(w/'allocation-control.json',a);(w/'allocation-control.txt').write_text(shlex.join(a)+'\n');test=subprocess.run(a,cwd=r,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True,timeout=30);(w/'allocation-control.log').write_text(test.stdout);assert test.returncode==-6 and 'excluded callee: ipAllocBuffer' in test.stdout
 v.write_json(w/'result.json',{'actual_calls':int(m[1]),'allocation_trap_control':test.returncode,'scope':'Original retransmission body before allocation. Empty or first queue item larger than smss. All excluded external callees trapped, tcpReadTxBuffer definition omitted only in native view. Complete Socket and queue-item frames.'});print(text,flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
