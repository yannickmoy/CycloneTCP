"""Exercise actual MQTT-SN short topic predicate against a bitmask/lowest-index oracle."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();profile=run/'mqtt_sn__mqtt_sn_client_misc.c';native=profile/'native-command.txt';control=out/'control.c'
control.write_text(r'''#include "mqtt_sn/mqtt_sn_client_misc.c"
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <limits.h>
_Static_assert(CHAR_BIT==8 && sizeof(char_t)==1,"Reviewed octet characters");
static unsigned accepted(unsigned a,unsigned b) {return a!=0 && b!=0 && a!=35 && a!=43 && b!=35 && b!=43;}
int main(void) {
 unsigned long calls=0,acceptedPairs=0;unsigned char buffer[260],saved[260];
 for(unsigned a=0;a<256;a++)for(unsigned b=0;b<256;b++)for(unsigned offset=0;offset<8;offset++)for(unsigned shape=0;shape<4;shape++) {
  memset(buffer,shape*85,sizeof buffer);buffer[offset]=(unsigned char)a;buffer[offset+1]=(unsigned char)b;buffer[offset+2]=0;memcpy(saved,buffer,sizeof buffer);
  unsigned wanted=accepted(a,b);assert(mqttSnClientIsShortTopicName((char_t *)buffer+offset)==(bool_t)wanted);calls++;acceptedPairs+=wanted;assert(memcmp(buffer,saved,sizeof buffer)==0);
 }
 assert(acceptedPairs==253UL*253UL*32UL);
 for(unsigned length=0;length<=256;length++)for(unsigned pattern=0;pattern<256;pattern++) {
  memset(buffer,pattern%255+1,sizeof buffer);buffer[length]=0;memcpy(saved,buffer,sizeof buffer);unsigned wanted=length==2 && accepted(buffer[0],buffer[1]);
  assert(mqttSnClientIsShortTopicName((char_t *)buffer)==(bool_t)wanted);calls++;assert(memcmp(buffer,saved,sizeof buffer)==0);
 }
 for(unsigned length=0;length<=256;length++) {
  char_t *exact=malloc(length+1);assert(exact);memset(exact,0xFF,length);exact[length]=0;assert(mqttSnClientIsShortTopicName(exact)==(length==2?TRUE:FALSE));calls++;free(exact);
 }
 static const char_t readonly[5][3]={{0,0,0},{'a','b',0},{'#','a',0},{'a','+',0},{(char_t)0x80,(char_t)0xFF,0}};
 for(unsigned j=0;j<5;j++){assert(mqttSnClientIsShortTopicName(readonly[j])==(bool_t)accepted((unsigned char)readonly[j][0],(unsigned char)readonly[j][1]));calls++;}
 assert(calls==2163206UL);printf("actual_calls=%lu; exhaustive octet pairs, lengths, exact allocations and input frames passed\n",calls);
}
''')
extra={native,control,profile/'config/net_config.h',pathlib.Path(__file__).resolve(),b/'mqtt-sn-short-topic-contexts.json'};before=v.inputs(extra);v.write_json(out/'inputs-before.json',before)
a=shlex.split(native.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(out/'control')]
try:v.command_run(a,out,'compile');v.command_run([str(out/'control')],out,'run')
finally:
 after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);v.write_json(out/'status.json',{'inputs_unchanged':before==after})
assert before==after;text=(out/'run.log').read_text();m=re.search(r'actual_calls=(\d+);',text);assert m and int(m[1])==2163206;v.write_json(out/'result.json',{'actual_calls':int(m[1]),'inputs_unchanged':True,'scope':'Every 256x256 octet pair including early NUL, eight start offsets, four complete buffer patterns, and exact bytewise input frames. Lengths 0..256 with 256 nonzero fill patterns; separately allocated exact length+1 buffers; five actual static-const cases. Literal octet oracle rejects NUL/#/+ in two-byte names, accepts high bytes; ASan/UBSan.'});print(text)
