"""Exercise every compiled block-cap branch with independent WP and native boundary controls."""
import argparse,pathlib,json,sys,shlex,csv,collections
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);p.add_argument('--native-only',action='store_true');args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();profile=run/'coap__coap_client_block.c';base=profile/'coapClientSetTxBlockSize';src=base/'command.txt';native=profile/'native-command.txt';names=['coapClientSetTxBlockSize','coapClientSetRxBlockSize','coapClientGetMaxBlockSize','osAcquireMutex','osReleaseMutex'];sizes=[16,36,68,132,260,516,1028];native_sizes=[16,19,20,35,36,67,68,131,132,259,260,515,516,1027,1028,1152]
h=out/'control.c';h.write_text(r'''
#include "coap/coap_client.h"
#include "coap/coap_client_block.h"
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
int main(void) {
 const unsigned values[]={0,1,15,16,17,31,32,33,63,64,65,127,128,129,255,256,257,511,512,513,1023,1024,1025,UINT32_MAX};
 unsigned cap=0;
 for(unsigned k=1;k<=6;k++) if(COAP_MAX_MSG_SIZE>=4+(16U<<k))cap=k;
 assert((unsigned)coapClientGetMaxBlockSize()==cap);
 unsigned successes=0,nulls=0;
 for(unsigned direction=0;direction<2;direction++) for(unsigned i=0;i<sizeof(values)/sizeof(values[0]);i++) {
  error_t (*setter)(CoapClientRequest *,uint_t)=direction ? coapClientSetRxBlockSize : coapClientSetTxBlockSize;
  assert(setter(NULL,values[i])==ERROR_INVALID_PARAMETER);nulls++;
  unsigned selected=6;
  for(unsigned k=0;k<6;k++)if(values[i]==(16U<<k))selected=k;
  unsigned expected=selected<cap ? selected : cap;
  for(unsigned embedded=0;embedded<2;embedded++) {
   CoapClientContext c;CoapClientRequest standalone;CoapClientRequest *q=embedded ? &c.request[0] : &standalone;
   q->context=&c;q->state=UINT32_MAX;c.mid=65535;
   if(direction)q->txBlockSzx=UINT32_MAX;else q->rxBlockSzx=UINT32_MAX;
   assert(setter(q,values[i])==NO_ERROR);
   assert((unsigned)(direction ? q->rxBlockSzx : q->txBlockSzx)==expected);
   assert((unsigned)(direction ? q->txBlockSzx : q->rxBlockSzx)==UINT32_MAX);
   assert(q->context==&c && q->state==UINT32_MAX && c.mid==65535);successes++;
  }
 }
 assert(successes==96 && nulls==48);
 printf("capacity=%u cap=%u success=%u null=%u\n",(unsigned)COAP_MAX_MSG_SIZE,cap,successes,nulls);
}
''');extra={src,native,profile/'config/net_config.h',run/'why3.conf',h,pathlib.Path(__file__).resolve()}|set((base/'interfaces').glob('*.c'));before=v.inputs(extra);v.write_json(out/'inputs-before.json',before);records=[]
for size in native_sizes:
 d=out/('native-'+str(size));d.mkdir();a=shlex.split(native.read_text());a.remove('-fsyntax-only');a.insert(1,'-DCOAP_MAX_MSG_SIZE='+str(size));a+=['../Common/os_port_none.c',str(h),'-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(d/'control')];v.command_run(a,d,'compile');v.command_run([str(d/'control')],d,'run');records.append({'size':size,'native_successes':96,'native_nulls':48});print((d/'run.log').read_text().strip(),flush=True)
if not args.native_only:
 for size in sizes:
  d=out/('wp-'+str(size));d.mkdir();a=shlex.split(src.read_text());i=next(i for i,x in enumerate(a) if x.startswith('-cpp-extra-args='));a[i]+=' -DCOAP_MAX_MSG_SIZE='+str(size)
  if not any(x.endswith('/os_port_none.c') for x in a):a.insert(a.index('-then'),str(r.parent/'Common/os_port_none.c'))
  for flag in ['-wp-fct','-rte-initialized']:a[a.index(flag)+1]=','.join(names)
  a[a.index('-wp-report-json')+1]=str(d/'report.json');a[a.index('-wp-session')+1]=str(d/'session');a+=['-then','-print','-ocode',str(d/'parsed.c')];v.command_run(a,d);g=json.load((d/'report.json').open());counts=collections.Counter((x['function'],x['passed']) for x in g);print('WP',size,dict(counts),flush=True);v.write_json(d/'result.json',{'goals':g,'size':size});assert set(x['function'] for x in g)==set(names);assert g and all(x['passed'] for x in g)
after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);v.write_json(out/'result.json',{'inputs_unchanged':before==after,'native':records,'wp_sizes':[] if args.native_only else sizes,'scope':'Seven explicit representative profiles, one for each compiled capacity branch; native controls at sixteen boundaries. No arbitrary-size or disabled-feature certification.'});assert before==after
