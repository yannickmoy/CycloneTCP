"""Check observer reset and inactive frames across the full enum representation patterns."""
import argparse,pathlib,json,sys,shlex
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();profile=run/'coap__coap_server_observe.c';native=profile/'native-command.txt';control=out/'control.c'
control.write_text(r'''#include "coap/coap_server_observe.c"
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
#if COAP_TRACE_LEVEL >= 4
#error Requires ordinary below-INFO tracing
#endif
_Static_assert(sizeof(CoapObserverState)==4 && (CoapObserverState)-1>0,"Full uint32 enum domain");
static unsigned long calls;
static void check(uint32_t state,unsigned seed,unsigned slot,unsigned mode){
 CoapObserver values[3];unsigned char *bytes=(unsigned char *)values;
 for(size_t j=0;j<sizeof values;j++)bytes[j]=(unsigned char)(mode?seed+37*j:seed);
 values[slot].state=(CoapObserverState)state;unsigned char expected[sizeof values];memcpy(expected,values,sizeof values);
 if(state)memset(expected+slot*sizeof(CoapObserver),0,sizeof(CoapObserver));
 for(unsigned repeat=0;repeat<2;repeat++){
  coapServerDeleteObserver(&values[slot]);calls++;
  assert(values[slot].state==COAP_OBSERVER_STATE_UNREGISTERED && memcmp(expected,values,sizeof values)==0);
 }
}
int main(void){
 for(uint32_t bits=0;bits<65536;bits++)for(unsigned slot=0;slot<3;slot++)for(unsigned mode=0;mode<2;mode++)check(bits*65537U,bits,slot,mode);
 uint32_t edges[]={0,1,2,3,UINT32_MAX,UINT32_MAX-1,2147483648U,2147483647U};
 for(unsigned i=0;i<8;i++)for(unsigned slot=0;slot<3;slot++)for(unsigned mode=0;mode<2;mode++)check(edges[i],i,slot,mode);
 CoapObserver fresh;fresh.state=COAP_OBSERVER_STATE_UNREGISTERED;coapServerDeleteObserver(&fresh);calls++;
 fresh.state=(CoapObserverState)UINT32_MAX;coapServerDeleteObserver(&fresh);calls++;
 for(size_t j=0;j<sizeof fresh;j++)assert(((unsigned char *)&fresh)[j]==0);
 static const CoapObserver readonly={0};coapServerDeleteObserver((CoapObserver *)&readonly);calls++;assert(readonly.state==0);
 assert(calls==786531UL);printf("actual_calls=%lu; observer_bytes=%zu; enum patterns, inactive frames, read-only and unwritten storage passed\n",calls,sizeof(CoapObserver));
}
''')
extra={native,control,run/'run-inputs.json',profile/'config/net_config.h',pathlib.Path(__file__).resolve()};before=v.inputs(extra);v.write_json(out/'inputs-before.json',before)
try:
 a=shlex.split(native.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a += ['-O1','-g','-fno-builtin-memset','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(out/'control')];v.command_run(a,out,'compile');v.command_run([str(out/'control')],out,'run')
finally:
 after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);v.write_json(out/'status.json',{'inputs_unchanged':before==after})
assert before==after;text=(out/'run.log').read_text();assert 'actual_calls=786531;' in text;v.write_json(out/'result.json',{'actual_calls':786531,'inputs_unchanged':True,'scope':'Actual function, ordinary below-INFO trace profile; 65536 uint32 enum patterns and eight edges, three output positions, constant/patterned byte fills and repeat calls. Full byte frames preserve inactive non-state data; initially unwritten and read-only inactive objects. ASan/UBSan, no replacement body.'});print(text)
