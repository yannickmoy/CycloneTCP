"""Original MQTT-SN fixed-prefix parsers: native byte-frame and wire oracles, no helper replacements."""
import argparse,pathlib,json,sys,shlex,re,subprocess
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();profile=run/'mqtt_sn__mqtt_sn_message.c';native=profile/'native-command.txt';entries=[]
for kind in ['Register','RegAck','PubAck']:
 reg=kind=='Register';n=4 if reg else 5;fn='mqttSnParse'+kind;src=w/(kind+'.c');text=r'''#include <assert.h>
#include <string.h>
#include <stdint.h>
#include <stdio.h>
#include "mqtt_sn/mqtt_sn_message.h"
typedef struct { unsigned char pre[8]; uint16_t val; unsigned char post[8]; } Word;
typedef struct { unsigned char pre[8]; THIRD val; unsigned char post[8]; } Third;
int main(void){
 size_t count=0;
 const size_t posns[]={0,1,sizeof(((MqttSnMessage*)0)->buffer)-WIDTH};
 for(unsigned p=0;p<3;p++)for(unsigned mode=0;mode<3;mode++){
  const size_t pos=posns[p];if(mode==1 && pos==0)continue;
  for(unsigned value=0;value<=65535;value++){
   MqttSnMessage m,expected;memset(&m,(unsigned char)value,sizeof(m));m.pos=pos;m.length=mode==0?pos+WIDTH:mode==1?0:SIZE_MAX;
   unsigned id=value^0xA55A;m.buffer[pos]=value>>8;m.buffer[pos+1]=value;m.buffer[pos+2]=id>>8;m.buffer[pos+3]=id;
   CODESET
   memcpy(&expected,&m,sizeof(m));Word msg,topic,emsg,etopic;Third third,ethird;memset(&msg,0xC3,sizeof msg);memset(&topic,0xD4,sizeof topic);memset(&third,0xE5,sizeof third);memcpy(&emsg,&msg,sizeof msg);memcpy(&etopic,&topic,sizeof topic);memcpy(&ethird,&third,sizeof third);
   error_t e=FUNCTION(&m,&msg.val,&topic.val,&third.val);
   emsg.val=id;etopic.val=value;ethird.val=THIRDVALUE;
   assert(e==NO_ERROR);assert(memcmp(&m,&expected,sizeof m)==0);assert(memcmp(&msg,&emsg,sizeof msg)==0);assert(memcmp(&topic,&etopic,sizeof topic)==0);assert(memcmp(&third,&ethird,sizeof third)==0);count++;
  }
 }
 const size_t shortpos[]={0,1,1024,1025};
 for(unsigned p=0;p<4;p++)for(unsigned len=0;len<WIDTH;len++)for(unsigned pattern=0;pattern<256;pattern++){
  MqttSnMessage m,expected;memset(&m,pattern,sizeof m);m.pos=shortpos[p];m.length=m.pos+len;memcpy(&expected,&m,sizeof m);
  error_t e=FUNCTION(&m,NULL,NULL,NULL);assert(e==ERROR_INVALID_LENGTH);assert(memcmp(&m,&expected,sizeof m)==0);count++;
 }
 printf("cases=%zu\n",count);return 0;
}
'''.replace('THIRDVALUE','(const char*)&m.buffer[pos+4]' if reg else '(MqttSnReturnCode)(value&255)').replace('THIRD','const char *' if reg else 'MqttSnReturnCode').replace('CODESET','' if reg else 'm.buffer[pos+4]=value;').replace('WIDTH',str(n)).replace('FUNCTION',fn);src.write_text(text);entries.append((kind,src,524288+4*n*256))
extra={pathlib.Path(__file__),native,run/'run-inputs.json',profile/'config/net_config.h'}|{x[1] for x in entries};before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
try:
 results=[]
 for kind,src,count in entries:
  cc=shlex.split(native.read_text());cc.remove('-fsyntax-only');cc[-1]=str(src);exe=w/(kind+'.bin');cc+=['mqtt_sn/mqtt_sn_message.c',str(r.parent/'Common/cpu_endian.c'),'-O2','-g','-fno-omit-frame-pointer','-fsanitize=address,undefined','-fno-sanitize-recover=all','-ffunction-sections','-fdata-sections','-Wl,--gc-sections','-Werror=implicit-function-declaration','-Werror=incompatible-pointer-types','-o',str(exe)];v.command_run(cc,w,kind+'-compile',timeout=120);v.command_run(['nm','-u',str(exe)],w,kind+'-undefined');u=(w/(kind+'-undefined.log')).read_text();assert not re.search(r'\b(?:mqttSn\w+|swapInt16)\b',u);v.command_run([str(exe)],w,kind+'-run',timeout=120);assert (w/(kind+'-run.log')).read_text().strip()=='cases='+str(count);results.append({'function':'mqttSnParse'+kind,'source_cases':count,'passed':True});print(results[-1],flush=True)
 v.write_json(w/'result.json',{'fixtures':results,'source_cases':sum(x['source_cases'] for x in results),'all_passed':True,'helper_replacements':False,'original_parser_and_swap_bodies':True,'scope':'Every 16-bit topic value paired with a complementary message value, all return-code bytes, exact/underflow/SIZE_MAX lengths, odd/last-prefix offsets, all short-prefix lengths and full byte patterns. Full input/output frames. Counts source cases, not retained runtime calls.'})
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
