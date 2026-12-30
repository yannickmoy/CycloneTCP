"""Instrumented original-body MQTT-SN entry tests; excluded calls abort via typed linker wrappers."""
import argparse,pathlib,json,sys,shlex,re,subprocess,resource,signal
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v;import inventory
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();native=run/'mqtt_sn__mqtt_sn_client.c/native-command.txt';src=w/'entry.c';sentinels=w/'sentinels.c'
names=['mqttSnClientOpenConnection','mqttSnClientSendSearchGw','mqttSnClientProcessEvents','netGetRandRange','mqttSnClientEstablishConnection','mqttSnClientSendConnect','mqttSnClientSaveSession','mqttSnClientShutdownConnection','mqttSnClientSendDisconnect','tlsFree','socketClose'];files=['mqtt_sn/mqtt_sn_client_transport.c','mqtt_sn/mqtt_sn_client_message.c','mqtt_sn/mqtt_sn_client_misc.c','core/net.c','core/socket.c',str(r.parent/'CycloneSSL/tls/tls.c')];defs={}
for rel in files:
 s=pathlib.Path(rel).read_text()
 for f in inventory.definitions(s):
  if f['name'] in names:defs[f['name']]=f['signature']
assert set(defs)==set(names)
sentinels.write_text('#include "mqtt_sn/mqtt_sn_client.h"\n#include "mqtt_sn/mqtt_sn_client_transport.h"\n#include "mqtt_sn/mqtt_sn_client_message.h"\n#include "mqtt_sn/mqtt_sn_client_misc.h"\n#include <stdlib.h>\n'+''.join(defs[n].replace(n,'__wrap_'+n,1)+' { abort(); }\n' for n in names))
src.write_text(r'''#include "mqtt_sn/mqtt_sn_client.h"
#include <assert.h>
#include <stdio.h>
#include <string.h>
#include <limits.h>
static unsigned long cases[3];
static void check(unsigned which,uint32_t state,uint32_t protocol,uint32_t pattern){
 if((which==0&&(state==0||state==1||state==5))||(which==1&&(state==0||state==2||state==4||state==5))||(which==2&&(state==3||state==4||state==9)))return;
 MqttSnClientContext c,expected;memset(&c,(unsigned char)pattern,sizeof c);c.state=(MqttSnClientState)state;c.transportProtocol=(MqttSnTransportProtocol)protocol;c.socket=NULL;
 if(protocol==MQTT_SN_TRANSPORT_PROTOCOL_DTLS)c.dtlsContext=NULL;
 memcpy(&expected,&c,sizeof c);IpAddr addr;systemTicks=pattern;error_t e;
 if(which==0)e=mqttSnClientSearchGateway(&c,&addr,(uint16_t)pattern);
 else if(which==1)e=mqttSnClientConnect(&c,(bool_t)pattern);
 else e=mqttSnClientDisconnect(&c,pattern);
 bool_t done=(which==1&&state==3)||(which==2&&state==0);if(!done)expected.state=MQTT_SN_CLIENT_STATE_DISCONNECTED;
 assert(e==(done?NO_ERROR:ERROR_WRONG_STATE));assert(memcmp(&c,&expected,sizeof c)==0);assert(systemTicks==pattern);cases[which]++;
}
int main(int argc,char **argv){if(argc>1){MqttSnClientContext c={.state=MQTT_SN_CLIENT_STATE_DISCONNECTED};mqttSnClientConnect(&c,0);return 99;}
 const uint32_t protocols[]={0,1,2,3,0x7fffffffu,0x80000000u,0xffffffffu};
 for(unsigned w=0;w<3;w++)for(unsigned s=0;s<65536;s++)for(unsigned p=0;p<7;p++)check(w,s,protocols[p],s*65537u+p*0x23456789u);
 const uint32_t states[]={65536,0x7fffffff,0x80000000,0xffffffff};for(unsigned w=0;w<3;w++)for(unsigned s=0;s<4;s++)for(unsigned p=0;p<7;p++)check(w,states[s],protocols[p],0xffffffffu-s*0x12345678u);
 MqttSnClientContext c;IpAddr addr;
 assert(mqttSnClientSearchGateway(NULL,NULL,0)==ERROR_INVALID_PARAMETER);assert(mqttSnClientSearchGateway(NULL,&addr,0xffff)==ERROR_INVALID_PARAMETER);assert(mqttSnClientSearchGateway(&c,NULL,0xffff)==ERROR_INVALID_PARAMETER);
 assert(mqttSnClientConnect(NULL,INT_MIN)==ERROR_INVALID_PARAMETER);assert(mqttSnClientDisconnect(NULL,0xffffffffu)==ERROR_INVALID_PARAMETER);
 static const MqttSnClientContext connected={.state=MQTT_SN_CLIENT_STATE_ACTIVE},disconnected={.state=MQTT_SN_CLIENT_STATE_DISCONNECTED};
 assert(mqttSnClientConnect((MqttSnClientContext*)&connected,INT_MAX)==NO_ERROR);assert(mqttSnClientDisconnect((MqttSnClientContext*)&disconnected,0xffffffffu)==NO_ERROR);
 printf("search=%lu connect=%lu disconnect=%lu supplemental=7\n",cases[0],cases[1],cases[2]);return 0;}
''')
extra={pathlib.Path(__file__),native,src,sentinels,run/'run-inputs.json',run/'mqtt_sn__mqtt_sn_client.c/config/net_config.h'};before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
try:
 a=shlex.split(native.read_text());a.remove('-fsyntax-only');a[-1]=str(src);a+=['mqtt_sn/mqtt_sn_client.c','mqtt_sn/mqtt_sn_client_transport.c',str(r.parent/'Common/os_port_none.c'),str(sentinels),'-O1','-fno-inline','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Werror=implicit-function-declaration','-Wl,--gc-sections']+['-Wl,--wrap='+n for n in names]+['-o',str(w/'native')];v.command_run(a,w,'compile',timeout=120);v.command_run([str(w/'native')],w,'run',timeout=180);v.write_json(w/'sentinel-command.json',[str(w/'native'),'outside-scope']);
 with (w/'sentinel.log').open('w') as stream:neg=subprocess.run([str(w/'native'),'outside-scope'],stdout=stream,stderr=subprocess.STDOUT,preexec_fn=lambda:resource.setrlimit(resource.RLIMIT_CORE,(0,0)))
 assert neg.returncode==-signal.SIGABRT,neg.returncode
 text=(w/'run.log').read_text();m=re.fullmatch(r'search=(\d+) connect=(\d+) disconnect=(\d+) supplemental=7\n',text);assert m;counts=list(map(int,m.groups()));assert counts==[458759,458752,458759],counts;v.write_json(w/'result.json',{'all_passed':True,'outside_scope_negative_exit':neg.returncode,'source_cases':sum(counts)+7,'SearchGateway':counts[0],'Connect':counts[1],'Disconnect':counts[2],'supplemental':7,'excluded_call_sentinels':names,'original_target_clock_close_bodies':True,'helper_replacements':True,'scope':'Typed linker wrappers abort on every excluded network, DTLS or resource-release call. Original targets, close and bare-metal clock retained; this instrumented test is not a full native-stack link.'});print(text,flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
