"""Original transport/socket units: safe null paths and isolated null-send sanitizer diagnostics."""
import argparse,pathlib,json,sys,shlex,re,subprocess
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();native=run/'modbus__modbus_server_transport.c/native-command.txt';src=w/'entry.c'
src.write_text(r'''
#include "modbus/modbus_server.h"
#include "modbus/modbus_server_transport.h"
#include <assert.h>
#include <string.h>
#include <stdio.h>
#include <stdlib.h>
#include <limits.h>
_Static_assert(MODBUS_SERVER_TLS_SUPPORT==ENABLED,"TLS retained");
int main(int argc,char **argv){
 static const ModbusClientConnection c={.socket=NULL,.tlsContext=NULL};unsigned long cases=0;
#if KIND==2
 unsigned n=argc==2?(unsigned)atoi(argv[1]):0;size_t out=42;char data;return modbusServerSendData((ModbusClientConnection*)&c,n&1?NULL:&data,n&1?SIZE_MAX:0,n&2?NULL:&out,UINT_MAX);
#else
 for(unsigned x=0;x<65536;x++){
  const size_t lengths[]={0,1,SIZE_MAX,SIZE_MAX-1};uint_t flags=x*65537U;uint16_t port=(uint16_t)x;
#if KIND==0
  IpAddr addr,expected;memset(&addr,(unsigned char)x,sizeof addr);memcpy(&expected,&addr,sizeof addr);
  for(unsigned nulladdr=0;nulladdr<2;nulladdr++){assert(modbusServerEstablishConnection((ModbusClientConnection*)&c,nulladdr?NULL:&addr,port)==ERROR_INVALID_PARAMETER);assert(!memcmp(&addr,&expected,sizeof addr));cases++;}
#elif KIND==4
  for(unsigned l=0;l<4;l++){ModbusClientConnection a,expected;memset(&a,(unsigned char)x,sizeof a);a.socket=NULL;a.tlsContext=NULL;memcpy(&expected,&a,sizeof a);expected.requestAduLen=0;assert(modbusServerReceiveData(&a,&a.requestAduLen,lengths[l],&a.requestAduLen,flags)==ERROR_INVALID_PARAMETER);assert(!memcmp(&a,&expected,sizeof a));cases++;}
#else
  for(unsigned l=0;l<4;l++)for(unsigned d=0;d<3;d++)for(unsigned out=0;out<2;out++){
   unsigned char data[8],expected[8];memset(data,(unsigned char)x,sizeof data);memcpy(expected,data,sizeof data);struct {size_t a,n,z;} n={0x1357,(size_t)~x,0x2468};void *p=d==0?NULL:d==1?data:data+8;error_t e;
#if KIND==1
   e=modbusServerReceiveData((ModbusClientConnection*)&c,p,lengths[l],out?&n.n:NULL,flags);
#else
   e=socketSendTo(NULL,NULL,port,p,lengths[l],out?&n.n:NULL,flags);
#endif
   assert(e==ERROR_INVALID_PARAMETER);assert(!memcmp(data,expected,sizeof data));assert(n.a==0x1357 && n.z==0x2468 && n.n==(out?0:(size_t)~x));cases++;
  }
#endif
 }
 printf("cases=%lu\n",cases);return 0;
#endif
}
''')
extra={pathlib.Path(__file__),native,src,run/'run-inputs.json',run/'modbus__modbus_server_transport.c/config/net_config.h'};before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
try:
 results=[]
 for kind in [1,2,3,4]:
  nd=w/str(kind);nd.mkdir();cmd=shlex.split(native.read_text());cmd.remove('-fsyntax-only');cmd[-1]=str(src);cmd+=['modbus/modbus_server_transport.c','core/socket.c',f'-DKIND={kind}','-O3','-flto','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Werror=implicit-function-declaration','-Wl,--gc-sections','-o',str(nd/'native')];rec={'kind':kind}
  try:
   v.command_run(cmd,nd,'compile',timeout=120)
   if kind==2:
    diagnostics=[]
    for i in range(4):
     command=[str(nd/'native'),str(i)];v.write_json(nd/(str(i)+'-run.json'),command);cp=subprocess.run(command,capture_output=True,text=True,timeout=30);(nd/(str(i)+'-run.log')).write_text(cp.stdout+cp.stderr);ok=cp.returncode!=0 and 'member access within null pointer' in cp.stderr and 'Socket' in cp.stderr;diagnostics.append({'case':i,'exit_code':cp.returncode,'null_socket_access_detected':ok});assert ok
    rec.update(diagnostics=diagnostics,passed=True)
   else:
    v.command_run([str(nd/'native')],nd,'run',timeout=120);log=(nd/'run.log').read_text();rec['source_cases']=int(re.search(r'cases=(\d+)',log)[1]);rec['passed']=rec['source_cases']==(131072 if kind==0 else 262144 if kind==4 else 1572864)
  except (RuntimeError,subprocess.TimeoutExpired) as e:rec.update(passed=False,error=str(e))
  results.append(rec);print(rec,flush=True)
 v.write_json(w/'result.json',{'all_expectations_met':all(x['passed'] for x in results),'source_cases':sum(x.get('source_cases',0) for x in results),'fixtures':results,'instrumentation':'Original target and full core/socket.c; no helper replacements. O3 LTO, ASan/UBSan; source cases may be optimized. Four separate null-SendData diagnostics are expected failures.'})
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
