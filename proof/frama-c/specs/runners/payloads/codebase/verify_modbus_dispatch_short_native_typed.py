"""Original dispatcher/handlers: truncated headers, readonly/embedded owners and live dispatch controls."""
import argparse,pathlib,json,sys,shlex,re,subprocess
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();profile=run/'modbus__modbus_server_pdu.c';src=w/'test.c'
src.write_text(r'''
#include "modbus/modbus_server.h"
#include "modbus/modbus_server_pdu.h"
#include <assert.h>
#include <string.h>
#include <stdio.h>
static unsigned long tests,callbackCalls;
static const unsigned codes[]={1,2,3,4,5,6,15,16,22,23};
static const size_t sizes[]={sizeof(ModbusReadCoilsReq),sizeof(ModbusReadDiscreteInputsReq),sizeof(ModbusReadHoldingRegsReq),sizeof(ModbusReadInputRegsReq),sizeof(ModbusWriteSingleCoilReq),sizeof(ModbusWriteSingleRegReq),sizeof(ModbusWriteMultipleCoilsReq),sizeof(ModbusWriteMultipleRegsReq),sizeof(ModbusMaskWriteRegReq),sizeof(ModbusReadWriteMultipleRegsReq)};
static error_t capture(ModbusClientConnection *c,const uint8_t *request,size_t requestLen,uint8_t *response,size_t *responseLen){assert(request==c->requestAdu+7 && response==c->responseAdu+7 && requestLen==1 && *responseLen==0);callbackCalls++;return ERROR_INVALID_LENGTH;}
static void check(unsigned byte,unsigned code,size_t length,unsigned embedded,unsigned nullOwner){
 ModbusClientConnection local,expected;ModbusServerContext owner,before;memset(&owner,(unsigned char)byte,sizeof owner);owner.processPduCallback=NULL;ModbusClientConnection *c=embedded?&owner.connection[0]:&local;memset(c,(unsigned char)~byte,sizeof *c);c->context=nullOwner?NULL:&owner;c->requestAduLen=length;c->requestAdu[7]=(uint8_t)code;memcpy(&expected,c,sizeof expected);memcpy(&before,&owner,sizeof before);assert(modbusServerProcessRequest(c)==ERROR_INVALID_LENGTH);assert(!memcmp(c,&expected,sizeof expected));assert(!memcmp(&owner,&before,sizeof owner));tests++;
}
int main(void){
 for(unsigned byte=0;byte<256;byte++){
  for(size_t n=0;n<=7;n++)for(unsigned code=0;code<256;code++){check(byte,code,n,0,1);check(byte,code,n,1,0);}
  for(unsigned k=0;k<10;k++)for(size_t n=1;n<sizes[k];n++){check(byte,codes[k],7+n,0,0);check(byte,codes[k],7+n,1,0);}
 }
 static const ModbusServerContext roOwner={.processPduCallback=NULL};
 for(unsigned k=0;k<10;k++){const ModbusClientConnection ro={.context=(ModbusServerContext*)&roOwner,.requestAduLen=8,.requestAdu={[7]=(uint8_t)codes[k]}};assert(modbusServerProcessRequest((ModbusClientConnection*)&ro)==ERROR_INVALID_LENGTH);tests++;}
 static const ModbusClientConnection empty={.context=NULL,.requestAduLen=7};assert(modbusServerProcessRequest((ModbusClientConnection*)&empty)==ERROR_INVALID_LENGTH);tests++;
 /* An actual custom callback is dispatched for each wire function code. */
 for(unsigned code=0;code<256;code++){ModbusServerContext owner={0};ModbusClientConnection c={0},expected;owner.processPduCallback=capture;c.context=&owner;c.requestAduLen=8;c.requestAdu[7]=(uint8_t)code;memcpy(&expected,&c,sizeof c);assert(modbusServerProcessRequest(&c)==ERROR_INVALID_LENGTH);assert(!memcmp(&c,&expected,sizeof c));tests++;}
 assert(callbackCalls==256);
 /* Unknown codes generate actual exception responses outside the short-known contract. */
 unsigned exceptionControls=0;
 for(unsigned code=0;code<256;code++){unsigned known=0;for(unsigned k=0;k<10;k++)if(code==codes[k])known=1;if(known)continue;ModbusServerContext owner={0};ModbusClientConnection c={0};c.context=&owner;c.requestAduLen=8;c.requestAduPos=8;c.requestAdu[7]=(uint8_t)code;assert(modbusServerProcessRequest(&c)==NO_ERROR);assert(c.responseAdu[7]==(uint8_t)(code|128) && c.responseAdu[8]==1 && c.responseAduLen==9 && c.responseAduPos==0 && c.state==MODBUS_CONNECTION_STATE_SEND);exceptionControls++;tests++;}
 printf("ORIGINAL_DISPATCH_SHORT calls=%lu callback_controls=%lu exception_controls=%u\n",tests,callbackCalls,exceptionControls);return 0;
}
''')
extra={pathlib.Path(__file__),src,run/'run-inputs.json',profile/'native-command.txt',profile/'config/net_config.h'};before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
try:
 cmd=shlex.split((profile/'native-command.txt').read_text());cmd.remove('-fsyntax-only');cmd=cmd[:-1]+['-O1','-g','-fno-inline','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Werror=implicit-function-declaration','-fno-omit-frame-pointer','modbus/modbus_server_pdu.c','modbus/modbus_server_misc.c','modbus/modbus_debug.c',str(r.parent/'Common/cpu_endian.c'),str(r.parent/'Common/debug.c'),str(r.parent/'Common/os_port_none.c'),str(src),'-Wl,--gc-sections','-o',str(w/'test')];v.command_run(cmd,w,'compile',120);command=[str(w/'test')];v.write_json(w/'run.json',command);cp=subprocess.run(command,capture_output=True,text=True,timeout=60);(w/'run.log').write_text(cp.stdout+cp.stderr);row={'exit_code':cp.returncode,'expectation_met':cp.returncode==0 and 'ORIGINAL_DISPATCH_SHORT calls=' in cp.stdout and not cp.stderr,'qualification':'Original dispatcher, all ten handlers, getter, diagnostics and exception/MBAP bodies; complete connection/owner frames. Native buffers initialized; formal callers cover partial initialization.'};v.write_json(w/'result.json',row);print(row,flush=True);assert row['expectation_met']
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
