"""Original write-response parsers: exact accepts, mismatches, wide quantities and readonly preservation."""
import argparse,pathlib,json,sys,shlex,subprocess
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();profile=run/'modbus__modbus_client_pdu.c';src=w/'test.c'
src.write_text(r'''
#include "modbus/modbus_client.h"
#include "modbus/modbus_client_pdu.h"
#include <assert.h>
#include <string.h>
#include <stdio.h>
#include <limits.h>
static unsigned long calls;
static error_t invoke(ModbusClientContext*c,uint16_t address,uint32_t parameter){
#if PROOF_KIND==0
 return modbusClientParseWriteSingleCoilResp(c,address,(bool_t)parameter);
#elif PROOF_KIND==1
 return modbusClientParseWriteSingleRegResp(c,address,(uint16_t)parameter);
#elif PROOF_KIND==2
 return modbusClientParseWriteMultipleCoilsResp(c,address,parameter);
#else
 return modbusClientParseWriteMultipleRegsResp(c,address,parameter);
#endif
}
static void check(const ModbusClientContext*c,uint16_t address,uint32_t parameter,error_t expected){unsigned char before[sizeof *c];memcpy(before,c,sizeof *c);assert(invoke((ModbusClientContext*)c,address,parameter)==expected);assert(memcmp(before,c,sizeof *c)==0);calls++;}
int main(void){
 const unsigned opcodes[]={5,6,15,16};const size_t lengths[]={12,13,SIZE_MAX};ModbusClientContext c;memset(&c,0,sizeof c);unsigned char *p=&c.responseAdu[7];
 for(unsigned n=0;n<65536;n++){
  uint32_t parameter=PROOF_KIND==0?(n%3==0?0U:n%3==1?UINT_MAX:2147483648U):n;
  uint16_t wireValue=PROOF_KIND==0?(parameter?0xFF00:0):n;
  for(unsigned k=0;k<3;k++){
   c.responseAduLen=lengths[k];p[0]=opcodes[PROOF_KIND];p[1]=n/256;p[2]=n%256;p[3]=wireValue/256;p[4]=wireValue%256;check(&c,n,parameter,NO_ERROR);
   p[0]^=0x80;check(&c,n,parameter,ERROR_INVALID_RESPONSE);p[0]^=0x80;
   p[2]^=1;check(&c,n,parameter,ERROR_INVALID_RESPONSE);p[2]^=1;
   p[4]^=1;check(&c,n,parameter,ERROR_INVALID_RESPONSE);p[4]^=1;
  }
  if(PROOF_KIND>=2){check(&c,n,65536,ERROR_INVALID_RESPONSE);check(&c,n,UINT_MAX,ERROR_INVALID_RESPONSE);}
  if(PROOF_KIND==0){p[3]=n/256;p[4]=n%256;check(&c,n,1,n==0xFF00?NO_ERROR:ERROR_INVALID_RESPONSE);}
 }
 for(size_t n=0;n<12;n++){const ModbusClientContext ro={.responseAduLen=n};check(&ro,0,0,ERROR_INVALID_LENGTH);check(&ro,65535,UINT_MAX,ERROR_INVALID_LENGTH);check(&ro,42,2147483648U,ERROR_INVALID_LENGTH);}
 unsigned long expected=786432UL+36UL+(PROOF_KIND>=2?131072UL:0)+(PROOF_KIND==0?65536UL:0);assert(calls==expected);printf("ORIGINAL_RESPONSE_CHECKS calls=%lu\n",calls);return 0;
}
''')
extra={pathlib.Path(__file__),src,run/'run-inputs.json',profile/'native-command.txt',profile/'config/net_config.h'};before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
try:
 rows=[]
 for i,kind in enumerate(['SingleCoil','SingleReg','MultipleCoils','MultipleRegs']):
  nd=w/kind;nd.mkdir();cmd=shlex.split((profile/'native-command.txt').read_text());cmd[0]='gcc';cmd.remove('-fsyntax-only');cmd=cmd[:-1]+['-O1','-g','-fno-inline','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-fno-omit-frame-pointer','-DPROOF_KIND='+str(i),'modbus/modbus_client_pdu.c','modbus/modbus_client_misc.c','modbus/modbus_debug.c',str(r.parent/'Common/cpu_endian.c'),str(src),'-Wl,--gc-sections','-o',str(nd/'test')];v.command_run(cmd,nd,'compile',120);command=[str(nd/'test')];v.write_json(nd/'run.json',command);cp=subprocess.run(command,capture_output=True,text=True,timeout=60);log=cp.stdout+cp.stderr;(nd/'run.log').write_text(log);row={'kind':kind,'exit_code':cp.returncode,'expectation_met':cp.returncode==0 and 'ORIGINAL_RESPONSE_CHECKS' in log};rows.append(row);print(row,flush=True)
 v.write_json(w/'result.json',{'results':rows,'original_target_helpers':True,'defined_calls':3473552,'checks':'All16-bit addresses and register/quantity values, three lengths, opcode/address/value mismatches, noncanonical signed bool values, full coil output-value sweep, wide quantities, readonly short objects and complete memory preservation.'});assert all(x['expectation_met'] for x in rows)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
