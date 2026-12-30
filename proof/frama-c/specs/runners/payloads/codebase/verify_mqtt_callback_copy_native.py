"""Exercise the complete callback-choice product without invoking callbacks."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();item=json.load((b/'mqtt-callback-copy-contexts.json').open())[0];fields=item['fields'];fn=item['fn'];profile=run/'mqtt__mqtt_client.c';native=profile/'native-command.txt';control=out/'control.c'
groups={'conn':('void','MqttClientContext *context,uint8_t flags,uint8_t code','(void)context;(void)flags;(void)code;'), 'publish':('void','MqttClientContext *context,const char_t *topic,const uint8_t *message,size_t length,bool_t dup,MqttQosLevel qos,bool_t retain,uint16_t packetId','(void)context;(void)topic;(void)message;(void)length;(void)dup;(void)qos;(void)retain;(void)packetId;'), 'ack':('void','MqttClientContext *context,uint16_t packetId','(void)context;(void)packetId;'), 'ping':('void','MqttClientContext *context','(void)context;'), 'tls':('error_t','MqttClientContext *context,TlsContext *tls','(void)context;(void)tls;')}
source='#include "mqtt/mqtt_client.c"\n#include <assert.h>\n#include <stdint.h>\n#include <stdio.h>\n#include <string.h>\n_Static_assert(MQTT_CLIENT_TLS_SUPPORT==ENABLED && sizeof(MqttClientCallbacks)==10*sizeof(MqttClientConnAckCallback),"Reviewed ten-field TLS-enabled layout without padding");\nstatic unsigned invoked;\n'
for group,(ret,args,unused) in groups.items():
 for suffix in ['A','B']:source+=f'static {ret} callback_{group}_{suffix}({args})'+'{'+unused+'invoked++;'+('return NO_ERROR;' if ret=='error_t' else '')+'}\n'
source+='int main(void) {\n MqttClientContext context,expected;MqttClientCallbacks callbacks,before;unsigned calls=0;\n for(unsigned pattern=0;pattern<59049;pattern++)for(unsigned alias=0;alias<2;alias++) {\n  memset(&context,pattern%256,sizeof context);memset(&callbacks,(pattern+1)%256,sizeof callbacks);unsigned digits=pattern;\n'
for field,group in fields:source+=f'  callbacks.{field}=digits%3==0?NULL:digits%3==1?callback_{group}_A:callback_{group}_B;digits/=3;\n'
source+='  if(alias) {\n'
for field,group in fields:source+=f'   context.callbacks.{field}=callbacks.{field};\n'
source+='  }\n  memcpy(&expected,&context,sizeof context);memcpy(&before,&callbacks,sizeof callbacks);\n'
for field,group in fields:source+=f'  expected.callbacks.{field}=callbacks.{field};\n'
source+='''  const MqttClientCallbacks *input=alias?&context.callbacks:&callbacks;
  assert(mqttClientRegisterCallbacks(&context,input)==NO_ERROR);calls++;
  assert(memcmp(&context,&expected,sizeof context)==0);assert(memcmp(&callbacks,&before,sizeof callbacks)==0);assert(invoked==0);
 }
 assert(mqttClientRegisterCallbacks(NULL,NULL)==ERROR_INVALID_PARAMETER);calls++;
 assert(mqttClientRegisterCallbacks(NULL,&callbacks)==ERROR_INVALID_PARAMETER);calls++;
 assert(mqttClientRegisterCallbacks(NULL,&callbacks+1)==ERROR_INVALID_PARAMETER);calls++;
 assert(calls==118101);printf("actual_calls=%u; all 3^10 callback choices, self-copy, complete frames and zero invocations passed\\n",calls);
}
''';control.write_text(source)
extra={native,control,profile/'config/net_config.h',pathlib.Path(__file__).resolve(),b/'mqtt-callback-copy-contexts.json'};before=v.inputs(extra);v.write_json(out/'inputs-before.json',before)
a=shlex.split(native.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(out/'control')]
try:v.command_run(a,out,'compile');v.command_run([str(out/'control')],out,'run')
finally:
 after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);v.write_json(out/'status.json',{'inputs_unchanged':before==after})
assert before==after;text=(out/'run.log').read_text();m=re.search(r'actual_calls=(\d+);',text);assert m;v.write_json(out/'result.json',{'function':fn,'actual_calls':int(m[1]),'inputs_unchanged':True,'scope':'TLS-enabled ten-field structure, all 3^10 NULL/A/B typed callback combinations, separate/exact-alias source, 256 context byte patterns, NULL context with NULL/live/one-past source. Fieldwise expected-copy oracle, complete context/source frames and zero callback invocations. ASan/UBSan.'});print(text)
