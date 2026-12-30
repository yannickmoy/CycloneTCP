"""Original Mask Write Register failed-read paths and write-callback exclusion controls."""
import argparse,pathlib,json,sys,shlex,subprocess
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();profile=run/'modbus__modbus_server_pdu.c';src=w/'test.c'
src.write_text(r'''
#include "modbus/modbus_server.h"
#include "modbus/modbus_server_pdu.h"
#include <assert.h>
#include <string.h>
#include <stdio.h>
#include <stdlib.h>
static unsigned reads;
static error_t writeGuard(ModbusClientConnection*c,uint16_t a,uint16_t value,bool_t commit){(void)c;(void)a;(void)value;assert(commit==TRUE);fputs("WRITE_CALLBACK_REACHED\n",stderr);abort();}
static error_t failRead(ModbusClientConnection*c,uint16_t a,uint16_t *value){(void)c;(void)a;(void)value;reads++;return ERROR_INVALID_ADDRESS;}
static error_t goodRead(ModbusClientConnection*c,uint16_t a,uint16_t *value){(void)c;(void)a;reads++;*value=0x5A5A;return NO_ERROR;}
int main(int argc,char **argv){
 assert(argc==2);int mode=atoi(argv[1]);if(mode==5)writeGuard(NULL,0,0,TRUE);
 static const ModbusServerContext roOwner={.writeRegCallback=writeGuard};static const ModbusClientConnection roConnection={.context=(ModbusServerContext*)&roOwner};
 ModbusServerContext context=roOwner;ModbusClientConnection connection={0};connection.context=&context;
 if(mode==1)context.readHoldingRegCallback=failRead;if(mode==2)context.readRegCallback=failRead;if(mode==3)context.readHoldingRegCallback=goodRead;if(mode==4)context.readRegCallback=goodRead;
 ModbusClientConnection *c=mode==0?(ModbusClientConnection*)&roConnection:&connection;
 ModbusClientConnection saved=*c;ModbusServerContext savedOwner=*c->context;
 const size_t lengths[]={7,8,255,65535,SIZE_MAX-1,SIZE_MAX};unsigned long calls=0;
 for(unsigned n=0;n<65536;n++){
  const ModbusMaskWriteRegReq request={.functionCode=22,.referenceAddr=HTONS(n),.andMask=HTONS(n^0xA55A),.orMask=HTONS(65535-n)};unsigned char original[sizeof request];memcpy(original,&request,sizeof request);
  for(unsigned k=0;k<(mode==0?6:1);k++){
   assert(modbusServerProcessMaskWriteRegReq(c,&request,lengths[k])==ERROR_INVALID_ADDRESS);calls++;
   assert(memcmp(c,&saved,sizeof saved)==0&&memcmp(c->context,&savedOwner,sizeof savedOwner)==0&&memcmp(&request,original,sizeof request)==0);
  }
 }
 if(mode==0){static const ModbusMaskWriteRegReq ro={0};for(size_t n=0;n<7;n++){assert(modbusServerProcessMaskWriteRegReq(NULL,NULL,n)==ERROR_INVALID_LENGTH);assert(modbusServerProcessMaskWriteRegReq((ModbusClientConnection*)&roConnection,&ro,n)==ERROR_INVALID_LENGTH);assert(modbusServerProcessMaskWriteRegReq((ModbusClientConnection*)(&roConnection+1),&ro+1,n)==ERROR_INVALID_LENGTH);calls+=3;}assert(reads==0);assert(calls==393237);}
 else {assert(reads==65536&&calls==65536);}
 printf("FAILED_READ_PRESERVES_MEMORY calls=%lu\n",calls);return 0;
}
''')
extra={pathlib.Path(__file__),src,run/'run-inputs.json',profile/'native-command.txt',profile/'config/net_config.h'};before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
try:
 cmd=shlex.split((profile/'native-command.txt').read_text());cmd[0]='gcc';cmd.remove('-fsyntax-only');cmd=cmd[:-1]+['-O1','-g','-fno-inline','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-fno-omit-frame-pointer','modbus/modbus_server_pdu.c','modbus/modbus_server_misc.c','modbus/modbus_debug.c',str(r.parent/'Common/cpu_endian.c'),str(src),'-Wl,--gc-sections','-o',str(w/'test')];v.command_run(cmd,w,'compile',120);rows=[]
 for mode in range(6):
  command=[str(w/'test'),str(mode)];v.write_json(w/('run-'+str(mode)+'.json'),command);cp=subprocess.run(command,capture_output=True,text=True,timeout=60);log=cp.stdout+cp.stderr;(w/('run-'+str(mode)+'.log')).write_text(log);ok=(cp.returncode==-6 and 'WRITE_CALLBACK_REACHED' in log) if mode in [3,4,5] else (cp.returncode==0 and 'FAILED_READ_PRESERVES_MEMORY' in log);row={'mode':mode,'exit_code':cp.returncode,'expectation_met':ok};rows.append(row);print(row,flush=True)
 v.write_json(w/'result.json',{'results':rows,'original_target_helpers':True,'defined_calls':524309,'controls':'Registered test write callback aborts if reached; absent or failing reads never reach it. Successful primary/fallback read controls and a direct guard call abort. Original target/helper source bodies unchanged.'});assert all(x['expectation_met'] for x in rows)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
