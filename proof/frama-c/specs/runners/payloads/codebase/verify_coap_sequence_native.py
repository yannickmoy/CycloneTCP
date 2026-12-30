"""Compare the actual CoAP ordering function with widened unsigned arithmetic."""
import argparse,pathlib,json,sys,shlex
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();src=w/'control.c';src.write_text('''#include "coap/coap_client_observe.h"
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
int main(void) {
 const uint32_t seq[]={0,1,7,0x7FFFFF,0x800000,0x800001,0xFFFFFF,0x1000000,UINT32_MAX};
 const uint32_t times[]={0,1,127999,128000,128001,0x80000000,UINT32_MAX-127999,UINT32_MAX};
 const CoapRequestState states[]={0,1,4,6,9,UINT32_MAX};
 unsigned accepted=0,rejected=0,initial=0;
 for(unsigned s=0;s<sizeof(states)/sizeof(states[0]);s++) {
  CoapClientRequest request;
  request.state=states[s];
  assert(coapClientCheckSequenceNumber(&request,UINT32_MAX,UINT32_MAX)==TRUE);
  initial++;
 }
 for(unsigned i=0;i<9;i++) for(unsigned j=0;j<9;j++)
 for(unsigned k=0;k<8;k++) for(unsigned l=0;l<8;l++) {
  CoapClientRequest request;
  request.state=COAP_REQ_STATE_OBSERVE;
  request.observeSeqNum=seq[i]; request.retransmitStartTime=times[k];
  uint64_t deadline=((uint64_t)times[k]+128000)%UINT64_C(4294967296);
  uint64_t elapsed=((uint64_t)times[l]+UINT64_C(4294967296)-deadline)%UINT64_C(4294967296);
  int serial_recent=(seq[i]<seq[j] && (uint64_t)seq[j]-seq[i]<UINT64_C(8388608)) ||
    (seq[i]>seq[j] && (uint64_t)seq[i]-seq[j]>UINT64_C(8388608));
  int expected=serial_recent || (elapsed>0 && elapsed<UINT64_C(2147483648));
  bool_t actual=coapClientCheckSequenceNumber(&request,seq[j],times[l]);
  assert(actual==expected);
  assert(request.state==COAP_REQ_STATE_OBSERVE && request.observeSeqNum==seq[i] && request.retransmitStartTime==times[k]);
  if(actual) accepted++; else rejected++;
 }
 assert(accepted>0 && rejected>0 && accepted+rejected==5184 && initial==6);
 printf("observing=%u accepted=%u rejected=%u initial=%u\\n",accepted+rejected,accepted,rejected,initial);
 return 0;
}
''');command=run/'coap__coap_client_observe.c/native-command.txt';a=shlex.split(command.read_text());a.remove('-fsyntax-only');a += [str(src),'-O0','-g','-ffunction-sections','-fdata-sections','-Wl,--gc-sections','-fsanitize=undefined','-fno-sanitize-recover=all','-o',str(w/'control')];extra={src,command,run/'coap__coap_client_observe.c/config/net_config.h'};before=v.inputs(extra);v.write_json(w/'inputs-before.json',before);v.command_run(a,w,'native-build');v.command_run([str(w/'control')],w,'native-run');after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after;v.write_json(w/'result.json',{'inputs_unchanged':True,'observing_controls':5184,'non_observing_controls':6,'scope':'Finite native functional comparison with independent widened-arithmetic oracle and metadata preservation; actual source body, no implementation substitution. Not a universal proof.'});print((w/'native-run.log').read_text())
