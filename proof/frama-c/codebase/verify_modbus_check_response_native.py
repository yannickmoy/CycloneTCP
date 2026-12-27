"""Response checker: guard precedence, full wire fields, original exception parser and frames."""
import argparse,pathlib,json,sys,shlex,subprocess
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();profile=run/'modbus__modbus_client_misc.c';src=w/'test.c'
src.write_text(r'''
#include "modbus/modbus_client.h"
#include "modbus/modbus_client_misc.h"
#include <assert.h>
#include <string.h>
#include <stdio.h>
#include <limits.h>
_Static_assert(sizeof(ModbusHeader)==7 && sizeof(ModbusExceptionResp)==2,"recorded wire sizes");
static unsigned long tests;
static void be16(uint8_t *p,uint16_t n){p[0]=(uint8_t)(n>>8);p[1]=(uint8_t)n;}
static void check(size_t requestLen,size_t responseLen,uint16_t requestId,uint16_t responseId,uint8_t requestUnit,uint8_t responseUnit,uint8_t requestCode,uint8_t responseCode,uint8_t exception){
 ModbusClientContext c,expected;memset(&c,0xA5,sizeof c);c.requestAduLen=requestLen;c.responseAduLen=responseLen;be16(c.requestAdu,requestId);be16(c.responseAdu,responseId);c.requestAdu[6]=requestUnit;c.responseAdu[6]=responseUnit;c.requestAdu[7]=requestCode;c.responseAdu[7]=responseCode;c.responseAdu[8]=exception;memcpy(&expected,&c,sizeof c);error_t result;
 if(requestLen<8 || responseLen<8)result=ERROR_INVALID_LENGTH;
 else if(requestId!=responseId)result=ERROR_WRONG_IDENTIFIER;
 else if(requestUnit!=responseUnit || (requestCode&127)!=(responseCode&127))result=ERROR_UNEXPECTED_RESPONSE;
 else if(responseCode&128){if(responseLen<9)result=ERROR_INVALID_LENGTH;else{result=ERROR_EXCEPTION_RECEIVED;expected.exceptionCode=(ModbusExceptionCode)exception;}}
 else result=NO_ERROR;
 assert(modbusClientCheckResp(&c)==result);assert(!memcmp(&c,&expected,sizeof c));tests++;
}
int main(void){
 for(unsigned x=0;x<65536;x++){
  check(8,9,(uint16_t)x,(uint16_t)~x,(uint8_t)x,(uint8_t)~x,(uint8_t)(x>>8),(uint8_t)~x,(uint8_t)x);
  check(SIZE_MAX,SIZE_MAX,(uint16_t)x,(uint16_t)x,(uint8_t)x,(uint8_t)x,(uint8_t)(x>>8),(uint8_t)((x>>8)&127),(uint8_t)x);
  check(8,9,(uint16_t)x,(uint16_t)x,(uint8_t)x,(uint8_t)x,(uint8_t)x,(uint8_t)((x&127)|128),(uint8_t)(x>>8));
  check(SIZE_MAX,8,(uint16_t)x,(uint16_t)x,(uint8_t)x,(uint8_t)x,(uint8_t)x,(uint8_t)((x&127)|128),(uint8_t)(x>>8));
 }
 for(unsigned a=0;a<256;a++)for(unsigned z=0;z<256;z++){
  check(8,9,7,7,(uint8_t)a,(uint8_t)z,3,3,17);
  check(SIZE_MAX,8,7,7,(uint8_t)a,(uint8_t)z,3,0x83,17);
  check(8,8,7,7,19,19,(uint8_t)a,(uint8_t)z,(uint8_t)(a^z));
  check(9,9,7,7,19,19,(uint8_t)a,(uint8_t)z,(uint8_t)(a^z));
  check(SIZE_MAX,SIZE_MAX,7,7,19,19,(uint8_t)a,(uint8_t)z,(uint8_t)(a^z));
 }
 const size_t other[]={0,8,SIZE_MAX};
 for(size_t n=0;n<8;n++)for(unsigned j=0;j<3;j++){check(n,other[j],1,2,3,4,5,0x85,9);check(8+other[j]/2,n,1,2,3,4,5,0x85,9);}
 static const ModbusClientContext ro[]={
  {.requestAduLen=7},
  {.requestAduLen=SIZE_MAX,.responseAduLen=7},
  {.requestAduLen=8,.responseAduLen=8,.responseAdu={0,1}},
  {.requestAduLen=SIZE_MAX,.responseAduLen=SIZE_MAX,.requestAdu={0,0,0,0,0,0,7,0x83},.responseAdu={0,0,0,0,0,0,7,3}},
  {.requestAduLen=SIZE_MAX,.responseAduLen=8,.requestAdu={0,0,0,0,0,0,7,3},.responseAdu={0,0,0,0,0,0,7,0x83}}
 };
 const error_t want[]={ERROR_INVALID_LENGTH,ERROR_INVALID_LENGTH,ERROR_WRONG_IDENTIFIER,NO_ERROR,ERROR_INVALID_LENGTH};
 for(unsigned i=0;i<5;i++){assert(modbusClientCheckResp((ModbusClientContext*)&ro[i])==want[i]);tests++;}
 printf("ORIGINAL_CHECK_RESPONSE calls=%lu guard_order=checked readonly_paths=checked exception_frames=checked\n",tests);return 0;
}
''')
extra={pathlib.Path(__file__),src,run/'run-inputs.json',profile/'native-command.txt',profile/'config/net_config.h'};before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
try:
 cmd=shlex.split((profile/'native-command.txt').read_text());cmd[0]='gcc';cmd.remove('-fsyntax-only');cmd=cmd[:-1]+['-O1','-g','-fno-inline','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-fno-omit-frame-pointer','modbus/modbus_client_pdu.c','modbus/modbus_client_misc.c','modbus/modbus_debug.c',str(r.parent/'Common/cpu_endian.c'),str(r.parent/'Common/os_port_none.c'),str(src),'-Wl,--gc-sections','-o',str(w/'test')];v.command_run(cmd,w,'compile',120);command=[str(w/'test')];v.write_json(w/'run.json',command);cp=subprocess.run(command,capture_output=True,text=True,timeout=60);(w/'run.log').write_text(cp.stdout+cp.stderr);row={'exit_code':cp.returncode,'expectation_met':cp.returncode==0 and 'ORIGINAL_CHECK_RESPONSE calls=' in cp.stdout and not cp.stderr,'qualification':'Original response checker and exception parser; native full-field sweeps and whole context frames. Native buffers initialized; conditional formal callers cover partial initialization.'};v.write_json(w/'result.json',row);print(row,flush=True);assert row['expectation_met']
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
