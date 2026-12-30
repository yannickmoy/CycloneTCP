"""Original MQTT-SN flag-bearing prefix decoders: native wire, field and complete frame oracles."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();profile=run/'mqtt_sn__mqtt_sn_message.c';native=profile/'native-command.txt';entries=[]
for kind in ['Publish','SubAck']:
 publish=kind=='Publish';n=5 if publish else 6;fn='mqttSnParse'+kind;src=w/(kind+'.c');text=r'''#include <assert.h>
#include <string.h>
#include <stdint.h>
#include <stdio.h>
#include "mqtt_sn/mqtt_sn_message.h"
_Static_assert(sizeof(MqttSnFlags)==1,"Native byte-sized flag layout required");
typedef struct { unsigned char pre[8]; uint16_t val; unsigned char post[8]; } Word;
typedef struct { unsigned char pre[8]; MqttSnFlags val; unsigned char post[8]; } Flags;
typedef struct { unsigned char pre[8]; const uint8_t *val; unsigned char post[8]; } Data;
typedef struct { unsigned char pre[8]; size_t val; unsigned char post[8]; } Count;
typedef struct { unsigned char pre[8]; MqttSnReturnCode val; unsigned char post[8]; } Code;
int main(void){
 size_t count=0;const size_t posns[]={0,1,sizeof(((MqttSnMessage*)0)->buffer)-WIDTH};
 for(unsigned p=0;p<3;p++)for(unsigned mode=0;mode<3;mode++){
  const size_t pos=posns[p];if(mode==1 && pos==0)continue;
  for(unsigned value=0;value<=65535;value++){
   MqttSnMessage m,expected;memset(&m,(unsigned char)value,sizeof(m));m.pos=pos;m.length=mode==0?pos+WIDTH:mode==1?0:SIZE_MAX;
   unsigned id=value^0xA55A;unsigned bits=value&255;m.buffer[pos]=bits;m.buffer[pos+1]=value>>8;m.buffer[pos+2]=value;m.buffer[pos+3]=id>>8;m.buffer[pos+4]=id;
   CODESET
   memcpy(&expected,&m,sizeof(m));Word msg,topic,emsg,etopic;Flags flags,eflags;Data data,edata;Count dataLen,elen;Code code,ecode;memset(&msg,0xC3,sizeof msg);memset(&topic,0xD4,sizeof topic);memset(&flags,0xE5,sizeof flags);memset(&data,0xA6,sizeof data);memset(&dataLen,0xB7,sizeof dataLen);memset(&code,0x98,sizeof code);memcpy(&emsg,&msg,sizeof msg);memcpy(&etopic,&topic,sizeof topic);memcpy(&eflags,&flags,sizeof flags);memcpy(&edata,&data,sizeof data);memcpy(&elen,&dataLen,sizeof dataLen);memcpy(&ecode,&code,sizeof code);
   error_t e=FUNCTION(&m,&flags.val,&msg.val,&topic.val,LASTARGS);
   emsg.val=id;etopic.val=value;eflags.val.all=bits;EXTRAEXPECTED
   assert(e==NO_ERROR);assert(memcmp(&m,&expected,sizeof m)==0);assert(memcmp(&msg,&emsg,sizeof msg)==0);assert(memcmp(&topic,&etopic,sizeof topic)==0);assert(memcmp(&flags,&eflags,sizeof flags)==0);EXTRACHECKS
   assert(flags.val.topicIdType==(bits&3));assert(flags.val.cleanSession==((bits>>2)&1));assert(flags.val.will==((bits>>3)&1));assert(flags.val.retain==((bits>>4)&1));assert(flags.val.qos==((bits>>5)&3));assert(flags.val.dup==((bits>>7)&1));count++;
  }
 }
 const size_t shortpos[]={0,1,1024,1025};
 for(unsigned p=0;p<4;p++)for(unsigned len=0;len<WIDTH;len++)for(unsigned pattern=0;pattern<256;pattern++){
  MqttSnMessage m,expected;memset(&m,pattern,sizeof m);m.pos=shortpos[p];m.length=m.pos+len;memcpy(&expected,&m,sizeof m);
  error_t e=FUNCTION(&m,NULL,NULL,NULL,NULLARGS);assert(e==ERROR_INVALID_LENGTH);assert(memcmp(&m,&expected,sizeof m)==0);count++;
 }
 printf("cases=%zu\n",count);return 0;
}
'''.replace('CODESET','' if publish else 'm.buffer[pos+5]=(value^0x5A)&255;').replace('LASTARGS','&data.val,&dataLen.val' if publish else '&code.val').replace('EXTRAEXPECTED','edata.val=&m.buffer[pos+5];elen.val=(size_t)(expected.length-pos)-5;' if publish else 'ecode.val=(MqttSnReturnCode)((value^0x5A)&255);').replace('EXTRACHECKS','assert(memcmp(&data,&edata,sizeof data)==0);assert(memcmp(&dataLen,&elen,sizeof dataLen)==0);' if publish else 'assert(memcmp(&code,&ecode,sizeof code)==0);').replace('NULLARGS','NULL,NULL' if publish else 'NULL').replace('WIDTH',str(n)).replace('FUNCTION',fn);src.write_text(text);entries.append((kind,src,524288+4*n*256))
extra={pathlib.Path(__file__),native,run/'run-inputs.json',profile/'config/net_config.h'}|{x[1] for x in entries};before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
try:
 results=[]
 for kind,src,count in entries:
  cc=shlex.split(native.read_text());cc.remove('-fsyntax-only');cc[-1]=str(src);exe=w/(kind+'.bin');cc+=['mqtt_sn/mqtt_sn_message.c',str(r.parent/'Common/cpu_endian.c'),'-O2','-g','-fno-omit-frame-pointer','-fsanitize=address,undefined','-fno-sanitize-recover=all','-ffunction-sections','-fdata-sections','-Wl,--gc-sections','-Werror=implicit-function-declaration','-Werror=incompatible-pointer-types','-o',str(exe)];v.command_run(cc,w,kind+'-compile',timeout=120);v.command_run(['nm','-u',str(exe)],w,kind+'-undefined');assert not re.search(r'\b(?:mqttSn\w+|swapInt16)\b',(w/(kind+'-undefined.log')).read_text());v.command_run([str(exe)],w,kind+'-run',timeout=120);assert (w/(kind+'-run.log')).read_text().strip()=='cases='+str(count);results.append({'function':'mqttSnParse'+kind,'source_cases':count,'passed':True});print(results[-1],flush=True)
 v.write_json(w/'result.json',{'fixtures':results,'source_cases':sum(x['source_cases'] for x in results),'all_passed':True,'helper_replacements':False,'original_parser_and_swap_bodies':True,'scope':'Every16-bit topic identifier paired with a complementary message identifier, all flag/code values, exact/underflow/SIZE_MAX lengths, odd/last-prefix offsets, all short-prefix lengths and byte patterns. Full input/output frames and six individual flag-field oracles. GCC little-endian packed/union profile, no portable union model certificate. Returned PUBLISH payload length is checked but payload is not dereferenced. Counts source cases, not retained runtime calls.'})
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
