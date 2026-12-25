"""Check actual MQTT-SN DISCONNECT parser and actual byte-swap helper under ASan/UBSan."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();file='mqtt_sn/mqtt_sn_message.c';fn='mqttSnParseDisconnect';profile=run/file.replace('/','__');native=profile/'native-command.txt';command=profile/fn/'command.txt';control=out/'control.c'
control.write_text(r'''#include "mqtt_sn/mqtt_sn_message.c"
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
_Static_assert(sizeof(MqttSnDisconnect)==2 && sizeof(size_t)==8,"Reviewed layout");
int main(void){
 MqttSnMessage message,before;unsigned long calls=0;
 size_t positions[]={0,1,sizeof message.buffer-2};
 for(uint32_t bytes=0;bytes<65536;bytes++)for(unsigned where=0;where<3;where++)for(unsigned mode=0;mode<5;mode++)for(unsigned slot=0;slot<3;slot++){
  memset(&message,bytes%256,sizeof message);size_t pos=positions[where];message.pos=pos;
  message.length=mode==0?pos:mode==1?pos+1:mode==2?pos+2:mode==3?SIZE_MAX:0;
  message.buffer[pos]=(uint8_t)(bytes>>8);message.buffer[pos+1]=(uint8_t)bytes;
  memcpy(&before,&message,sizeof message);uint16_t output[3]={0x1234,0xabcd,0x55aa},expected[3];memcpy(expected,output,sizeof output);
  size_t remaining=(size_t)(message.length-message.pos);
  error_t wanted=remaining==1?ERROR_INVALID_LENGTH:NO_ERROR;
  if(wanted==NO_ERROR)expected[slot]=remaining==0?0:(uint16_t)bytes;
  assert(mqttSnParseDisconnect(&message,&output[slot])==wanted);calls++;
  assert(memcmp(&message,&before,sizeof message)==0);assert(memcmp(output,expected,sizeof output)==0);
 }
 MqttSnMessage unwritten;uint16_t out;
 unwritten.pos=0;unwritten.length=0;assert(mqttSnParseDisconnect(&unwritten,&out)==NO_ERROR && out==0);calls++;
 unwritten.pos=sizeof unwritten.buffer;unwritten.length=unwritten.pos;out=123;assert(mqttSnParseDisconnect(&unwritten,&out)==NO_ERROR && out==0);calls++;
 unwritten.length=unwritten.pos+1;assert(mqttSnParseDisconnect(&unwritten,NULL)==ERROR_INVALID_LENGTH);calls++;
 assert(mqttSnParseDisconnect(&unwritten,&out+1)==ERROR_INVALID_LENGTH);calls++;
 unwritten.pos=sizeof unwritten.buffer-1;unwritten.length=unwritten.pos+1;assert(mqttSnParseDisconnect(&unwritten,NULL)==ERROR_INVALID_LENGTH);calls++;
 static const MqttSnMessage readonly={.buffer={0x12,0x34},.pos=0,.length=2};assert(mqttSnParseDisconnect(&readonly,&out)==NO_ERROR && out==0x1234);calls++;
 uint16_t fresh;unwritten.pos=1;unwritten.length=3;unwritten.buffer[1]=0x98;unwritten.buffer[2]=0x76;
 assert(mqttSnParseDisconnect(&unwritten,&fresh)==NO_ERROR && fresh==0x9876);calls++;

 assert(calls==2949127UL);printf("actual_calls=%lu; all uint16 results, three payload positions including odd alignment, five logical lengths including modulo wrap, three output positions, complete frames, absent/unread, truncated/NULL/one-past, fresh output and read-only input passed\n",calls);
}
''')
extra={native,command,control,profile/'config/net_config.h',pathlib.Path(__file__).resolve(),run/'why3.conf'}|set((profile/fn/'interfaces').glob('*.c'));before=v.inputs(extra);v.write_json(out/'inputs-before.json',before)
try:
 a=shlex.split(native.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['../Common/cpu_endian.c','-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(out/'control')];v.command_run(a,out,'compile');v.command_run([str(out/'control')],out,'run')
finally:
 after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);v.write_json(out/'status.json',{'inputs_unchanged':before==after})
assert before==after;text=(out/'run.log').read_text();m=re.search(r'actual_calls=(\d+);',text);assert m and int(m[1])==2949127
v.write_json(out/'result.json',{'actual_calls':int(m[1]),'inputs_unchanged':True,'scope':'Original parser and Common/cpu_endian.c helper, ASan/UBSan. All uint16 byte pairs, three payload positions including unaligned packed read, five lengths including unsigned wrap, three output positions, full input/output frames; seven absent/truncated/unwritten/NULL/one-past/read-only controls. Output aliases not exhaustively tested; no mathematical length<=capacity or pos<=length restriction added.'});print(text)
