"""Original exception formatter and MBAP helper: exact complete/rejected frames and wide enums."""
import argparse,pathlib,json,sys,shlex,subprocess
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();profile=run/'modbus__modbus_server_pdu.c';src=w/'test.c'
src.write_text(r'''
#include "modbus/modbus_server.h"
#include "modbus/modbus_server_pdu.h"
#include <assert.h>
#include <string.h>
#include <stdio.h>
#include <limits.h>
static unsigned long calls;
static void check(unsigned n,size_t position,uint32_t functionCode,uint32_t exceptionCode){
 ModbusClientConnection c,expected;memset(&c,0xA5,sizeof c);c.requestAduPos=position;c.requestAdu[0]=n/256;c.requestAdu[1]=n%256;c.requestAdu[2]=(n^0x5A5A)/256;c.requestAdu[3]=(n^0x5A5A)%256;c.requestAdu[6]=n*3;memcpy(&expected,&c,sizeof c);expected.responseAdu[7]=(uint8_t)(128|functionCode);expected.responseAdu[8]=(uint8_t)exceptionCode;
 if(position>=7){memcpy(expected.responseAdu,c.requestAdu,4);expected.responseAdu[4]=0;expected.responseAdu[5]=3;expected.responseAdu[6]=c.requestAdu[6];expected.responseAduLen=9;expected.responseAduPos=0;expected.state=MODBUS_CONNECTION_STATE_SEND;}
 error_t error=modbusServerFormatExceptionResp(&c,(ModbusFunctionCode)functionCode,(ModbusExceptionCode)exceptionCode);assert(error==(position>=7?NO_ERROR:ERROR_INVALID_LENGTH));assert(memcmp(&c,&expected,sizeof c)==0);calls++;
}
int main(void){
 _Static_assert(sizeof(ModbusFunctionCode)==4&&sizeof(ModbusExceptionCode)==4,"recorded enum width");
 const size_t positions[]={0,1,2,3,4,5,6,7,SIZE_MAX};const uint32_t high[]={0,0x10000U,0x80000000U,0xFFFF0000U};
 for(unsigned n=0;n<65536;n++){for(unsigned i=0;i<9;i++)check(n,positions[i],n,n>>8);for(unsigned i=0;i<4;i++)check(n,7,(n&255)|high[i],(n>>8)|high[i]);}
 assert(calls==851968);printf("ORIGINAL_EXCEPTION_FORMAT_CHECKS calls=%lu\n",calls);return 0;
}
''')
extra={pathlib.Path(__file__),src,run/'run-inputs.json',profile/'native-command.txt',profile/'config/net_config.h'};before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
try:
 cmd=shlex.split((profile/'native-command.txt').read_text());cmd[0]='gcc';cmd.remove('-fsyntax-only');cmd=cmd[:-1]+['-O1','-g','-fno-inline','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-fno-omit-frame-pointer','modbus/modbus_server_pdu.c','modbus/modbus_server_misc.c','modbus/modbus_debug.c',str(r.parent/'Common/cpu_endian.c'),str(src),'-Wl,--gc-sections','-o',str(w/'test')];v.command_run(cmd,w,'compile',120);command=[str(w/'test')];v.write_json(w/'run.json',command);cp=subprocess.run(command,capture_output=True,text=True,timeout=60);log=cp.stdout+cp.stderr;(w/'run.log').write_text(log);row={'exit_code':cp.returncode,'expectation_met':cp.returncode==0 and 'ORIGINAL_EXCEPTION_FORMAT_CHECKS calls=851968' in log};print(row,flush=True);v.write_json(w/'result.json',{'result':row,'original_target_helpers':True,'defined_calls':851968,'checks':'All256x256 PDU byte pairs and16-bit header patterns; positions0..7 andSIZE_MAX; four wide-enum patterns; exact complete context frame including two PDU writes before rejection.'});assert row['expectation_met']
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
