"""Check actual MQTT string parsing, including partial errors and excluded wrapping positions."""
import pathlib,json,sys,shlex,subprocess
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
import argparse
ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--run',type=pathlib.Path,required=True);ap.add_argument('--out',type=pathlib.Path,required=True);args=ap.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir()
profile=run/'mqtt__mqtt_client_misc.c';source=out/'control.c';negative=out/'wrapping.c'
source.write_text(r"""#include "mqtt/mqtt_client_misc.c"
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
int main(void) {
 _Static_assert(sizeof(size_t)==8,"Reviewed size_t profile");
 const size_t caps[]={0,1,2,3,4,8};unsigned calls=0;
 uint8_t buffer[65538],old[8];
 for(unsigned val=0;val<65536;val++) {
  for(size_t n=0;n<3;n++)for(unsigned k=0;k<6;k++) {
   memset(buffer,0xa5,8);buffer[n]=val/256;buffer[n+1]=val%256;memcpy(old,buffer,8);
   size_t pos=n,length=SIZE_MAX;char_t *string=NULL;
   error_t error=mqttDeserializeString(buffer,caps[k],&pos,&string,&length);calls++;
   int prefix=n+2<=caps[k],success=n+2+val<=caps[k];
   assert(error==(success ? NO_ERROR : ERROR_BUFFER_OVERFLOW));
   assert(pos==(success ? n+2+val : n));
   assert(length==(prefix ? val : SIZE_MAX));
   assert(string==(success ? (char_t *)(buffer+n+2) : NULL));
   assert(memcmp(buffer,old,8)==0);
  }
  buffer[0]=val/256;buffer[1]=val%256;size_t pos=0,length;char_t *string;
  assert(mqttDeserializeString(buffer,val+2,&pos,&string,&length)==NO_ERROR);calls++;
  assert(pos==val+2 && length==val && string==(char_t *)(buffer+2));
  assert(buffer[0]==val/256 && buffer[1]==val%256);
 }
 size_t pos=SIZE_MAX-2;assert(mqttDeserializeString(NULL,0,&pos,NULL,NULL)==ERROR_BUFFER_OVERFLOW);calls++;
 assert(pos==SIZE_MAX-2);
 uint8_t tiny[2];pos=0;assert(mqttDeserializeString(tiny+2,0,&pos,NULL,NULL)==ERROR_BUFFER_OVERFLOW);calls++;assert(pos==0);
 tiny[0]=255;tiny[1]=255;size_t length;pos=0;assert(mqttDeserializeString(tiny,2,&pos,NULL,&length)==ERROR_BUFFER_OVERFLOW);calls++;assert(pos==0 && length==65535);
 tiny[0]=0;tiny[1]=0;char_t *string;pos=0;assert(mqttDeserializeString(tiny,2,&pos,&string,&length)==NO_ERROR);calls++;assert(pos==2 && length==0 && string==(char_t *)(tiny+2));
 assert(calls==1245188);printf("calls=%u; full prefix domain, partial errors and pointer/position checks passed\n",calls);
}
""")
negative.write_text(r"""#include "mqtt/mqtt_client_misc.c"
#include <stdint.h>
int main(int argc,char **argv) {
 uint8_t buffer[8]={0};size_t pos=argc>1 ? SIZE_MAX : SIZE_MAX-1,length;
 char_t *string;
 return mqttDeserializeString(buffer,argc>1 ? 1 : 0,&pos,&string,&length);
}
""")
extra={pathlib.Path(__file__).resolve(),source,negative,profile/'native-command.txt',profile/'config/net_config.h'}
before=v.inputs(extra);v.write_json(out/'inputs-before.json',before)
base=shlex.split((profile/'native-command.txt').read_text());base.remove('-fsyntax-only')
for name,src in [('control',source),('wrapping',negative)]:
 a=base[:];a[-1]=str(src);a+=['-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(out/name)];v.command_run(a,out,'compile-'+name)
v.command_run([str(out/'control')],out,'run-control')
negative_results=[]
for label,argv in [('size_max_minus_one',[str(out/'wrapping')]),('size_max',[str(out/'wrapping'),'max'])]:
 v.write_json(out/(label+'-argv.json'),argv)
 with (out/(label+'.log')).open('w') as stream:ret=subprocess.run(argv,stdout=stream,stderr=subprocess.STDOUT,timeout=30)
 log=(out/(label+'.log')).read_text();assert ret.returncode!=0 and 'AddressSanitizer: stack-buffer-underflow' in log
 negative_results.append({'case':label,'exit':ret.returncode,'actual_body_oob_read':True})
after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);assert before==after
v.write_json(out/'result.json',{'inputs_unchanged':True,'actual_valid_calls':1245188,'excluded_wrapping_negative_controls':negative_results,'scope':'Actual source, separate metadata outputs, full 16-bit lengths, no payload-content or string-termination claim. Negative controls deliberately violate the explicit nonwrapping-prefix precondition.'})
print('1245188 valid calls passed; two excluded wrapping positions reproduce actual out-of-bounds reads.')
