"""Original bit-response parsers: copying, rejection, metadata aliases and uint32 wrap controls."""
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
#if PROOF_COILS
#define PROOF_TARGET modbusClientParseReadCoilsResp
#define PROOF_OPCODE 1
#else
#define PROOF_TARGET modbusClientParseReadDiscreteInputsResp
#define PROOF_OPCODE 2
#endif
static unsigned long calls;
static void rejected(ModbusClientContext*c,uint32_t q,error_t expected){unsigned char before[sizeof *c];memcpy(before,c,sizeof *c);assert(PROOF_TARGET(c,q,NULL)==expected);assert(memcmp(before,c,sizeof *c)==0);calls++;}
static void copyCase(ModbusClientContext*c,uint32_t q,unsigned n,unsigned pattern){unsigned char output[253],before[sizeof *c];memset(output,0xCC,sizeof output);c->responseAduLen=9+n;c->responseAdu[7]=PROOF_OPCODE;c->responseAdu[8]=n;for(unsigned i=0;i<n;i++)c->responseAdu[9+i]=(unsigned char)(pattern+i);memcpy(before,c,sizeof *c);assert(PROOF_TARGET(c,q,&output[1])==NO_ERROR);for(unsigned i=0;i<n;i++)assert(output[1+i]==(unsigned char)(pattern+i));assert(output[0]==0xCC);for(unsigned i=1+n;i<253;i++)assert(output[i]==0xCC);assert(memcmp(before,c,sizeof *c)==0);calls++;}
int main(void){
 ModbusClientContext c;memset(&c,0,sizeof c);
 for(unsigned k=0;k<65545;k++){
  uint32_t q=k<65536?k:UINT_MAX-(65544-k);unsigned n=(unsigned)(((uint64_t)q+7)%4294967296ULL/8);
  c.responseAduLen=9;c.responseAdu[7]=PROOF_OPCODE;c.responseAdu[8]=0;
  if(n<=251)copyCase(&c,q,n,k);else rejected(&c,q,ERROR_INVALID_LENGTH);
  c.responseAdu[7]=0;rejected(&c,q,ERROR_INVALID_RESPONSE);
  c.responseAduLen=10;c.responseAdu[7]=PROOF_OPCODE;c.responseAdu[8]=2;rejected(&c,q,ERROR_INVALID_LENGTH);
 }
 for(unsigned n=0;n<9;n++){c.responseAduLen=n;rejected(&c,UINT_MAX,ERROR_INVALID_LENGTH);}
 for(unsigned n=1;n<=251;n++)for(unsigned pattern=0;pattern<256;pattern++)copyCase(&c,n*8,n,pattern);
 for(unsigned pattern=0;pattern<256;pattern++)for(unsigned which=0;which<3;which++){
  c.responseAduLen=10;c.responseAdu[7]=PROOF_OPCODE;c.responseAdu[8]=1;c.responseAdu[9]=pattern;unsigned char before[sizeof c],expected[sizeof c];memcpy(before,&c,sizeof c);memcpy(expected,&c,sizeof c);unsigned char *out=which==0?&c.responseAdu[7]:which==1?&c.responseAdu[8]:(unsigned char*)&c.responseAduLen;size_t offset=out-(unsigned char*)&c;expected[offset]=pattern;assert(PROOF_TARGET(&c,8,out)==NO_ERROR);assert(memcmp(&c,expected,sizeof c)==0);calls++;
 }
 for(unsigned i=0;i<8;i++){c.responseAduLen=9;c.responseAdu[7]=PROOF_OPCODE;c.responseAdu[8]=0;const unsigned char sentinel=0x5A;uint32_t q=i==0?0:UINT_MAX-(7-i);assert(PROOF_TARGET(&c,q,(uint8_t*)(&sentinel+1))==NO_ERROR);assert(sentinel==0x5A);calls++;}
 assert(calls==261676);printf("ORIGINAL_BIT_RESPONSE_CHECKS calls=%lu wrapped_quantities=7\n",calls);return 0;
}
''')
extra={pathlib.Path(__file__),src,run/'run-inputs.json',profile/'native-command.txt',profile/'config/net_config.h'};before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
try:
 rows=[]
 for kind in ['Coils','DiscreteInputs']:
  nd=w/kind;nd.mkdir();cmd=shlex.split((profile/'native-command.txt').read_text());cmd[0]='gcc';cmd.remove('-fsyntax-only');cmd=cmd[:-1]+['-O1','-g','-fno-inline','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-fno-omit-frame-pointer','-DPROOF_COILS='+str(int(kind=='Coils')),'modbus/modbus_client_pdu.c','modbus/modbus_client_misc.c','modbus/modbus_debug.c',str(r.parent/'Common/cpu_endian.c'),str(src),'-Wl,--gc-sections','-o',str(nd/'test')];v.command_run(cmd,nd,'compile',120);command=[str(nd/'test')];v.write_json(nd/'run.json',command);cp=subprocess.run(command,capture_output=True,text=True,timeout=60);log=cp.stdout+cp.stderr;(nd/'run.log').write_text(log);row={'kind':kind,'exit_code':cp.returncode,'expectation_met':cp.returncode==0 and 'ORIGINAL_BIT_RESPONSE_CHECKS calls=261676' in log};rows.append(row);print(row,flush=True)
 v.write_json(w/'result.json',{'results':rows,'original_target_helpers':True,'defined_calls':523352,'checks':'Exact copies up to251 bytes and canaries; low16-bit and top9 quantities; short/opcode/count rejection; three nonoverlapping metadata destinations; valid one-past zero-copy destinations for0 and seven wrapped quantities. Native libc memcpy.'});assert all(x['expectation_met'] for x in rows)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
