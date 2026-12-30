"""Native null-socket wrapper calls using original socket.c, without replacement helpers."""
import argparse,pathlib,json,sys,shlex,re,subprocess
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();native=run/'mqtt_sn__mqtt_sn_client.c/native-command.txt';src=w/'entry.c'
src.write_text(r'''#include "mqtt_sn/mqtt_sn_client.h"
#include "mqtt_sn/mqtt_sn_client_transport.h"
#include <assert.h>
#include <string.h>
#include <stdio.h>
int main(void){
 _Static_assert(MQTT_SN_CLIENT_SUPPORT==ENABLED&&MQTT_SN_CLIENT_DTLS_SUPPORT==ENABLED,"profile");
 unsigned cases=0;
 for(unsigned i=0;i<256;i++){
  const size_t lengths[]={0,1,SIZE_MAX,SIZE_MAX-1};size_t len=lengths[i%4];systime_t timeout=0x01010101U*i;
#if ALIAS
  MqttSnClientContext c,expected;memset(&c,(unsigned char)i,sizeof c);c.socket=NULL;c.transportProtocol=(MqttSnTransportProtocol)PROTO;memcpy(&expected,&c,sizeof c);expected.message.length=0;
  error_t e=mqttSnClientReceiveDatagram(&c,NULL,NULL,&c.message.length,len,&c.message.length,timeout);assert(e==ERROR_INVALID_PARAMETER&&memcmp(&c,&expected,sizeof c)==0);cases++;
#else
  static const MqttSnClientContext c={.socket=NULL,.transportProtocol=(MqttSnTransportProtocol)PROTO,.gwPort=1884};
  for(unsigned nullargs=0;nullargs<2;nullargs++){
   unsigned char data[8],expected[8];IpAddr addr,expectedAddr;uint16_t port=(uint16_t)(i*257);struct {size_t a,n,z;} out={0x1357,~(size_t)i,0x2468};memset(data,(unsigned char)i,sizeof data);memcpy(expected,data,sizeof data);memset(&addr,(unsigned char)~i,sizeof addr);memcpy(&expectedAddr,&addr,sizeof addr);
#if KIND==0
   error_t e=mqttSnClientBroadcastDatagram((MqttSnClientContext*)&c,nullargs?NULL:&addr,port,nullargs?NULL:data,len);
#elif KIND==1
   error_t e=mqttSnClientSendDatagram((MqttSnClientContext*)&c,nullargs?NULL:data,len);
#else
   error_t e=mqttSnClientReceiveDatagram((MqttSnClientContext*)&c,nullargs?NULL:&addr,nullargs?NULL:&port,nullargs?NULL:data,len,&out.n,timeout);
#endif
   assert(e==ERROR_INVALID_PARAMETER);assert(memcmp(data,expected,sizeof data)==0&&memcmp(&addr,&expectedAddr,sizeof addr)==0&&port==(uint16_t)(i*257));assert(out.a==0x1357&&out.z==0x2468);
#if KIND==2
   assert(out.n==0);
#else
   assert(out.n==~(size_t)i);
#endif
   cases++;
  }
#endif
 }
 printf("cases=%u\n",cases);return 0;}
''')
fixtures=[(k,p,0) for k in range(3) for p in ([0,1,2,3,2147483647,2147483648,4294967295] if k==0 else [0,1,3,2147483647,2147483648,4294967295])]+[(2,p,1) for p in [0,1,3,2147483647,2147483648,4294967295]]
extra={pathlib.Path(__file__),native,src,run/'run-inputs.json',run/'mqtt_sn__mqtt_sn_client.c/config/net_config.h'};before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
try:
 results=[]
 for kind,proto,alias in fixtures:
  name=f'{kind}-{proto}-{alias}';nd=w/name;nd.mkdir();cmd=shlex.split(native.read_text());cmd.remove('-fsyntax-only');cmd[-1]=str(src);cmd+=['mqtt_sn/mqtt_sn_client_transport.c','core/socket.c',f'-DKIND={kind}',f'-DPROTO={proto}U',f'-DALIAS={alias}','-O3','-flto','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Werror=implicit-function-declaration','-Wl,--gc-sections','-o',str(nd/'native')];rec={'kind':kind,'protocol':proto,'alias':bool(alias)}
  try:
   v.command_run(cmd,nd,'compile',timeout=120);v.command_run([str(nd/'native')],nd,'run',timeout=120);log=(nd/'run.log').read_text();rec['source_cases']=int(re.search(r'cases=(\d+)',log)[1]);rec['passed']=rec['source_cases']==(256 if alias else 512)
  except (RuntimeError,subprocess.TimeoutExpired) as e:rec.update(passed=False,error=str(e))
  results.append(rec);print(rec,flush=True)
 v.write_json(w/'result.json',{'all_passed':all(x['passed'] for x in results),'source_cases':sum(x.get('source_cases',0) for x in results),'fixtures':results,'instrumentation':'Original target and full core/socket.c; no helper replacements. O3 LTO, ASan/UBSan; source cases may be optimized.'})
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
