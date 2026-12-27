"""Native original-body Modbus server lifecycle checks and excluded-backend controls."""
import argparse,pathlib,json,sys,shlex,subprocess,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v;import inventory
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);a=p.parse_args();run=a.run.resolve();w=a.out.resolve();w.mkdir();profile=run/'modbus__modbus_server_transport.c'
selected={'modbus/modbus_server_transport.c':['modbusServerAcceptConnection'],'core/socket.c':['socketAccept']};units=[];audit=[]
for src,names in selected.items():
 s=(r/src).read_text();prefix=s[:s.index('/*@')];prefix=prefix[:prefix.rfind('/**')];parts=[]
 for name in names:
  f=next(x for x in inventory.definitions(s) if x['name']==name);parts.append(s[f['start']:f['end']])
 # Includes are copied exactly from the original unit; no preceding functions/macros are imported.
 includes='\n'.join(x for x in s.splitlines() if x.startswith(('#include','#define TRACE_LEVEL')))
 constants=''
 if src=='core/socket.c':
  aa=s.index('const SocketMsg SOCKET_DEFAULT_MSG');zz=s.index('};',aa)+2;constants=s[aa:zz]+'\n'
 dst=w/(pathlib.Path(src).stem+'_selected.c');dst.write_text(includes+'\n'+constants+'\n'.join(parts)+'\n');units.append(dst)
 cmd=shlex.split((profile/'native-command.txt').read_text());cmd.remove('-fsyntax-only');cmd[1:1]=['-E','-P'];cmd[-1]=src;orig=subprocess.check_output(cmd,text=True);cmd[-1]=str(dst);new=subprocess.check_output(cmd,text=True)
 for name in names:
  f=next(x for x in inventory.definitions(orig) if x['name']==name);g=next(x for x in inventory.definitions(new) if x['name']==name);assert v.verify.tokens(orig[f['start']:f['end']])==v.verify.tokens(new[g['start']:g['end']]);audit.append(name)
backends={'core/socket.c':['socketSetTimeout','socketClose'],'modbus/modbus_server_security.c':['modbusServerOpenSecureConnection'],'modbus/modbus_server_transport.c':['modbusServerCloseConnection'],'core/tcp.c':['tcpAccept'],'core/ip.c':['ipAddrToString']}
# Locate definitions if the established source path differs in this checkout.
def definition(name,preferred):
 candidates=[r/preferred]
 if not candidates[0].exists() or not any(x['name']==name for x in inventory.definitions(candidates[0].read_text(errors='replace'))):
  candidates=[pathlib.Path(x) for x in subprocess.check_output(['rg','-l','^.*\\b'+name+r'\(',str(r),str(r.parent/'Common'),str(r.parent/'CycloneSSL'),'--glob','*.c','--glob','!out-*','--glob','!proof/**'],text=True).splitlines() if '/proof/' not in x]
 for pp in candidates:
  s=pp.read_text(errors='replace');ff=next((x for x in inventory.definitions(s) if x['name']==name),None)
  if ff:return s[ff['start']:ff['body_start']-1].strip()
 raise AssertionError(name)
stubs=[];controls=[]
for src,names in backends.items():
 for name in names:
  sig=definition(name,src);stubs.append(sig+'{abort();}\n');params=sig[sig.index('(')+1:sig.rfind(')')];n=0 if params.strip() in ['void',''] else len(params.split(','));controls.append((name,name+'('+','.join('0' for _ in range(n))+');'))
units += [r.parent/'Common/os_port_none.c',r.parent/'Common/cpu_endian.c']
test=w/'test.c';test.write_text(r'''
#include "modbus/modbus_server.h"
#include "modbus/modbus_server_transport.h"
#include "modbus/modbus_server_misc.h"
#include "modbus/modbus_server_pdu.h"
#include "modbus/modbus_server_security.h"
#include "core/udp.h"
#include "core/raw_socket.h"
#include "core/tcp.h"
#include "core/net_mem.h"
#include <assert.h>
#include <string.h>
#include <stdio.h>
#include <stdlib.h>
#include <limits.h>
_Static_assert(MODBUS_SERVER_TLS_SUPPORT==ENABLED && NET_RTOS_SUPPORT==DISABLED && TCP_SUPPORT==ENABLED && MODBUS_SERVER_DIAG_SUPPORT==DISABLED,"recorded profile");
_Static_assert(sizeof(bool_t)==4 && sizeof(ModbusConnectionState)==4,"recorded widths");
'''+''.join(stubs)+r'''
static unsigned long tests;
static void check(uint32_t type,unsigned use_null){
 if(!use_null && type==SOCKET_TYPE_STREAM)return;
 ModbusServerContext c,want;Socket so,saved;memset(&c,0xA5,sizeof c);memset(&so,0x5A,sizeof so);so.type=type;c.socket=use_null?NULL:&so;memcpy(&want,&c,sizeof c);memcpy(&saved,&so,sizeof so);
 modbusServerAcceptConnection(&c);assert(!memcmp(&c,&want,sizeof c));assert(!memcmp(&so,&saved,sizeof so));tests++;
}
int main(int argc,char **argv){
 if(argc==2){switch(atoi(argv[1])){
'''+''.join('case '+str(i+1)+':'+call+'return 0;\n' for i,(name,call) in enumerate(controls))+r'''
 default:abort();}}
 if(argc==3){ModbusServerContext c={0};Socket so={0};so.type=SOCKET_TYPE_STREAM;c.socket=&so;modbusServerAcceptConnection(&c);return 0;}
 for(uint32_t x=0;x<65536;x++){
  uint32_t types[]={x,0xffff0000U|x,0x80000000U|x,x<<16,x*65537U};
  for(unsigned j=0;j<5;j++)check(types[j],0);
  check(x,1);
 }
 static const Socket sock={.type=SOCKET_TYPE_DGRAM};static const ModbusServerContext c={.socket=(Socket*)&sock};modbusServerAcceptConnection((ModbusServerContext*)&c);assert(c.socket==&sock && sock.type==SOCKET_TYPE_DGRAM);tests++;
 printf("ORIGINAL_ACCEPT calls=%lu whole_context_socket_frames=checked readonly=1\n",tests);return 0;
}
''')
v.write_json(w/'source-audit.json',{'original_native_bodies':audit,'excluded_abort_backends':[n for n,c in controls]});extra={pathlib.Path(__file__),test,run/'run-inputs.json',profile/'native-command.txt',profile/'config/net_config.h'}|set(units);before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
try:
 cmd=shlex.split((profile/'native-command.txt').read_text());cmd[0]='gcc';cmd.remove('-fsyntax-only');cmd=cmd[:-1]+['-O1','-g','-fno-inline','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-fno-omit-frame-pointer','-Werror=incompatible-pointer-types','-Werror=implicit-function-declaration']+[str(x) for x in units]+[str(test),'-Wl,--gc-sections','-o',str(w/'test')];v.command_run(cmd,w,'compile',120)
 rows=[]
 for label,argv in [('run',[str(w/'test')])]+[('backend-'+n,[str(w/'test'),str(i+1)]) for i,(n,_) in enumerate(controls)]+[('outside-'+str(i),[str(w/'test'),'outside',str(i)]) for i in range(1,2)]:
  v.write_json(w/(label+'.json'),argv);cp=subprocess.run(argv,capture_output=True,text=True,timeout=60);(w/(label+'.log')).write_text(cp.stdout+cp.stderr);ok=(cp.returncode==0 and 'ORIGINAL_ACCEPT' in cp.stdout and not cp.stderr) if label=='run' else cp.returncode==-6;rows.append({'case':label,'exit_code':cp.returncode,'expectation_met':ok});print(rows[-1],flush=True);assert ok
 v.write_json(w/'result.json',{'all_passed':True,'results':rows,'qualification':'Two original preprocessed-body-audited functions plus original complete clock/endian units in separate native units, ASan/UBSan O1 without inlining. Excluded lower backends abort with direct and path controls. Native fields initialized.'})
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
