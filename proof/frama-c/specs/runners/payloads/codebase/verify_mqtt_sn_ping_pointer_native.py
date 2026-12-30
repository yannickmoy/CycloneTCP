"""Exercise actual MQTT-SN PINGREQ pointer extraction with complete object frames."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();profile=run/'mqtt_sn__mqtt_sn_message.c';native=profile/'native-command.txt';control=out/'control.c'
control.write_text(r'''#include "mqtt_sn/mqtt_sn_message.c"
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
_Static_assert(MQTT_SN_CLIENT_SUPPORT==ENABLED,"Reviewed enabled client profile");
int main(void) {
 MqttSnMessage message,before;struct {unsigned before;const char_t *pointer;unsigned after;} output,expected;
 const size_t capacity=sizeof message.buffer;unsigned long long calls=0;
 const char_t *choices[]={NULL,(const char_t *)message.buffer,(const char_t *)(message.buffer+capacity)};
 for(size_t pos=0;pos<=capacity;pos++)for(unsigned pattern=0;pattern<256;pattern++)for(unsigned length=0;length<8;length++)for(unsigned old=0;old<3;old++) {
  const size_t lengths[]={0,1,pos,pos?pos-1:0,pos+1,capacity,SIZE_MAX-1,SIZE_MAX};
  memset(&message,pattern,sizeof message);message.pos=pos;message.length=lengths[length];memcpy(&before,&message,sizeof message);
  memset(&output,pattern+1,sizeof output);output.before=0x12345678;output.after=0x87654321;output.pointer=choices[old];memcpy(&expected,&output,sizeof output);expected.pointer=(const char_t *)(message.buffer+pos);
  assert(mqttSnParsePingReq(&message,&output.pointer)==NO_ERROR);calls++;
  assert(memcmp(&message,&before,sizeof message)==0);assert(memcmp(&output,&expected,sizeof output)==0);
 }
 assert(calls==(capacity+1)*256*8*3);printf("actual_calls=%llu; capacity=%zu; exact pointers and full frames passed\n",calls,capacity);
}
''')
extra={native,control,profile/'config/net_config.h',pathlib.Path(__file__).resolve()};before=v.inputs(extra);v.write_json(out/'inputs-before.json',before)
a=shlex.split(native.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(out/'control')]
try:v.command_run(a,out,'compile');v.command_run([str(out/'control')],out,'run')
finally:
 after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);v.write_json(out/'status.json',{'inputs_unchanged':before==after})
assert before==after;text=(out/'run.log').read_text();m=re.search(r'actual_calls=(\d+); capacity=(\d+);',text);assert m
v.write_json(out/'result.json',{'inputs_unchanged':True,'actual_calls':int(m[1]),'capacity':int(m[2]),'scope':'Actual enabled pointer extraction; all in-array and one-past offsets, 256 byte patterns, eight declared lengths including SIZE_MAX and shorter than pos, and three old output pointer choices. Complete input and guarded output frames checked. No payload reads or packet/string validity claim.'});print(text)
