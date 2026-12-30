"""Original register-response loops: exact conversions, frames, null zero-copy and metadata alias."""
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
#if PROOF_KIND==0
#define PROOF_TARGET modbusClientParseReadHoldingRegsResp
#define PROOF_OPCODE 3
#elif PROOF_KIND==1
#define PROOF_TARGET modbusClientParseReadInputRegsResp
#define PROOF_OPCODE 4
#else
#define PROOF_TARGET modbusClientParseReadWriteMultipleRegsResp
#define PROOF_OPCODE 23
#endif
static unsigned long calls;
static void rejectOrZero(ModbusClientContext*c,uint32_t q,error_t expected){unsigned char before[sizeof *c];memcpy(before,c,sizeof *c);assert(PROOF_TARGET(c,q,NULL)==expected);assert(memcmp(before,c,sizeof *c)==0);calls++;}
static void copyCase(ModbusClientContext*c,unsigned q,unsigned pattern){uint16_t out[127];unsigned char before[sizeof *c];for(unsigned i=0;i<127;i++)out[i]=0xCCDD;c->responseAduLen=9+q*2;c->responseAdu[7]=PROOF_OPCODE;c->responseAdu[8]=q*2;for(unsigned i=0;i<q;i++){uint16_t n=(uint16_t)(pattern+i);c->responseAdu[9+2*i]=n/256;c->responseAdu[10+2*i]=n%256;}memcpy(before,c,sizeof *c);assert(PROOF_TARGET(c,q,&out[1])==NO_ERROR);for(unsigned i=0;i<q;i++)assert(out[1+i]==(uint16_t)(pattern+i));assert(out[0]==0xCCDD);for(unsigned i=q+1;i<127;i++)assert(out[i]==0xCCDD);assert(memcmp(before,c,sizeof *c)==0);calls++;}
int main(void){
 ModbusClientContext c;memset(&c,0,sizeof c);const unsigned quantities[]={1,2,125};
 for(unsigned n=0;n<65536;n++){
  for(unsigned k=0;k<3;k++)copyCase(&c,quantities[k],n);
  c.responseAduLen=11;c.responseAdu[7]=0;rejectOrZero(&c,n,ERROR_INVALID_RESPONSE);
  c.responseAdu[7]=PROOF_OPCODE;c.responseAdu[8]=3;rejectOrZero(&c,n,ERROR_INVALID_LENGTH);
  c.responseAduLen=9;c.responseAdu[8]=0;rejectOrZero(&c,n,n==0?NO_ERROR:ERROR_INVALID_LENGTH);
  c.responseAduLen=11;c.responseAdu[8]=2;c.responseAdu[9]=n/256;c.responseAdu[10]=n%256;
  ModbusClientContext expected=c;expected.transactionId=n;assert(PROOF_TARGET(&c,1,&c.transactionId)==NO_ERROR);assert(memcmp(&c,&expected,sizeof c)==0);calls++;
 }
 for(unsigned n=0;n<9;n++){c.responseAduLen=n;rejectOrZero(&c,UINT_MAX,ERROR_INVALID_LENGTH);}
 const uint32_t edges[]={126,127,128,65535,65536,UINT_MAX-1,UINT_MAX};c.responseAduLen=9;c.responseAdu[7]=PROOF_OPCODE;c.responseAdu[8]=0;for(unsigned i=0;i<7;i++)rejectOrZero(&c,edges[i],ERROR_INVALID_LENGTH);
 assert(calls==458768);printf("ORIGINAL_REGISTER_RESPONSE_CHECKS calls=%lu\n",calls);return 0;
}
''')
extra={pathlib.Path(__file__),src,run/'run-inputs.json',profile/'native-command.txt',profile/'config/net_config.h'};before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
try:
 rows=[]
 for i,kind in enumerate(['ReadHoldingRegs','ReadInputRegs','ReadWriteMultipleRegs']):
  nd=w/kind;nd.mkdir();cmd=shlex.split((profile/'native-command.txt').read_text());cmd[0]='gcc';cmd.remove('-fsyntax-only');cmd=cmd[:-1]+['-O1','-g','-fno-inline','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-fno-omit-frame-pointer','-DPROOF_KIND='+str(i),'modbus/modbus_client_pdu.c','modbus/modbus_client_misc.c','modbus/modbus_debug.c',str(r.parent/'Common/cpu_endian.c'),str(src),'-Wl,--gc-sections','-o',str(nd/'test')];v.command_run(cmd,nd,'compile',120);command=[str(nd/'test')];v.write_json(nd/'run.json',command);cp=subprocess.run(command,capture_output=True,text=True,timeout=60);log=cp.stdout+cp.stderr;(nd/'run.log').write_text(log);row={'kind':kind,'exit_code':cp.returncode,'expectation_met':cp.returncode==0 and 'ORIGINAL_REGISTER_RESPONSE_CHECKS calls=458768' in log};rows.append(row);print(row,flush=True)
 v.write_json(w/'result.json',{'results':rows,'original_target_helpers':True,'defined_calls':1376304,'checks':'All16-bit patterns at quantities1,2,125; rejection and NULL zero-copy over0..65535; wide quantities; exact converted outputs/canaries; nonoverlapping compatible uint16 transactionId destination and full context frame.'});assert all(x['expectation_met'] for x in rows)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
