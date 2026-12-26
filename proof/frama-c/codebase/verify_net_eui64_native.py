"""ASan/UBSan EUI-64 copy, self-copy and invalid-argument checks with full object frames."""
import argparse,pathlib,json,sys,shlex
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();profile=run/'core__net.c';src=profile/'native-command.txt';control=w/'control.c'
control.write_text(r'''#include "core/net.c"
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
_Static_assert(sizeof(Eui64)==8,"Reviewed EUI-64 layout");
static const NetContext readonly_context;
int main(void){
 NetContext ctx,oldctx;memset(&ctx,0x39,sizeof ctx);memcpy(&oldctx,&ctx,sizeof ctx);
 NetInterface iface,want,other,oldother;Eui64 source,oldsource;unsigned long calls=0;
 for(unsigned bits=0;bits<65536;bits++)for(unsigned mode=0;mode<4;mode++)for(unsigned ro=0;ro<2;ro++){
  memset(&iface,0xa7,sizeof iface);memset(&other,0x65,sizeof other);
  iface.netContext=ro?(NetContext *)&readonly_context:&ctx;
  for(unsigned k=0;k<8;k++)source.b[k]=(uint8_t)((bits>>((k%2)*8))+k*37);
  const Eui64 constant=source;const Eui64 *p=&source;
  if(mode==1){iface.eui64=source;p=&iface.eui64;}
  if(mode==2)p=&constant;
  if(mode==3){other.eui64=source;p=&other.eui64;}
  memcpy(&want,&iface,sizeof iface);memcpy(&want.eui64,p,8);memcpy(&oldsource,&source,8);memcpy(&oldother,&other,sizeof other);
  assert(netSetEui64(&iface,p)==NO_ERROR);calls++;
  assert(memcmp(&iface,&want,sizeof iface)==0 && memcmp(&ctx,&oldctx,sizeof ctx)==0 && memcmp(&source,&oldsource,8)==0 && memcmp(&other,&oldother,sizeof other)==0);
 }
 memcpy(&want,&iface,sizeof iface);memcpy(&oldsource,&source,8);
 assert(netSetEui64(NULL,NULL)==ERROR_INVALID_PARAMETER);calls++;
 assert(netSetEui64(NULL,&source)==ERROR_INVALID_PARAMETER);calls++;
 assert(netSetEui64(NULL,&source+1)==ERROR_INVALID_PARAMETER);calls++;
 assert(netSetEui64(&iface,NULL)==ERROR_INVALID_PARAMETER);calls++;
 assert(netSetEui64(&iface+1,NULL)==ERROR_INVALID_PARAMETER);calls++;
 assert(memcmp(&iface,&want,sizeof iface)==0 && memcmp(&source,&oldsource,8)==0 && memcmp(&ctx,&oldctx,sizeof ctx)==0);
 NetInterface unused;Eui64 unwritten;
 assert(netSetEui64(&unused,NULL)==ERROR_INVALID_PARAMETER);calls++;
 assert(netSetEui64(NULL,&unwritten)==ERROR_INVALID_PARAMETER);calls++;
 assert(calls==524295);printf("actual_calls=%lu; eight-byte copies, exact self-copy, const source, embedded source, readonly context, complete object frames, NULL and one-past unused arguments\n",calls);
}
''')
extra={src,control,pathlib.Path(__file__),profile/'config/net_config.h'};before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
try:
 a=shlex.split(src.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['../Common/os_port_none.c','-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(w/'control')];v.command_run(a,w,'compile');v.command_run([str(w/'control')],w,'run')
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
text=(w/'run.log').read_text();assert 'actual_calls=524295;' in text;v.write_json(w/'result.json',{'actual_calls':524295,'inputs_unchanged':True});print(text,flush=True)
