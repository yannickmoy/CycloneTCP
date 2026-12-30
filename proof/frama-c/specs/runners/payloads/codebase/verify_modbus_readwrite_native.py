"""Original safe paths and explicitly guarded failed reads for Modbus read/write multiple."""
import argparse,pathlib,json,sys,shlex,subprocess
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v;import inventory
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();profile=run/'modbus__modbus_server_pdu.c';src=w/'test.c';fn='modbusServerProcessReadWriteMultipleRegsReq';original=r/'modbus/modbus_server_pdu.c';s=original.read_text();f=next(x for x in inventory.definitions(s) if x['name']==fn);body=s[f['body_start']:f['end']];mark='      //Convert the value to network byte order';assert body.count(mark)==1;body=body.replace(mark,'      proofCheckRead(error);\n'+mark);s=s[:f['body_start']]+body+s[f['end']:];guarded=w/'guarded-pdu.c';guarded.write_text('#include "modbus/modbus_server.h"\nextern void proofCheckRead(error_t);\n'+s)
src.write_text(r'''
#include "modbus/modbus_server.h"
#include "modbus/modbus_server_pdu.h"
#include <assert.h>
#include <string.h>
#include <stdio.h>
#include <stdlib.h>
static unsigned writes,reads;static int selected;
void proofCheckRead(error_t error){assert(writes==2);if(error){fputs("READ_ERROR_AFTER_TWO_WRITES_BEFORE_VALUE_USE\n",stderr);abort();}}
static error_t writeValue(ModbusClientConnection*c,uint16_t a,uint16_t value,bool_t commit){(void)c;assert(a==17&&value==0x1234);assert(commit==(writes?TRUE:FALSE));writes++;return selected==7?ERROR_INVALID_ADDRESS:NO_ERROR;}
static error_t success(ModbusClientConnection*c,uint16_t a,uint16_t *value){(void)c;assert(a==42);reads++;*value=0x1234;return NO_ERROR;}
static error_t failure(ModbusClientConnection*c,uint16_t a,uint16_t *value){(void)c;assert(a==42);(void)value;reads++;return ERROR_INVALID_ADDRESS;}
int main(int argc,char **argv){
 assert(argc==2);selected=atoi(argv[1]);if(selected==5){writes=2;proofCheckRead(ERROR_INVALID_ADDRESS);}
 ModbusServerContext context;ModbusClientConnection conn;memset(&context,0,sizeof context);memset(&conn,0,sizeof conn);conn.context=&context;conn.requestAduPos=7;context.writeRegCallback=writeValue;
 unsigned char raw[12]={0};ModbusReadWriteMultipleRegsReq *request=(ModbusReadWriteMultipleRegsReq*)raw;
 request->functionCode=23;request->readStartingAddr=HTONS(42);request->quantityToRead=HTONS(1);request->writeStartingAddr=HTONS(17);request->quantityToWrite=HTONS(1);request->writeByteCount=2;request->writeRegValue[0]=HTONS(0x1234);
 if(selected==1||selected==7)context.readHoldingRegCallback=success;if(selected==2)context.readRegCallback=success;if(selected==3)context.readHoldingRegCallback=failure;if(selected==4)context.readRegCallback=failure;
 if(selected==6){static const ModbusClientConnection ro={0};static const ModbusReadWriteMultipleRegsReq rq={0};for(size_t n=0;n<sizeof(rq);n++){assert(modbusServerProcessReadWriteMultipleRegsReq(NULL,NULL,n)==ERROR_INVALID_LENGTH);assert(modbusServerProcessReadWriteMultipleRegsReq((ModbusClientConnection*)&ro,&rq,n)==ERROR_INVALID_LENGTH);assert(modbusServerProcessReadWriteMultipleRegsReq((ModbusClientConnection*)(&ro+1),&rq+1,n)==ERROR_INVALID_LENGTH);}assert(writes==0&&reads==0);puts("SHORT_REJECTION_OK calls=30");return 0;}
 error_t error=modbusServerProcessReadWriteMultipleRegsReq(&conn,request,sizeof raw);
 if(selected==7){assert(error==ERROR_INVALID_ADDRESS&&writes==1&&reads==0);puts("WRITE_FAILURE_OK");return 0;}
 if(selected==1||selected==2){assert(error==NO_ERROR&&writes==2&&reads==1);assert(conn.responseAduLen==11&&conn.responseAdu[7]==23&&conn.responseAdu[8]==2&&conn.responseAdu[9]==0x12&&conn.responseAdu[10]==0x34);puts("SUCCESS_INITIALIZED");return 0;}
 fprintf(stderr,"Unexpected diagnostic return: %d\n",error);return 9;
}
''')
extra={pathlib.Path(__file__),src,guarded,run/'run-inputs.json',profile/'native-command.txt',profile/'config/net_config.h'};before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
try:
 rows=[]
 for kind in ['original','guarded']:
  nd=w/kind;nd.mkdir();cmd=shlex.split((profile/'native-command.txt').read_text());cmd[0]='gcc';cmd.remove('-fsyntax-only');cmd=cmd[:-1]+['-O1','-g','-fno-inline','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-fno-omit-frame-pointer',str(original if kind=='original' else guarded),'modbus/modbus_server_misc.c','modbus/modbus_debug.c',str(r.parent/'Common/cpu_endian.c'),str(src),'-Wl,--gc-sections','-o',str(nd/'test')];v.command_run(cmd,nd,'compile',120)
  for mode in ([1,2,6,7] if kind=='original' else range(8)):
   command=[str(nd/'test'),str(mode)];v.write_json(nd/('run-'+str(mode)+'.json'),command);cp=subprocess.run(command,capture_output=True,text=True,timeout=30);log=cp.stdout+cp.stderr;(nd/('run-'+str(mode)+'.log')).write_text(log);expected_abort=mode in [0,3,4,5];ok=(cp.returncode==-6 and 'READ_ERROR_AFTER_TWO_WRITES_BEFORE_VALUE_USE' in log) if expected_abort else (cp.returncode==0 and any(x in log for x in ['SUCCESS_INITIALIZED','SHORT_REJECTION_OK calls=30','WRITE_FAILURE_OK']));row={'kind':kind,'mode':mode,'exit_code':cp.returncode,'expectation_met':ok};rows.append(row);print(row,flush=True)
 v.write_json(w/'result.json',{'results':rows,'instrumentation':'Original safe paths; guarded copy adds exactly one proofCheckRead(error) before conversion in the target. Original helpers. Guard verifies both write phases ran and aborts before any uninitialized read. Mode5 directly tests guard. GCC ASan/UBSan do not detect uninitialized reads.'});assert all(x['expectation_met'] for x in rows)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
