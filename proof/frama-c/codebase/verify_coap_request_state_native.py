"""Original CoAP state/event transitions, complete frames and callback diagnostics."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();profile=run/'coap__coap_client_request.c';src=profile/'native-command.txt';control=w/'control.c';control.write_text(r'''#include "coap/coap_client.h"
#include "coap/coap_client_misc.h"
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
_Static_assert(COAP_REQ_STATE_TRANSMIT==2 && COAP_REQ_STATE_OBSERVE==5 && COAP_REQ_STATE_CANCELED==9 && sizeof(CoapRequestState)==4,"Reviewed enum partitions");
static CoapClientContext context,expected;static CoapClientRequest standalone,expected_request;
static unsigned long scoped,diagnostic,callbacks,embedded_calls,transmits;static unsigned mode;static CoapRequestState next_state;static CoapClientRequest *expected_arg;
static error_t callback(CoapClientContext *c,CoapClientRequest *q,CoapRequestStatus s,void *param){
 assert(c==&context && q==expected_arg && param==&mode);assert(q->state==next_state);
 CoapRequestStatus expected_status=next_state==COAP_REQ_STATE_RESET?COAP_REQUEST_STATUS_RESET:next_state==COAP_REQ_STATE_TIMEOUT?COAP_REQUEST_STATUS_TIMEOUT:next_state==COAP_REQ_STATE_CANCELED?COAP_REQUEST_STATUS_CANCELED:COAP_REQUEST_STATUS_SUCCESS;
 assert(s==expected_status);callbacks++;
 if(mode==2)q->state=COAP_REQ_STATE_TRANSMIT;
 if(mode==3)q->state=(CoapRequestState)UINT32_MAX;
 return ERROR_FAILURE;
}
static void check(uint32_t state,unsigned p,unsigned behavior,unsigned embedded){
 memset(&context,p&255,sizeof context);memset(&standalone,(p+3)&255,sizeof standalone);
 CoapClientRequest *q=embedded?&context.request[0]:&standalone;expected_arg=q;next_state=(CoapRequestState)state;mode=behavior;
 q->context=&context;q->callback=behavior?callback:NULL;q->param=&mode;
 memcpy(&expected,&context,sizeof context);memcpy(&expected_request,&standalone,sizeof standalone);CoapClientRequest *eq=embedded?&expected.request[0]:&expected_request;eq->state=(CoapRequestState)state;
 if(state==COAP_REQ_STATE_TRANSMIT){expected.event=TRUE;transmits++;}
 int invokes=behavior && state>=5 && state<=9;
 if(invokes){
  if(behavior==2)eq->state=COAP_REQ_STATE_TRANSMIT;
  if(behavior==3)eq->state=(CoapRequestState)UINT32_MAX;
  if(state>=6 && behavior!=2)eq->state=COAP_REQ_STATE_UNUSED;
  diagnostic++;
 }else scoped++;
 unsigned long before=callbacks;error_t result=coapClientChangeRequestState(q,(CoapRequestState)state);
 assert(result==(invokes?ERROR_FAILURE:NO_ERROR));assert(callbacks==before+(unsigned)invokes);assert(!memcmp(&context,&expected,sizeof context));assert(!memcmp(&standalone,&expected_request,sizeof standalone));embedded_calls+=embedded;
}
int main(void){
 for(uint32_t i=0;i<65536;i++)for(unsigned behavior=0;behavior<4;behavior++)for(unsigned embedded=0;embedded<2;embedded++)check(i*UINT32_C(65537),i,behavior,embedded);
 for(unsigned p=0;p<256;p++)for(uint32_t state=0;state<12;state++)for(unsigned behavior=0;behavior<4;behavior++)for(unsigned embedded=0;embedded<2;embedded++)check(state,p,behavior,embedded);
 CoapClientRequest partial;partial.context=NULL;partial.callback=callback;assert(coapClientChangeRequestState(&partial,COAP_REQ_STATE_INIT)==NO_ERROR);assert(partial.state==COAP_REQ_STATE_INIT);scoped++;
 partial.callback=NULL;assert(coapClientChangeRequestState(&partial,COAP_REQ_STATE_DONE)==NO_ERROR);assert(partial.state==COAP_REQ_STATE_DONE);scoped++;
 printf("scoped=%lu; diagnostic=%lu; callbacks=%lu; embedded=%lu; transmits=%lu; actual bodies, complete frames, partial inputs, NULL/live callbacks, callback status/return propagation and retransmission retention passed\n",scoped,diagnostic,callbacks,embedded_calls,transmits);
}
''');extra={src,control,pathlib.Path(__file__),run/'run-inputs.json',profile/'config/net_config.h'};before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
try:
 a=shlex.split(src.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['coap/coap_client_misc.c','../Common/os_port_none.c','-O1','-g','-fno-inline','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Werror=implicit-function-declaration','-Wl,--gc-sections','-o',str(w/'control')];v.command_run(a,w,'compile');v.command_run([str(w/'control')],w,'run');text=(w/'run.log').read_text();counts={key:int(value) for key,value in re.findall(r'(scoped|diagnostic|callbacks|embedded|transmits)=(\d+);',text)};assert len(counts)==5;v.write_json(w/'result.json',{**counts,'original_sources':True,'omitted_definitions':[],'traps':[],'callback_invoking_cases_outside_formal_scope':True});print(text,flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
