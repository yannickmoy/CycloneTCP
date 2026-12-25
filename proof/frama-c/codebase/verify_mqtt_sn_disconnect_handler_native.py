"""ASan/UBSan checks of the actual DISCONNECT handler, parser and endian helper."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();fn='mqttSnClientProcessDisconnect';profile=run/'mqtt_sn__mqtt_sn_client_message.c';native=profile/'native-command.txt';control=out/'control.c'
control.write_text(r'''#include "mqtt_sn/mqtt_sn_client_message.c"
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
_Static_assert(sizeof(MqttSnClientState)==4 && (MqttSnClientState)-1>0 && sizeof(MqttSnDisconnect)==2 && sizeof(size_t)==8,"Reviewed layout");
int main(void){
 MqttSnClientContext context,expected;MqttSnMessage external,before;unsigned long calls=0;
 size_t positions[]={0,1,sizeof external.buffer-2};
 for(uint32_t bytes=0;bytes<65536;bytes++)for(unsigned where=0;where<3;where++)for(unsigned mode=0;mode<5;mode++)for(unsigned embedded=0;embedded<2;embedded++){
  memset(&context,bytes%256,sizeof context);memset(&external,(bytes+1)%256,sizeof external);
  context.state=(MqttSnClientState)(bytes*65537U);
  MqttSnMessage *message=embedded?&context.message:&external;size_t pos=positions[where];message->pos=pos;
  message->length=mode==0?pos:mode==1?pos+1:mode==2?pos+2:mode==3?SIZE_MAX:0;
  message->buffer[pos]=(uint8_t)(bytes>>8);message->buffer[pos+1]=(uint8_t)bytes;
  memcpy(&expected,&context,sizeof context);memcpy(&before,&external,sizeof external);
  error_t wanted=(size_t)(message->length-message->pos)==1?ERROR_INVALID_LENGTH:NO_ERROR;
  if(wanted==NO_ERROR)expected.state=MQTT_SN_CLIENT_STATE_DISCONNECTING;
  assert(mqttSnClientProcessDisconnect(&context,message)==wanted);calls++;
  assert(memcmp(&context,&expected,sizeof context)==0);assert(memcmp(&external,&before,sizeof external)==0);
 }
 MqttSnClientContext fresh;MqttSnMessage unread;unread.pos=sizeof unread.buffer;unread.length=unread.pos+1;
 assert(mqttSnClientProcessDisconnect(NULL,&unread)==ERROR_INVALID_LENGTH);calls++;
 assert(mqttSnClientProcessDisconnect(&fresh+1,&unread)==ERROR_INVALID_LENGTH);calls++;
 assert(mqttSnClientProcessDisconnect(&fresh,&unread)==ERROR_INVALID_LENGTH);calls++;
 unread.length=unread.pos;assert(mqttSnClientProcessDisconnect(&fresh,&unread)==NO_ERROR && fresh.state==MQTT_SN_CLIENT_STATE_DISCONNECTING);calls++;
 MqttSnClientContext fresh_pair;static const MqttSnMessage readonly={.buffer={0x12,0x34},.pos=0,.length=2};
 assert(mqttSnClientProcessDisconnect(&fresh_pair,&readonly)==NO_ERROR && fresh_pair.state==MQTT_SN_CLIENT_STATE_DISCONNECTING);calls++;
 assert(calls==1966085UL);printf("actual_calls=%lu; all byte pairs, three positions, five lengths, separate/embedded message, complete frames, unwritten state, ignored NULL/one-past context passed\n",calls);
}
''')
extra={native,control,run/'run-inputs.json',profile/'config/net_config.h',pathlib.Path(__file__).resolve()};before=v.inputs(extra);v.write_json(out/'inputs-before.json',before)
try:
 a=shlex.split(native.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['mqtt_sn/mqtt_sn_message.c','../Common/cpu_endian.c','-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(out/'control')];v.command_run(a,out,'compile');v.command_run([str(out/'control')],out,'run')
finally:
 after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);v.write_json(out/'status.json',{'inputs_unchanged':before==after})
assert before==after;text=(out/'run.log').read_text();m=re.search(r'actual_calls=(\d+);',text);assert m and int(m[1])==1966085;v.write_json(out/'result.json',{'actual_calls':int(m[1]),'inputs_unchanged':True,'scope':'Original handler, parser and Common swap implementation under ASan/UBSan. All 65536 byte pairs, three positions, five logical lengths including wrap, separate and embedded message; old states spread over all 32 bits (not exhaustive). Complete context/external-message frames and five guarded/fresh controls. Other legal alias arrangements not exhaustively tested.'});print(text)
