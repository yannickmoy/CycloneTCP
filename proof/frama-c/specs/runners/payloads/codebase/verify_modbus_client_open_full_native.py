"""Original failed connection opening with a full non-TCP socket table."""
import argparse,pathlib,json,sys,shlex,re,subprocess
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v;import inventory
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);a=p.parse_args();run=a.run.resolve();w=a.out.resolve();w.mkdir();profile=run/'modbus__modbus_client_transport.c';test=w/'test.c';prefix='#define TRACE_LEVEL MODBUS_TRACE_LEVEL\n#include "core/net.h"\n#include "core/socket_misc.h"\n#include "core/tcp_misc.h"\n#include "modbus/modbus_client.h"\n#include "modbus/modbus_client_transport.h"\n#include "debug.h"\n'
selected=[('core/socket.c','socketOpenEx'),('core/socket_misc.c','socketAllocate'),('core/tcp.c','tcpGetDynamicPort'),('core/tcp.c','tcpIsPortInUse'),('core/tcp.c','tcpKillOldestConnection'),('core/net.c','netLock'),('core/net.c','netUnlock'),('core/net_misc.c','netGenerateRandRange'),('core/net_misc.c','netGenerateRand'),('core/net_misc.c','netGenerateRandBit')];units=[]
for src,name in selected:
 text=(r/src).read_text();f=next(x for x in inventory.definitions(text) if x['name']==name);unit=w/(name+'.c');unit.write_text(prefix+text[f['start']:f['end']]+'\n');units.append(unit)
backends=[('core/socket.c','socketSetInterface','NULL,NULL'),('core/socket.c','socketSetTimeout','NULL,0'),('../CycloneSSL/tls/tls.c','tlsInit',''),('../CycloneSSL/tls/tls.c','tlsSetVersion','NULL,0,0'),('../CycloneSSL/tls/tls.c','tlsSetConnectionEnd','NULL,0'),('../CycloneSSL/tls/tls.c','tlsSetSocketCallbacks','NULL,NULL,NULL,NULL'),('../CycloneSSL/tls/tls.c','tlsSetBufferSize','NULL,0,0'),('../CycloneSSL/tls/tls.c','tlsRestoreSessionState','NULL,NULL'),('core/tcp_misc.c','tcpComputeWindowScaleFactor','NULL'),('core/tcp_misc.c','tcpChangeState','NULL,0'),('core/tcp_misc.c','tcpDeleteControlBlock','NULL'),('core/udp.c','udpGetDynamicPort','NULL'),('core/socket.c','socketSend','NULL,NULL,0,NULL,0'),('core/socket.c','socketReceive','NULL,NULL,0,NULL,0')];stubs=[]
for src,name,call in backends:
 text=(r/src).read_text();f=next(x for x in inventory.definitions(text) if x['name']==name);stubs.append(text[f['start']:f['body_start']-1].strip()+'{abort();}\n')
switch=''.join('case '+str(i)+':'+name+'('+call+');break;' for i,(_,name,call) in enumerate(backends))
test.write_text(prefix+'#include <assert.h>\n#include <stdlib.h>\n#include <stdio.h>\n#include <stdint.h>\n#include <string.h>\n'+''.join(stubs)+r'''
extern volatile systime_t systemTicks;
_Static_assert(MODBUS_CLIENT_TLS_SUPPORT==ENABLED && TCP_SUPPORT==ENABLED && NET_RTOS_SUPPORT==DISABLED,"recorded profile");
static unsigned long cases;
static void check(uint32_t x,unsigned mode){
 ModbusClientContext c,want;NetContext net,reference;memset(&c,(unsigned char)x,sizeof c);memset(&net,(unsigned char)(x>>8),sizeof net);c.netContext=&net;net.entropy=x;
 for(unsigned i=0;i<36;i++)net.randState.s[i]=(uint8_t)(x+i*17);
 for(unsigned i=0;i<SOCKET_MAX_COUNT;i++)net.socketTable[i].type=mode==0?2+x:mode==1?0xffff0000U|x:UINT32_MAX-i;
 systemTicks=x;memcpy(&reference,&net,sizeof net);(void)netGenerateRandRange(&reference,SOCKET_EPHEMERAL_PORT_MIN,SOCKET_EPHEMERAL_PORT_MAX);memcpy(&want,&c,sizeof c);want.socket=NULL;
 assert(modbusClientOpenConnection(&c)==ERROR_OPEN_FAILED);assert(!memcmp(&c,&want,sizeof c));assert(!memcmp(&net,&reference,sizeof net));assert(systemTicks==x);cases++;
}
int main(int argc,char **argv){
 if(argc==2){switch(atoi(argv[1])){'''+switch+r'''}return 0;}
 if(argc==3){ModbusClientContext c={0};NetContext net={0};c.netContext=&net;unsigned mode=(unsigned)atoi(argv[2]);for(unsigned i=0;i<SOCKET_MAX_COUNT;i++){net.socketTable[i].type=mode==0?SOCKET_TYPE_DGRAM:SOCKET_TYPE_STREAM;net.socketTable[i].state=TCP_STATE_TIME_WAIT;net.socketTable[i].ownedFlag=FALSE;}if(mode==0)net.socketTable[0].type=SOCKET_TYPE_UNUSED;(void)modbusClientOpenConnection(&c);return 0;}
 for(uint32_t i=0;i<65536;i++)for(unsigned mode=0;mode<3;mode++)check(i,mode);
 printf("ORIGINAL_OPEN_FULL calls=%lu client_frame=checked network_frame=checked generator_once=checked clock_frame=checked\n",cases);return 0;
}
''')
cmd=shlex.split((profile/'native-command.txt').read_text());an=list(cmd);an.remove('-fsyntax-only');an[1:1]=['-E','-P'];audit=[]
for (src,name),unit in zip(selected,units):
 an[-1]=src;x=subprocess.check_output(an,text=True);an[-1]=str(unit);y=subprocess.check_output(an,text=True);f1=next(f for f in inventory.definitions(x) if f['name']==name);f2=next(f for f in inventory.definitions(y) if f['name']==name);assert v.verify.tokens(x[f1['start']:f1['end']])==v.verify.tokens(y[f2['start']:f2['end']]);audit.append(name)
v.write_json(w/'source-audit.json',{'original_bodies':audit,'original_full_units':['modbus/modbus_client_transport.c','../Common/os_port_none.c']});units+=[r/'modbus/modbus_client_transport.c',r.parent/'Common/os_port_none.c'];extra={pathlib.Path(__file__),test,run/'run-inputs.json',profile/'native-command.txt',profile/'config/net_config.h'}|set(units);before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
try:
 cmd[0]='gcc';cmd.remove('-fsyntax-only');cmd=cmd[:-1]+['-O1','-g','-fno-inline','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-fno-omit-frame-pointer','-Werror=incompatible-pointer-types','-Werror=implicit-function-declaration']+[str(x) for x in units]+[str(test),'-Wl,--gc-sections','-o',str(w/'test')];v.command_run(cmd,w,'compile',120);rows=[];cases=0
 for label,argv in [('run',[str(w/'test')])]+[('backend-'+str(i),[str(w/'test'),str(i)]) for i in range(len(backends))]+[('outside-'+str(i),[str(w/'test'),'outside',str(i)]) for i in range(2)]:
  v.write_json(w/(label+'.json'),argv);cp=subprocess.run(argv,capture_output=True,text=True,timeout=60);(w/(label+'.log')).write_text(cp.stdout+cp.stderr)
  if label=='run':
   m=re.fullmatch(r'ORIGINAL_OPEN_FULL calls=(\d+) client_frame=checked network_frame=checked generator_once=checked clock_frame=checked\n',cp.stdout);ok=cp.returncode==0 and bool(m) and not cp.stderr;cases=int(m[1]) if m else 0
  else:ok=cp.returncode==-6
  row={'case':label,'exit_code':cp.returncode,'expectation_met':ok};rows.append(row);print(row,flush=True);assert ok
 v.write_json(w/'result.json',{'all_passed':True,'source_cases':cases,'results':rows,'qualification':'Original selected allocation/port/generator bodies, full original client transport/OS units. Native state is initialized. A cloned actual range-generator call checks that failed opening advances generator state exactly once; no independent randomness oracle. Excluded live allocation/TCP reclamation/TLS backends abort.'})
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
