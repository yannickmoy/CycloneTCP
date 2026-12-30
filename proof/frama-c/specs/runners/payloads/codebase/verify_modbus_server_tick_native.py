"""Original periodic expiry and clock bodies, wrap sweeps and explicit callback/backend controls."""
import argparse,pathlib,json,sys,shlex,re,subprocess
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);a=p.parse_args();run=a.run.resolve();w=a.out.resolve();w.mkdir();profile=run/'modbus__modbus_server_misc.c';src=w/'test.c';src.write_text(r'''
#include "modbus/modbus_server.h"
#include "modbus/modbus_server_misc.h"
#include <assert.h>
#include <string.h>
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
extern volatile systime_t systemTicks;
_Static_assert(MODBUS_SERVER_TLS_SUPPORT==ENABLED && NET_RTOS_SUPPORT==DISABLED && MODBUS_SERVER_MAX_CONNECTIONS==2,"recorded profile");
void socketClose(Socket *s){(void)s;abort();}
void tlsFree(TlsContext *t){(void)t;abort();}
static unsigned callbacks,ticks;
static void tick_cb(ModbusServerContext *c){(void)c;ticks++;}
static void close_cb(ModbusClientConnection *c){(void)c;callbacks++;}
static void init(ModbusServerContext *c,uint32_t x,uint32_t timeout,uint32_t stamp){
 memset(c,0xA5,sizeof *c);c->timeout=timeout;c->tickCallback=NULL;c->closeCallback=NULL;
 for(unsigned j=0;j<2;j++){c->connection[j].state=(ModbusConnectionState)(j?x*65537U:2);c->connection[j].timestamp=j?~stamp:stamp;c->connection[j].context=c;c->connection[j].socket=NULL;c->connection[j].tlsContext=NULL;}
}
int main(int argc,char **argv){
 if(argc==2){ModbusServerContext c;Socket s;TlsContext t;init(&c,1,1,0);systemTicks=UINT32_MAX;switch(atoi(argv[1])){
 case 1:socketClose(NULL);return 0;
 case 2:tlsFree(NULL);return 0;
 case 3:systemTicks=1;c.connection[0].socket=&s;modbusServerTick(&c);return 0;
 case 4:systemTicks=1;c.connection[0].tlsContext=&t;modbusServerTick(&c);return 0;
 default:abort();}}
 unsigned long cases=0;
 for(uint32_t x=0;x<65536;x++){
  const uint32_t values[]={0,UINT32_MAX,0x80000000U,x*65537U};const uint32_t timeouts[]={0,1,UINT32_MAX,x*65537U};
  for(unsigned a=0;a<4;a++)for(unsigned b=0;b<4;b++)for(unsigned k=0;k<4;k++){
   ModbusServerContext c,want;init(&c,x,timeouts[b],values[k]);systemTicks=values[a];memcpy(&want,&c,sizeof c);
   for(unsigned j=0;j<2;j++){uint32_t delta=values[a]-(c.connection[j].timestamp+c.timeout);if(c.connection[j].state && c.timeout && delta<0x80000000U)want.connection[j].state=0;}
   modbusServerTick(&c);assert(!memcmp(&c,&want,sizeof c));assert(systemTicks==values[a]);cases++;
  }
 }
 static const ModbusServerContext closed={.tickCallback=NULL};systemTicks=UINT32_MAX;modbusServerTick((ModbusServerContext*)&closed);cases++;
 ModbusServerContext c;init(&c,1,0,0);c.tickCallback=tick_cb;modbusServerTick(&c);assert(ticks==1 && callbacks==0);init(&c,1,1,0);c.connection[1].timestamp=0;c.closeCallback=close_cb;c.tickCallback=tick_cb;systemTicks=1;modbusServerTick(&c);assert(callbacks==2 && ticks==2 && c.connection[0].state==0 && c.connection[1].state==0);
 printf("ORIGINAL_SERVER_TICK cases=%lu callback_controls=2 whole_context_and_clock_frames=checked readonly_paths=1\n",cases);return 0;
}
''')
extra={pathlib.Path(__file__),src,run/'run-inputs.json',profile/'native-command.txt',profile/'config/net_config.h'};before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
try:
 cmd=shlex.split((profile/'native-command.txt').read_text());cmd.remove('-fsyntax-only');cmd[-1]=str(src);cmd+=['modbus/modbus_server_misc.c','modbus/modbus_server_transport.c',str(r.parent/'Common/os_port_none.c'),'-O1','-g','-fno-inline','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Werror=implicit-function-declaration','-Wl,--gc-sections','-o',str(w/'test')];v.command_run(cmd,w,'compile',120);v.command_run([str(w/'test')],w,'run',120);log=(w/'run.log').read_text();n=int(re.search(r'cases=(\d+)',log)[1]);rows=[]
 for i in range(1,5):
  cmd=[str(w/'test'),str(i)];v.write_json(w/(str(i)+'-control.json'),cmd);cp=subprocess.run(cmd,capture_output=True,text=True,timeout=30);(w/(str(i)+'-control.log')).write_text(cp.stdout+cp.stderr);rows.append({'case':i,'exit_code':cp.returncode,'expected_abort':cp.returncode==-6});assert cp.returncode==-6
 v.write_json(w/'result.json',{'passed':True,'source_cases':n,'callback_controls':2,'backend_controls':rows,'qualification':'Original complete Modbus misc/transport/clock units, O1 no inlining ASan/UBSan. Resource-release backends abort with direct/path controls; actual tick, clock and close helper unchanged.'});print(log,flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
