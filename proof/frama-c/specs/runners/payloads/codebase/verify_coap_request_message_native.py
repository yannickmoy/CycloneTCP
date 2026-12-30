"""Native controls for actual request getter and state transition, including callback non-invocation."""
import argparse,pathlib,json,shlex,sys,subprocess
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();profile=run/'coap__coap_client_request.c';src=profile/'native-command.txt';h=out/'control.c';h.write_text(r'''
#include "coap/coap_client.h"
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
static unsigned callbacks;
static error_t callback(CoapClientContext *c,CoapClientRequest *r,CoapRequestStatus s,void *p) {
 (void)c;(void)r;(void)s;(void)p;callbacks++;return ERROR_FAILURE;
}
int main(void) {
 const CoapRequestState states[]={COAP_REQ_STATE_UNUSED,COAP_REQ_STATE_INIT,COAP_REQ_STATE_TRANSMIT,COAP_REQ_STATE_RECEIVE,COAP_REQ_STATE_SEPARATE,COAP_REQ_STATE_OBSERVE,COAP_REQ_STATE_DONE,COAP_REQ_STATE_RESET,COAP_REQ_STATE_TIMEOUT,COAP_REQ_STATE_CANCELED,UINT32_MAX,UINT32_MAX-1};
 unsigned count=0;
 for(unsigned i=0;i<sizeof(states)/sizeof(states[0]);i++) for(unsigned cb=0;cb<2;cb++) for(unsigned embedded=0;embedded<2;embedded++) {
  CoapClientContext c;CoapClientRequest standalone;CoapClientRequest *q=embedded ? &c.request[0] : &standalone;
  q->context=&c;q->state=states[i];q->callback=cb ? callback : NULL;
  c.mid=12345;
  int allowed=states[i]==COAP_REQ_STATE_INIT || states[i]==COAP_REQ_STATE_OBSERVE || states[i]==COAP_REQ_STATE_DONE || states[i]==COAP_REQ_STATE_RESET || states[i]==COAP_REQ_STATE_TIMEOUT || states[i]==COAP_REQ_STATE_CANCELED;
  CoapMessage *msg=coapClientGetRequestMessage(q);
  assert(msg==(allowed ? &q->message : NULL));assert(q->state==(allowed ? COAP_REQ_STATE_INIT : states[i]));assert(q->context==&c);assert(c.mid==12345);assert(callbacks==0);count++;
 }
 assert(count==48);printf("48 native state/callback/layout controls passed; callback invocations %u\n",callbacks);
}
''')
a=shlex.split(src.read_text());a.remove('-fsyntax-only');a=a[:-1]+['-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types',str(h),'coap/coap_client_request.c','coap/coap_client_misc.c','../Common/os_port_none.c','-Wl,--gc-sections','-o',str(out/'control')];extra={src,h,profile/'config/net_config.h',pathlib.Path(__file__).resolve()};before=v.inputs(extra);v.write_json(out/'inputs-before.json',before);v.command_run(a,out,'compile');v.command_run([str(out/'control')],out,'run');after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);v.write_json(out/'status.json',{'inputs_unchanged':before==after,'cases':48,'callback_invocations':0});assert before==after;print((out/'run.log').read_text())
