"""Variable client requests: capacity, payload bytes, padding and source alias boundaries."""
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
static unsigned long tests,diagnostics;
static void be16(uint8_t *p,uint16_t n){p[0]=(uint8_t)(n>>8);p[1]=(uint8_t)n;}
static void check(unsigned kind,uint16_t address,unsigned q,uint16_t seed,unsigned alias){
 ModbusClientContext c,expected;uint8_t bytes[247];uint16_t words[123],copy[123];for(unsigned i=0;i<247;i++)bytes[i]=(uint8_t)(seed+17*i);for(unsigned i=0;i<123;i++)words[i]=(uint16_t)(seed+257*i);
 memset(&c,0xA5,sizeof c);c.transactionId=seed;c.unitId=(uint8_t)address;systemTicks=(uint32_t)seed*65537U;const uint8_t *byteValues=q?bytes:bytes+247;const uint16_t *wordValues=q?words:NULL;unsigned size=kind?q*2:(q+7)/8;unsigned start=kind==2?17:13,len=start+size;uint16_t readAddress=(uint16_t)(address+17),readQuantity=(uint16_t)(seed*131U);
 if(alias){if(kind==0){memcpy(c.responseAdu,bytes,247);byteValues=q?c.responseAdu:c.responseAdu+260;}else{assert(q==1);wordValues=&c.transactionId;}}
 if(kind && q)memcpy(copy,wordValues,q*2);
 memcpy(&expected,&c,sizeof c);uint16_t next=(uint16_t)(seed+1);expected.transactionId=next;be16(expected.requestAdu,next);be16(expected.requestAdu+2,0);be16(expected.requestAdu+4,(uint16_t)(len-6));expected.requestAdu[6]=c.unitId;expected.requestAdu[7]=(uint8_t)(kind==2?23:kind?16:15);
 if(kind==2){be16(expected.requestAdu+8,readAddress);be16(expected.requestAdu+10,readQuantity);be16(expected.requestAdu+12,address);be16(expected.requestAdu+14,(uint16_t)q);expected.requestAdu[16]=(uint8_t)size;}
 else{be16(expected.requestAdu+8,address);be16(expected.requestAdu+10,(uint16_t)q);expected.requestAdu[12]=(uint8_t)size;}
 if(kind){for(unsigned i=0;i<q;i++)be16(expected.requestAdu+start+2*i,copy[i]);}
 else{memcpy(expected.requestAdu+start,byteValues,size);if(q%8)expected.requestAdu[start+size-1]&=(uint8_t)((1U<<(q%8))-1);}
 expected.requestAduLen=len;expected.requestAduPos=0;expected.timestamp=OS_SYSTICKS_TO_MS(systemTicks);expected.state=MODBUS_CLIENT_STATE_SENDING;error_t result;
 if(kind==0)result=modbusClientFormatWriteMultipleCoilsReq(&c,address,q,byteValues);
 else if(kind==1)result=modbusClientFormatWriteMultipleRegsReq(&c,address,q,wordValues);
 else result=modbusClientFormatReadWriteMultipleRegsReq(&c,readAddress,readQuantity,address,(uint16_t)q,wordValues);
 assert(result==NO_ERROR && c.requestAduLen<=sizeof c.requestAdu);assert(!memcmp(&c,&expected,sizeof c));tests++;
}
int main(void){
 const unsigned cq[]={0,1,7,8,9,16,1975,1976},rq[]={0,1,2,122,123},wq[]={0,1,2,120,121};
 for(unsigned a=0;a<65536;a++){
  for(unsigned j=0;j<8;j++)check(0,(uint16_t)a,cq[j],(uint16_t)(a*257U+17U),0);
  for(unsigned j=0;j<5;j++){check(1,(uint16_t)a,rq[j],(uint16_t)(a*257U+17U),0);check(2,(uint16_t)a,wq[j],(uint16_t)(a*257U+17U),0);}
 }
 for(unsigned kind=0;kind<3;kind++){
  unsigned max=kind==0?1976:kind==1?123:121;
  for(unsigned q=0;q<=max;q++){check(kind,0,q,(uint16_t)q,0);check(kind,65535,q,(uint16_t)~q,0);if(kind==0 || q==1)check(kind,17,q,(uint16_t)(q*131U),1);}
 }
 /* Deliberately separate diagnostics outside the proved capacity scopes.
    ASan sees the enclosing context allocation, not every array subobject. */
 uint8_t bytes[255];uint16_t words[128];memset(bytes,0x5A,sizeof bytes);for(unsigned i=0;i<128;i++)words[i]=(uint16_t)i;
 for(unsigned kind=0;kind<3;kind++){
  ModbusClientContext c;memset(&c,0,sizeof c);error_t result;
  if(kind==0)result=modbusClientFormatWriteMultipleCoilsReq(&c,0,1977,bytes);
  else if(kind==1)result=modbusClientFormatWriteMultipleRegsReq(&c,0,124,words);
  else result=modbusClientFormatReadWriteMultipleRegsReq(&c,0,1,0,122,words);
  assert(result==NO_ERROR && c.requestAduLen==261 && c.requestAduLen>sizeof c.requestAdu);diagnostics++;
 }
 /* A multiple of eight avoids the padding access: the byte count truncates
    to zero even though the nonzero wire quantity remains 2048. */
 {ModbusClientContext c;memset(&c,0,sizeof c);assert(modbusClientFormatWriteMultipleCoilsReq(&c,0,2048,bytes)==NO_ERROR);assert(c.requestAduLen==13 && c.requestAdu[10]==8 && c.requestAdu[11]==0 && c.requestAdu[12]==0);diagnostics++;}
 printf("ORIGINAL_VARIABLE_REQUESTS calls=%lu capacity_scope=checked aliases=checked\nOUTSIDE_CAPACITY diagnostics=%lu oversized_adu=261 zero_bytecount_quantity=2048\n",tests,diagnostics);return 0;
}
''')
extra={pathlib.Path(__file__),src,run/'run-inputs.json',profile/'native-command.txt',profile/'config/net_config.h'};before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
try:
 cmd=shlex.split((profile/'native-command.txt').read_text());cmd[0]='gcc';cmd.remove('-fsyntax-only');cmd=cmd[:-1]+['-O1','-g','-fno-inline','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-fno-omit-frame-pointer','modbus/modbus_client_pdu.c','modbus/modbus_client_misc.c','modbus/modbus_debug.c',str(r.parent/'Common/cpu_endian.c'),str(r.parent/'Common/os_port_none.c'),str(src),'-Wl,--gc-sections','-o',str(w/'test')];v.command_run(cmd,w,'compile',120);command=[str(w/'test')];v.write_json(w/'run.json',command);cp=subprocess.run(command,capture_output=True,text=True,timeout=60);(w/'run.log').write_text(cp.stdout+cp.stderr);row={'exit_code':cp.returncode,'expectation_met':cp.returncode==0 and 'ORIGINAL_VARIABLE_REQUESTS calls=' in cp.stdout and not cp.stderr,'qualification':'Original targets/helpers; capacity scopes, zero-count/one-past cases, source aliases, exact payload/padding and whole context frame. Four separate outside-capacity diagnostics; ASan does not enforce every intra-object array boundary.'};v.write_json(w/'result.json',row);print(row,flush=True);assert row['expectation_met']
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
