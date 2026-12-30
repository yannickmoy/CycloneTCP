"""MemorySanitizer diagnostics for original Modbus register-read handlers."""
import argparse,pathlib,json,sys,shlex,subprocess,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();profile=run/'modbus__modbus_server_pdu.c';src=w/'test.c';guarded=w/'guarded-pdu.c';s=(r/'modbus/modbus_server_pdu.c').read_text();import inventory
for kind in ['Holding','Input']:
 fn='modbusServerProcessRead'+kind+'RegsReq';ff=next(x for x in inventory.definitions(s) if x['name']==fn);body=s[ff['body_start']:ff['end']];mark='      //Convert the value to network byte order';assert body.count(mark)==1;body=body.replace(mark,'      proofCheckRead(error);\n'+mark);s=s[:ff['body_start']]+body+s[ff['end']:]
guarded.write_text('#include \"modbus/modbus_server.h\"\nextern void proofCheckRead(error_t error);\n'+s);src.write_text(r'''
#include "modbus/modbus_server.h"
#include "modbus/modbus_server_pdu.h"
#include <assert.h>
#include <string.h>
#include <stdio.h>
#include <stdlib.h>
void proofCheckRead(error_t error){if(error){fputs("READ_ERROR_BEFORE_VALUE_USE\n",stderr);abort();}}
static error_t success(ModbusClientConnection*c,uint16_t a,uint16_t *value){(void)c;(void)a;*value=0x1234;return NO_ERROR;}
static error_t failure(ModbusClientConnection*c,uint16_t a,uint16_t *value){(void)c;(void)a;(void)value;return ERROR_INVALID_ADDRESS;}
int main(int argc,char **argv){
 assert(argc==2);int mode=argv[1][0]-'0';if(mode==5)proofCheckRead(ERROR_INVALID_ADDRESS);ModbusServerContext context;ModbusClientConnection conn;memset(&context,0,sizeof context);memset(&conn,0,sizeof conn);conn.context=&context;conn.requestAduPos=7;
#if PROOF_HOLDING
 ModbusReadHoldingRegsReq request={.functionCode=MODBUS_FUNCTION_READ_HOLDING_REGS,.startingAddr=0,.quantityOfRegs=HTONS(1)};
 if(mode==1)context.readHoldingRegCallback=success;if(mode==3)context.readHoldingRegCallback=failure;
#else
 ModbusReadInputRegsReq request={.functionCode=MODBUS_FUNCTION_READ_INPUT_REGS,.startingAddr=0,.quantityOfRegs=HTONS(1)};
 if(mode==1)context.readInputRegCallback=success;if(mode==3)context.readInputRegCallback=failure;
#endif
 if(mode==2)context.readRegCallback=success;if(mode==4)context.readRegCallback=failure;
 error_t error=PROOF_TARGET(&conn,&request,sizeof request);
 if(mode==1||mode==2){assert(error==NO_ERROR);assert(conn.responseAduLen==11&&conn.responseAdu[7]==request.functionCode&&conn.responseAdu[8]==2&&conn.responseAdu[9]==0x12&&conn.responseAdu[10]==0x34);puts("SUCCESS_INITIALIZED");return 0;}
 fprintf(stderr,"Unexpected diagnostic return: %d\n",error);return 9;
}
''')
extra={pathlib.Path(__file__),src,guarded,run/'run-inputs.json',profile/'native-command.txt',profile/'config/net_config.h'};before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
try:
 rows=[]
 for kind in ['Holding','Input']:
  nd=w/kind;nd.mkdir();cmd=shlex.split((profile/'native-command.txt').read_text());cmd[0]='gcc';cmd.remove('-fsyntax-only');cmd=cmd[:-1]+['-O1','-g','-fno-inline','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-fno-omit-frame-pointer','-DPROOF_HOLDING='+str(int(kind=='Holding')),'-DPROOF_TARGET=modbusServerProcessRead'+kind+'RegsReq',str(guarded),'modbus/modbus_server_misc.c','modbus/modbus_debug.c',str(r.parent/'Common/cpu_endian.c'),str(src),'-Wl,--gc-sections','-o',str(nd/'test')]
  try:v.command_run(cmd,nd,'compile',120)
  except (RuntimeError,subprocess.TimeoutExpired) as e:rows.append({'kind':kind,'compile_error':str(e)});continue
  for mode in range(6):
   command=[str(nd/'test'),str(mode)];v.write_json(nd/('run-'+str(mode)+'.json'),command);cp=subprocess.run(command,capture_output=True,text=True,timeout=30);log=cp.stdout+cp.stderr;(nd/('run-'+str(mode)+'.log')).write_text(log);row={'kind':kind,'mode':mode,'exit_code':cp.returncode,'guard_marker':'READ_ERROR_BEFORE_VALUE_USE' in log,'success_marker':'SUCCESS_INITIALIZED' in log};row['expectation_met']=(cp.returncode==0 and row['success_marker']) if mode in [1,2] else (cp.returncode==-6 and row['guard_marker']);rows.append(row);print(row,flush=True)
 v.write_json(w/'result.json',{'results':rows,'guarded_handlers_original_helpers_and_callback_controls':True,'instrumentation':'GCC ASan/UBSan with one explicit proofCheckRead(error) guard after each selected read helper call and before conversion; aborts before the uninitialized read. Original helpers and success/error callback controls; mode5 directly tests the guard.'})
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
