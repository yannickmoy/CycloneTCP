"""Original Mask Write response parser: full16-bit field sweeps and exact mismatches."""
import argparse,pathlib,json,sys,shlex,subprocess
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();profile=run/'modbus__modbus_client_pdu.c';src=w/'test.c'
src.write_text(r'''
#include "modbus/modbus_client.h"
#include "modbus/modbus_client_pdu.h"
#include <assert.h>
#include <string.h>
#include <stdio.h>
static unsigned long calls;
static void check(const ModbusClientContext*c,uint16_t address,uint16_t a,uint16_t o,error_t expected){unsigned char before[sizeof *c];memcpy(before,c,sizeof *c);assert(modbusClientParseMaskWriteRegResp((ModbusClientContext*)c,address,a,o)==expected);assert(memcmp(before,c,sizeof *c)==0);calls++;}
int main(void){
 ModbusClientContext c;memset(&c,0,sizeof c);unsigned char *p=&c.responseAdu[7];const size_t lengths[]={14,15,SIZE_MAX};
 for(unsigned n=0;n<65536;n++){uint16_t address=n,a=n^0x5A5A,o=65535-n;
  for(unsigned k=0;k<3;k++){
   c.responseAduLen=lengths[k];p[0]=22;p[1]=address/256;p[2]=address%256;p[3]=a/256;p[4]=a%256;p[5]=o/256;p[6]=o%256;check(&c,address,a,o,NO_ERROR);
   p[0]^=0x80;check(&c,address,a,o,ERROR_INVALID_RESPONSE);p[0]^=0x80;
   p[2]^=1;check(&c,address,a,o,ERROR_INVALID_RESPONSE);p[2]^=1;
   p[4]^=1;check(&c,address,a,o,ERROR_INVALID_RESPONSE);p[4]^=1;
   p[6]^=1;check(&c,address,a,o,ERROR_INVALID_RESPONSE);p[6]^=1;
  }
 }
 for(size_t n=0;n<14;n++){const ModbusClientContext ro={.responseAduLen=n};check(&ro,0,0,0,ERROR_INVALID_LENGTH);check(&ro,65535,65535,65535,ERROR_INVALID_LENGTH);check(&ro,42,0x1234,0xABCD,ERROR_INVALID_LENGTH);}
 assert(calls==983082);printf("ORIGINAL_MASK_RESPONSE_CHECKS calls=%lu\n",calls);return 0;
}
''')
extra={pathlib.Path(__file__),src,run/'run-inputs.json',profile/'native-command.txt',profile/'config/net_config.h'};before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
try:
 cmd=shlex.split((profile/'native-command.txt').read_text());cmd[0]='gcc';cmd.remove('-fsyntax-only');cmd=cmd[:-1]+['-O1','-g','-fno-inline','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-fno-omit-frame-pointer','modbus/modbus_client_pdu.c','modbus/modbus_client_misc.c','modbus/modbus_debug.c',str(r.parent/'Common/cpu_endian.c'),str(src),'-Wl,--gc-sections','-o',str(w/'test')];v.command_run(cmd,w,'compile',120);command=[str(w/'test')];v.write_json(w/'run.json',command);cp=subprocess.run(command,capture_output=True,text=True,timeout=60);log=cp.stdout+cp.stderr;(w/'run.log').write_text(log);row={'exit_code':cp.returncode,'expectation_met':cp.returncode==0 and 'ORIGINAL_MASK_RESPONSE_CHECKS calls=983082' in log};print(row,flush=True);v.write_json(w/'result.json',{'result':row,'original_target_helpers':True,'defined_calls':983082,'checks':'Each16-bit field covers its full range in correlated patterns; three lengths; separate opcode/address/AND/OR mismatches;42 readonly short calls; complete context preservation.'});assert row['expectation_met']
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
