"""MemorySanitizer diagnostics for original Modbus register-read handlers."""
import argparse,pathlib,json,sys,shlex,subprocess,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();profile=run/'modbus__modbus_server_pdu.c';src=w/'test.c';src.write_text(r'''
#include "modbus/modbus_server.h"
#include "modbus/modbus_server_pdu.h"
#include <assert.h>
#include <string.h>
#include <stdio.h>
static error_t success(ModbusClientConnection*c,uint16_t a,uint16_t *value){(void)c;(void)a;*value=0x1234;return NO_ERROR;}
static error_t failure(ModbusClientConnection*c,uint16_t a,uint16_t *value){(void)c;(void)a;(void)value;return ERROR_INVALID_ADDRESS;}
int main(int argc,char **argv){
 assert(argc==2);int mode=argv[1][0]-'0';ModbusServerContext context;ModbusClientConnection conn;memset(&context,0,sizeof context);memset(&conn,0,sizeof conn);conn.context=&context;conn.requestAduPos=7;
#if PROOF_HOLDING
 ModbusReadHoldingRegsReq request={.functionCode=MODBUS_FUNCTION_READ_HOLDING_REGS,.startingAddr=0,.quantityOfRegs=HTONS(1)};
 if(mode==1)context.readHoldingRegCallback=success;if(mode==3)context.readHoldingRegCallback=failure;
#else
 ModbusReadInputRegsReq request={.functionCode=MODBUS_FUNCTION_READ_INPUT_REGS,.startingAddr=0,.quantityOfRegs=HTONS(1)};
 if(mode==1)context.readInputRegCallback=success;if(mode==3)context.readInputRegCallback=failure;
#endif
 if(mode==2)context.readRegCallback=success;if(mode==4)context.readRegCallback=failure;
 if(mode==6){static const ModbusClientConnection ro={0};for(size_t n=0;n<sizeof(request);n++){assert(PROOF_TARGET(NULL,NULL,n)==ERROR_INVALID_LENGTH);assert(PROOF_TARGET((ModbusClientConnection*)&ro,&request,n)==ERROR_INVALID_LENGTH);assert(PROOF_TARGET((ModbusClientConnection*)(&ro+1),&request+1,n)==ERROR_INVALID_LENGTH);}puts("SHORT_REJECTION_OK calls=15");return 0;}
 error_t error=PROOF_TARGET(&conn,&request,sizeof request);
 if(mode==1||mode==2){assert(error==NO_ERROR);assert(conn.responseAduLen==11&&conn.responseAdu[7]==request.functionCode&&conn.responseAdu[8]==2&&conn.responseAdu[9]==0x12&&conn.responseAdu[10]==0x34);puts("SUCCESS_INITIALIZED");return 0;}
 fprintf(stderr,"Unexpected diagnostic return: %d\n",error);return 9;
}
''')
extra={pathlib.Path(__file__),src,run/'run-inputs.json',profile/'native-command.txt',profile/'config/net_config.h'};before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
try:
 rows=[]
 for kind in ['Holding','Input']:
  nd=w/kind;nd.mkdir();cmd=shlex.split((profile/'native-command.txt').read_text());cmd[0]='gcc';cmd.remove('-fsyntax-only');cmd=cmd[:-1]+['-O1','-g','-fno-inline','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-fno-omit-frame-pointer','-DPROOF_HOLDING='+str(int(kind=='Holding')),'-DPROOF_TARGET=modbusServerProcessRead'+kind+'RegsReq','modbus/modbus_server_pdu.c','modbus/modbus_server_misc.c','modbus/modbus_debug.c',str(r.parent/'Common/cpu_endian.c'),str(src),'-Wl,--gc-sections','-o',str(nd/'test')]
  try:v.command_run(cmd,nd,'compile',120)
  except (RuntimeError,subprocess.TimeoutExpired) as e:rows.append({'kind':kind,'compile_error':str(e)});continue
  for mode in [1,2,6]:
   command=[str(nd/'test'),str(mode)];v.write_json(nd/('run-'+str(mode)+'.json'),command);cp=subprocess.run(command,capture_output=True,text=True,timeout=30);log=cp.stdout+cp.stderr;(nd/('run-'+str(mode)+'.log')).write_text(log);row={'kind':kind,'mode':mode,'exit_code':cp.returncode,'uninitialized_report':'use-of-uninitialized-value' in log,'success_marker':('SUCCESS_INITIALIZED' in log or 'SHORT_REJECTION_OK calls=15' in log)};row['expectation_met']=(cp.returncode==0 and row['success_marker']) if mode in [1,2,6] else (cp.returncode==86 and row['uninitialized_report']);rows.append(row);print(row,flush=True)
 v.write_json(w/'result.json',{'results':rows,'original_handlers_helpers_and_callback_controls':True,'instrumentation':'GCC ASan/UBSan, original handlers/helpers, primary/fallback success callbacks and fifteen short-packet calls per handler with null, read-only and one-past arguments. No failure callback is executed in this binary run.'})
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
