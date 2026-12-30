"""Original Modbus wrapper execution with absent callbacks and observable callback dispatch."""
import argparse,pathlib,json,sys,shlex,re,subprocess
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();native=run/'modbus__modbus_server_misc.c/native-command.txt';src=w/'entry.c'
src.write_text(r'''#include "modbus/modbus_server.h"
#include "modbus/modbus_server_misc.h"
#include <assert.h>
#include <string.h>
#include <stdio.h>
#include <limits.h>
static unsigned calls,seenId;static ModbusClientConnection *seenConnection;static uint16_t seenAddress,seenValue;static bool_t seenState,seenCommit;static void *seenOutput;
static void record(unsigned id,ModbusClientConnection*c){calls++;seenId=id;seenConnection=c;}
static void lock(ModbusClientConnection*c){record(1,c);}
static void unlock(ModbusClientConnection*c){record(2,c);}
static error_t readCoil(ModbusClientConnection*c,uint16_t a,bool_t*s){record(3,c);seenAddress=a;seenOutput=s;return ERROR_FAILURE;}
static error_t readDiscrete(ModbusClientConnection*c,uint16_t a,bool_t*s){record(4,c);seenAddress=a;seenOutput=s;return ERROR_FAILURE;}
static error_t writeCoil(ModbusClientConnection*c,uint16_t a,bool_t s,bool_t commit){record(5,c);seenAddress=a;seenState=s;seenCommit=commit;return ERROR_FAILURE;}
static error_t readReg(ModbusClientConnection*c,uint16_t a,uint16_t*v){record(6,c);seenAddress=a;seenOutput=v;return ERROR_FAILURE;}
static error_t readHolding(ModbusClientConnection*c,uint16_t a,uint16_t*v){record(7,c);seenAddress=a;seenOutput=v;return ERROR_FAILURE;}
static error_t readInput(ModbusClientConnection*c,uint16_t a,uint16_t*v){record(8,c);seenAddress=a;seenOutput=v;return ERROR_FAILURE;}
static error_t writeReg(ModbusClientConnection*c,uint16_t a,uint16_t v,bool_t commit){record(9,c);seenAddress=a;seenValue=v;seenCommit=commit;return ERROR_FAILURE;}
static void check(unsigned before,unsigned id,ModbusClientConnection*c){assert(calls==before+1&&seenId==id&&seenConnection==c);}
int main(void){
 _Static_assert(MODBUS_SERVER_SUPPORT==ENABLED&&MODBUS_SERVER_TLS_SUPPORT==ENABLED,"feature profile");
 static const ModbusServerContext ro={0};static const ModbusClientConnection roConnection={.context=(ModbusServerContext*)&ro};static const bool_t roBool=17;static const uint16_t roWord=65535;const bool_t bools[]={0,1,-1,INT_MIN,INT_MAX};unsigned long long absent=0,dispatch=0;
 for(unsigned a=0;a<65536;a++)for(unsigned shape=0;shape<3;shape++)for(unsigned output=0;output<5;output++){
  struct {unsigned char before[16];ModbusServerContext c;ModbusClientConnection separate;unsigned char after[16];} x,expected;
  memset(&x,(unsigned char)a,sizeof x);x.c.lockCallback=NULL;x.c.unlockCallback=NULL;x.c.readCoilCallback=NULL;x.c.readDiscreteInputCallback=NULL;x.c.writeCoilCallback=NULL;x.c.readRegCallback=NULL;x.c.readHoldingRegCallback=NULL;x.c.readInputRegCallback=NULL;x.c.writeRegCallback=NULL;
  ModbusClientConnection *c=shape==0?&x.separate:shape==1?&x.c.connection[0]:(ModbusClientConnection*)&roConnection;if(shape<2)c->context=&x.c;bool_t state=bools[a%5];uint16_t value=(uint16_t)~a;
  bool_t *bp=output==0?NULL:output==1?&state:output==2?(bool_t*)&roBool:output==3?(bool_t*)(&roBool+1):&x.c.running;
  uint16_t *vp=output==0?NULL:output==1?&value:output==2?(uint16_t*)&roWord:output==3?(uint16_t*)(&roWord+1):&x.c.port;
  memcpy(&expected,&x,sizeof x);unsigned before=calls;modbusServerLock(c);modbusServerUnlock(c);
  assert(modbusServerReadCoil(c,(uint16_t)a,bp)==ERROR_INVALID_ADDRESS);assert(modbusServerReadDiscreteInput(c,(uint16_t)a,bp)==ERROR_INVALID_ADDRESS);
  assert(modbusServerWriteCoil(c,(uint16_t)a,state,bools[(a/5)%5])==ERROR_INVALID_ADDRESS);
  assert(modbusServerReadHoldingReg(c,(uint16_t)a,vp)==ERROR_INVALID_ADDRESS);assert(modbusServerReadInputReg(c,(uint16_t)a,vp)==ERROR_INVALID_ADDRESS);
  assert(modbusServerWriteReg(c,(uint16_t)a,value,bools[(a/5)%5])==ERROR_INVALID_ADDRESS);
  assert(calls==before&&memcmp(&x,&expected,sizeof x)==0&&state==bools[a%5]&&value==(uint16_t)~a);absent+=8;
 }
 for(unsigned a=0;a<65536;a++){
  ModbusServerContext c={0};ModbusClientConnection *cn=&c.connection[0];cn->context=&c;bool_t state=bools[a%5],commit=bools[(a/5)%5];uint16_t value=(uint16_t)~a;unsigned before;
  c.lockCallback=lock;before=calls;modbusServerLock(cn);check(before,1,cn);dispatch++;
  c.unlockCallback=unlock;before=calls;modbusServerUnlock(cn);check(before,2,cn);dispatch++;
  c.readCoilCallback=readCoil;before=calls;assert(modbusServerReadCoil(cn,a,&state)==ERROR_FAILURE);check(before,3,cn);assert(seenAddress==a&&seenOutput==&state);dispatch++;
  before=calls;assert(modbusServerReadDiscreteInput(cn,a,&state)==ERROR_FAILURE);check(before,3,cn);assert(seenAddress==a&&seenOutput==&state);dispatch++;
  c.readDiscreteInputCallback=readDiscrete;before=calls;assert(modbusServerReadDiscreteInput(cn,a,&state)==ERROR_FAILURE);check(before,4,cn);assert(seenAddress==a&&seenOutput==&state);dispatch++;
  c.readCoilCallback=NULL;before=calls;assert(modbusServerReadDiscreteInput(cn,a,&state)==ERROR_FAILURE);check(before,4,cn);assert(seenAddress==a&&seenOutput==&state);dispatch++;
  c.writeCoilCallback=writeCoil;before=calls;assert(modbusServerWriteCoil(cn,a,state,commit)==ERROR_FAILURE);check(before,5,cn);assert(seenAddress==a&&seenState==state&&seenCommit==commit);dispatch++;
  c.readRegCallback=readReg;before=calls;assert(modbusServerReadHoldingReg(cn,a,&value)==ERROR_FAILURE);check(before,6,cn);assert(seenAddress==a&&seenOutput==&value);dispatch++;
  before=calls;assert(modbusServerReadInputReg(cn,a,&value)==ERROR_FAILURE);check(before,6,cn);assert(seenAddress==a&&seenOutput==&value);dispatch++;
  c.readHoldingRegCallback=readHolding;c.readInputRegCallback=readInput;before=calls;assert(modbusServerReadHoldingReg(cn,a,&value)==ERROR_FAILURE);check(before,7,cn);assert(seenAddress==a&&seenOutput==&value);dispatch++;
  before=calls;assert(modbusServerReadInputReg(cn,a,&value)==ERROR_FAILURE);check(before,8,cn);assert(seenAddress==a&&seenOutput==&value);dispatch++;
  c.readRegCallback=NULL;before=calls;assert(modbusServerReadHoldingReg(cn,a,&value)==ERROR_FAILURE);check(before,7,cn);assert(seenAddress==a&&seenOutput==&value);dispatch++;
  before=calls;assert(modbusServerReadInputReg(cn,a,&value)==ERROR_FAILURE);check(before,8,cn);assert(seenAddress==a&&seenOutput==&value);dispatch++;
  c.writeRegCallback=writeReg;before=calls;assert(modbusServerWriteReg(cn,a,value,commit)==ERROR_FAILURE);check(before,9,cn);assert(seenAddress==a&&seenValue==value&&seenCommit==commit);dispatch++;
 }
 printf("absent=%llu dispatch=%llu\n",absent,dispatch);assert(absent==7864320&&dispatch==917504);return 0;}
''')
extra={pathlib.Path(__file__),native,src,run/'run-inputs.json',run/'modbus__modbus_server_misc.c/config/net_config.h'};before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
try:
 cmd=shlex.split(native.read_text());cmd.remove('-fsyntax-only');cmd[-1]=str(src);cmd+=['modbus/modbus_server_misc.c','-O1','-fno-inline','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Werror=implicit-function-declaration','-Wl,--gc-sections','-o',str(w/'native')];v.command_run(cmd,w,'compile',timeout=120);v.command_run([str(w/'native')],w,'run',timeout=180);log=(w/'run.log').read_text();m=re.search(r'absent=(\d+) dispatch=(\d+)',log);assert m;v.write_json(w/'result.json',{'all_passed':True,'absent_calls':int(m[1]),'dispatch_control_calls':int(m[2]),'instrumentation':'Original production wrapper bodies; no helper replacements or network. Supplied callbacks record invocation and arguments and return ERROR_FAILURE. O1/no-inline ASan/UBSan.'});print(log,flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
