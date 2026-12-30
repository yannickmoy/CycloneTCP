"""Original idle task, polling and tick bodies with aborting excluded backends."""
import argparse,pathlib,json,sys,shlex,re,subprocess
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v;import inventory
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);a=p.parse_args();run=a.run.resolve();w=a.out.resolve();w.mkdir();profile=run/'modbus__modbus_server.c';test=w/'test.c';units=[];bodies={}
prefix='#define TRACE_LEVEL MODBUS_TRACE_LEVEL\n#include "core/net.h"\n#include "core/socket_misc.h"\n#include "modbus/modbus_server.h"\n#include "modbus/modbus_server_misc.h"\n#include "modbus/modbus_server_transport.h"\n#include "debug.h"\n'
selected=[('modbus/modbus_server.c','modbusServerTask'),('modbus/modbus_server_misc.c','modbusServerTick'),('core/socket.c','socketPoll')]
for src,name in selected:
 s=(r/src).read_text();f=next(x for x in inventory.definitions(s) if x['name']==name);unit=w/(name+'.c');unit.write_text(prefix+s[f['start']:f['end']]+'\n');units.append(unit);bodies[name]=(src,unit)
stubs=[]
for src,name in [('modbus/modbus_server_misc.c','modbusServerRegisterConnectionEvents'),('modbus/modbus_server_misc.c','modbusServerProcessConnectionEvents'),('modbus/modbus_server_transport.c','modbusServerAcceptConnection'),('modbus/modbus_server_transport.c','modbusServerCloseConnection'),('core/socket_misc.c','socketRegisterEvents'),('core/socket_misc.c','socketUnregisterEvents'),('core/socket_misc.c','socketGetEvents')]:
 s=(r/src).read_text();f=next(x for x in inventory.definitions(s) if x['name']==name);stubs.append(s[f['start']:f['body_start']-1].strip()+'{abort();}\n')
test.write_text(prefix+'#include <assert.h>\n#include <stdlib.h>\n#include <stdio.h>\n#include <stdint.h>\n#include <string.h>\n'+''.join(stubs)+r'''
extern volatile systime_t systemTicks;
_Static_assert(MODBUS_SERVER_TLS_SUPPORT==ENABLED && NET_RTOS_SUPPORT==DISABLED && TLS_TICKET_SUPPORT==DISABLED,"recorded profile");
static unsigned long cases;
static void cb(ModbusServerContext *c){abort();}
static void task(uint32_t x,int stop){
 ModbusServerContext c,want;memset(&c,(unsigned char)x,sizeof c);c.socket=NULL;c.tickCallback=NULL;c.stop=stop;c.event=x;c.running=0x1234;
 for(unsigned i=0;i<MODBUS_SERVER_MAX_CONNECTIONS;i++)c.connection[i].state=MODBUS_CONNECTION_STATE_CLOSED;
 systemTicks=x;memcpy(&want,&c,sizeof c);want.event=0;if(stop)want.running=0;modbusServerTask(&c);assert(!memcmp(&c,&want,sizeof c));assert(systemTicks==x);cases++;
 memcpy(&want,&c,sizeof c);modbusServerTick(&c);assert(!memcmp(&c,&want,sizeof c));assert(systemTicks==x);cases++;
}
static void poll(uint32_t x,unsigned mode){
 SocketEventDesc d[3],saved[3];OsEvent e=x;for(unsigned i=0;i<3;i++){d[i].socket=NULL;d[i].eventMask=x;d[i].eventFlags=~x;}
 memcpy(saved,d,sizeof d);OsEvent *p= mode==0?NULL:mode==1?&e:mode==2?&d[1].eventMask:&d[1].eventFlags;uint32_t old=p?*p:0;
 error_t z=socketPoll(d,3,p,x);assert(z==(old?ERROR_WAIT_CANCELED:ERROR_TIMEOUT));if(mode==2)saved[1].eventMask=0;if(mode==3)saved[1].eventFlags=0;
 assert(!memcmp(d,saved,sizeof d));assert(e==(mode==1?0:x));cases++;
}
int main(int argc,char **argv){
 if(argc==2){switch(atoi(argv[1])){case 0:modbusServerRegisterConnectionEvents(NULL,NULL);break;case 1:modbusServerProcessConnectionEvents(NULL);break;case 2:modbusServerAcceptConnection(NULL);break;case 3:modbusServerCloseConnection(NULL);break;case 4:socketRegisterEvents(NULL,NULL,0);break;case 5:socketUnregisterEvents(NULL);break;case 6:socketGetEvents(NULL);break;case 7:cb(NULL);break;}return 0;}
 if(argc==3){ModbusServerContext c={0};Socket s={0};SocketEventDesc d={.socket=&s};switch(atoi(argv[2])){case 0:c.connection[0].state=MODBUS_CONNECTION_STATE_RECEIVE;modbusServerTask(&c);break;case 1:c.socket=&s;modbusServerTask(&c);break;case 2:c.tickCallback=cb;modbusServerTask(&c);break;case 3:socketPoll(&d,1,NULL,0);break;}return 0;}
 for(uint32_t i=0;i<65536;i++){uint32_t x[]={i,0xffff0000U|i,0x80000000U|i,i<<16};for(unsigned j=0;j<4;j++){task(x[j],0);task(x[j],(int32_t)x[j]);for(unsigned k=0;k<4;k++)poll(x[j],k);}}
 static const SocketEventDesc ro[1]={{.socket=NULL,.eventMask=42,.eventFlags=17}};OsEvent e=UINT32_MAX;assert(socketPoll((SocketEventDesc*)ro,1,&e,0)==ERROR_WAIT_CANCELED && e==0);cases++;
 SocketEventDesc d;assert(socketPoll(&d,0,&e,0)==ERROR_INVALID_PARAMETER);cases++;assert(socketPoll(NULL,UINT32_MAX,&e,0)==ERROR_INVALID_PARAMETER);cases++;
 printf("ORIGINAL_IDLE_TASK_POLL calls=%lu whole_frames=checked readonly=1 event_aliases=2\n",cases);return 0;
}
''')
cmd=shlex.split((profile/'native-command.txt').read_text());an=list(cmd);an.remove('-fsyntax-only');an[1:1]=['-E','-P'];audit=[]
for name,(src,unit) in bodies.items():
 an[-1]=src;x=subprocess.check_output(an,text=True);an[-1]=str(unit);y=subprocess.check_output(an,text=True);f1=next(f for f in inventory.definitions(x) if f['name']==name);f2=next(f for f in inventory.definitions(y) if f['name']==name);assert v.verify.tokens(x[f1['start']:f1['end']])==v.verify.tokens(y[f2['start']:f2['end']]);audit.append(name)
v.write_json(w/'source-audit.json',{'original_bodies':audit,'original_complete_os_unit':str(r.parent/'Common/os_port_none.c')});units.append(r.parent/'Common/os_port_none.c');extra={pathlib.Path(__file__),test,run/'run-inputs.json',profile/'native-command.txt',profile/'config/net_config.h'}|set(units);before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
try:
 cmd[0]='gcc';cmd.remove('-fsyntax-only');cmd=cmd[:-1]+['-O1','-g','-fno-inline','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-fno-omit-frame-pointer','-Werror=incompatible-pointer-types','-Werror=implicit-function-declaration']+[str(x) for x in units]+[str(test),'-Wl,--gc-sections','-o',str(w/'test')];v.command_run(cmd,w,'compile',120);rows=[];cases=0
 for label,argv in [('run',[str(w/'test')])]+[('backend-'+str(i),[str(w/'test'),str(i)]) for i in range(8)]+[('outside-'+str(i),[str(w/'test'),'outside',str(i)]) for i in range(4)]:
  v.write_json(w/(label+'.json'),argv);cp=subprocess.run(argv,capture_output=True,text=True,timeout=60);(w/(label+'.log')).write_text(cp.stdout+cp.stderr)
  if label=='run':
   m=re.fullmatch(r'ORIGINAL_IDLE_TASK_POLL calls=(\d+) whole_frames=checked readonly=1 event_aliases=2\n',cp.stdout);ok=cp.returncode==0 and bool(m) and not cp.stderr;cases=int(m[1]) if m else 0
  else:ok=cp.returncode==-6
  row={'case':label,'exit_code':cp.returncode,'expectation_met':ok};rows.append(row);print(row,flush=True);assert ok
 v.write_json(w/'result.json',{'all_passed':True,'source_cases':cases,'results':rows,'qualification':'Original selected task, tick and poll bodies in separate units, original complete OS unit; excluded network/callback backends abort with direct/path controls. Fully initialized native object representations.'})
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
