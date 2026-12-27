"""Original MQTT-SN header/Will formatters with independent wire/frame oracles and a separate NULL-zero diagnostic."""
import argparse,pathlib,json,sys,shlex,re,subprocess
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();profile=run/'mqtt_sn__mqtt_sn_message.c';native=profile/'native-command.txt';entries=[]
common=r'''#include <assert.h>
#include <string.h>
#include <stdint.h>
#include <stdio.h>
#include "mqtt_sn/mqtt_sn_message.h"
_Static_assert(MQTT_SN_MAX_MSG_SIZE==1024,"Pinned native profile");
typedef struct { unsigned char pre[8]; MqttSnMessage m; unsigned char post[8]; } Box;
static void oracle(Box *expected,const unsigned char *payload,size_t n,unsigned type){
 size_t h=n+2<255?2:4;size_t total=n+h;
 for(size_t i=0;i<n;i++)expected->m.buffer[h+i]=payload[i];
 expected->m.buffer[0]=h==2?total:1;if(h==4){expected->m.buffer[1]=total>>8;expected->m.buffer[2]=total&255;}
 expected->m.buffer[h-1]=type&255;expected->m.buffer[total]=0;expected->m.length=total;
}
'''
for kind in ['Header','WillMsg','WillMsgUpd']:
 header=kind=='Header';src=w/(kind+'.c');code=common+r'''
static void check(size_t n,unsigned type,unsigned pattern,size_t *count){
 Box box,expected;unsigned char source[1020],saved[1020],payload[1020];memset(&box,0xCC,sizeof box);box.m.pos=SIZE_MAX-123;box.m.length=SIZE_MAX;
 for(size_t i=0;i<sizeof(box.m.buffer);i++)box.m.buffer[i]=(i*29+pattern)&255;
 for(size_t i=0;i<sizeof source;i++)source[i]=(i*17+pattern)&255;
 for(size_t i=0;i<sizeof source;i++)saved[i]=source[i];
 for(size_t i=0;i<n;i++)payload[i]=PAYLOAD;
 memcpy(&expected,&box,sizeof box);error_t e=CALL;oracle(&expected,payload,n,type);
 assert(e==NO_ERROR);assert(memcmp(&box,&expected,sizeof box)==0);assert(memcmp(source,saved,sizeof source)==0);(*count)++;
}
int main(void){size_t count=0;
LOOPS
 printf("cases=%zu\n",count);return 0;}
''';code=code.replace('PAYLOAD','box.m.buffer[i]' if header else 'source[i]').replace('CALL','mqttSnFormatHeader(&box.m,(MqttSnMsgType)type,n)' if header else 'mqttSnFormat'+kind+'(&box.m,source,n)')
 if header:
  loops='for(size_t n=0;n<=1020;n++)for(unsigned type=0;type<256;type++)for(unsigned p=0;p<8;p++)check(n,type,p*37,&count);\nconst unsigned high[]={256,65535,0x80000000U,0xFFFFFFFFU};const size_t lens[]={0,1,252,253,254,1020};for(unsigned k=0;k<4;k++)for(unsigned j=0;j<6;j++)for(unsigned p=0;p<8;p++)check(lens[j],high[k],p*37,&count);';count=2091200
 else:
  t='MQTT_SN_MSG_TYPE_WILLMSG' if kind=='WillMsg' else 'MQTT_SN_MSG_TYPE_WILLMSGUPD';loops='for(size_t n=0;n<=1020;n++)for(unsigned p=0;p<256;p++)check(n,'+t+',p,&count);';count=261376
 code=code.replace('LOOPS',loops);src.write_text(code);entries.append((kind,src,count))
diag=w/'null-zero.c';diag.write_text(common+'int main(void){MqttSnMessage m;return mqttSnFormatWillMsg(&m,NULL,0);}\n')
extra={pathlib.Path(__file__),native,run/'run-inputs.json',profile/'config/net_config.h',diag}|{x[1] for x in entries};before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
def compile(src,exe,name):
 cc=shlex.split(native.read_text());cc.remove('-fsyntax-only');cc[-1]=str(src);cc+=['mqtt_sn/mqtt_sn_message.c',str(r.parent/'Common/cpu_endian.c'),'-O2','-g','-fno-omit-frame-pointer','-fsanitize=address,undefined','-fno-sanitize-recover=all','-ffunction-sections','-fdata-sections','-Wl,--gc-sections','-Werror=implicit-function-declaration','-Werror=incompatible-pointer-types','-o',str(exe)];v.command_run(cc,w,name+'-compile',timeout=120)
try:
 results=[]
 for kind,src,count in entries:
  exe=w/(kind+'.bin');compile(src,exe,kind);v.command_run(['nm','-u',str(exe)],w,kind+'-undefined');assert not re.search(r'\b(?:mqttSn\w+|swapInt16)\b',(w/(kind+'-undefined.log')).read_text());v.command_run([str(exe)],w,kind+'-run',timeout=180);assert (w/(kind+'-run.log')).read_text().strip()=='cases='+str(count);results.append({'function':'mqttSnFormat'+kind,'source_cases':count,'passed':True});print(results[-1],flush=True)
 exe=w/'null-zero.bin';compile(diag,exe,'null-zero');diagnostic={'outside_candidate_non_null_source_requirement':True}
 try:v.command_run([str(exe)],w,'null-zero-run',timeout=30);diagnostic['execution']='returned_zero_without_sanitizer_report'
 except RuntimeError as e:diagnostic['execution']='nonzero_exit';diagnostic['message']=str(e)
 diagnostic['log']=(w/'null-zero-run.log').read_text();v.write_json(w/'result.json',{'fixtures':results,'source_cases':sum(x['source_cases'] for x in results),'all_scoped_passed':True,'helper_replacements':False,'original_formatter_header_swap_bodies':True,'null_zero_diagnostic':diagnostic,'scope':'Every payload length0..1020, all header byte types plus four high unsigned values at selected lengths, selected header payload patterns, all256 wrapper patterns. Independent byte-loop wire oracle, complete context/canary/source frames. Non-NULL wrapper sources even at zero length. Counts source cases, not retained runtime calls.'})
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
