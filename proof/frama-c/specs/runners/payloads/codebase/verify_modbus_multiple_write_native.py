"""Original multiple-write handlers: validation/commit sequencing, failure frames, embedded and readonly connections."""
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
#include <limits.h>
static unsigned count,base,quantity,cbMode,locked,locks,unlocks,regKind;
static const uint8_t *values;
static unsigned long tests;
static void lock_cb(ModbusClientConnection *c){(void)c;assert(!locked);locked=1;locks++;}
static void unlock_cb(ModbusClientConnection *c){(void)c;assert(locked);locked=0;unlocks++;}
static error_t capture(unsigned address,unsigned value,bool_t commit){
 assert(locked);unsigned i=count%quantity;assert(address==(uint16_t)(base+i));assert(!!commit==(count>=quantity));
 unsigned want=regKind?((unsigned)values[2*i]<<8)|values[2*i+1]:!!(values[i/8]&(1U<<(i%8)));
 assert(value==want);count++;
 if(cbMode==1 || (cbMode==2 && count==quantity) || (cbMode==3 && commit))return ERROR_INVALID_ADDRESS;
 return NO_ERROR;
}
static error_t coil_cb(ModbusClientConnection *c,uint16_t address,bool_t value,bool_t commit){(void)c;return capture(address,!!value,commit);}
static error_t reg_cb(ModbusClientConnection *c,uint16_t address,uint16_t value,bool_t commit){(void)c;return capture(address,value,commit);}
static error_t invoke(unsigned kind,ModbusClientConnection *c,const void *request,size_t length){if(kind==0)return modbusServerProcessWriteMultipleCoilsReq(c,(const ModbusWriteMultipleCoilsReq *)request,length);return modbusServerProcessWriteMultipleRegsReq(c,(const ModbusWriteMultipleRegsReq *)request,length);}
static void check(unsigned kind,uint16_t address,uint16_t q,uint8_t bc,size_t length,unsigned mode,unsigned alias){
 ModbusServerContext owner={0},expected;ModbusClientConnection *c=&owner.connection[0];uint8_t raw[262];memset(raw,0xC7,sizeof raw);memset(c,0xA5,sizeof *c);c->context=&owner;
 raw[0]=(uint8_t)(address>>8);raw[1]=(uint8_t)(address>>8);raw[2]=(uint8_t)address;raw[3]=(uint8_t)(q>>8);raw[4]=(uint8_t)q;raw[5]=bc;
 for(unsigned i=6;i<sizeof raw;i++)raw[i]=(uint8_t)(address+17*i);
 const void *request=raw;if(alias){assert(bc<=246);memcpy(c->requestAdu+7,raw,6+bc);request=c->requestAdu+7;}
 base=address;quantity=q;cbMode=mode;regKind=kind;values=(const uint8_t*)request+6;count=locks=unlocks=locked=0;
 if(mode){owner.lockCallback=lock_cb;owner.unlockCallback=unlock_cb;if(kind)owner.writeRegCallback=reg_cb;else owner.writeCoilCallback=coil_cb;}
 memcpy(&expected,&owner,sizeof owner);error_t result;unsigned calls=0;
 if(length<6 || length-6<bc)result=ERROR_INVALID_LENGTH;
 else if(q<1 || q>(kind?123:1968) || bc!=(kind?q*2:(q+7)/8))result=ERROR_INVALID_VALUE;
 else{
  if(mode==0)result=ERROR_INVALID_ADDRESS;
  else{calls=mode==1?1:mode==2?q:mode==3?q+1:2*q;result=mode<4?ERROR_INVALID_ADDRESS:NO_ERROR;}
  if(!result){ModbusClientConnection *e=&expected.connection[0];memcpy(e->responseAdu+7,request,5);memcpy(e->responseAdu,c->requestAdu,4);e->responseAdu[4]=0;e->responseAdu[5]=6;e->responseAdu[6]=c->requestAdu[6];e->responseAduLen=12;e->responseAduPos=0;e->state=MODBUS_CONNECTION_STATE_SEND;}
 }
 assert(invoke(kind,c,request,length)==result);tests++;assert(count==calls && !locked);assert(locks==!!calls && unlocks==!!calls);assert(!memcmp(&owner,&expected,sizeof owner));
}
int main(void){
 for(unsigned kind=0;kind<2;kind++){
  unsigned max=kind?123:1968;
  for(unsigned q=0;q<65536;q++){
   unsigned bc=(kind?q*2:(q+7)/8)&255U;
   check(kind,(uint16_t)(q*257U+17U),(uint16_t)q,(uint8_t)bc,6+bc,0,0);
   check(kind,(uint16_t)(q*257U+17U),(uint16_t)q,(uint8_t)bc,SIZE_MAX,0,0);
   if(bc)check(kind,(uint16_t)q,(uint16_t)q,(uint8_t)bc,5+bc,0,0);
  }
  const unsigned qs[]={0,1,7,8,9,123,124,1968,1969,65535};
  for(unsigned j=0;j<sizeof qs/sizeof *qs;j++)for(unsigned bc=0;bc<256;bc++)check(kind,65535,(uint16_t)qs[j],(uint8_t)bc,6+bc,0,0);
  for(unsigned q=1;q<=max;q++)for(unsigned mode=0;mode<=4;mode++)check(kind,65535,(uint16_t)q,(uint8_t)(kind?q*2:(q+7)/8),SIZE_MAX,mode,1);
  for(unsigned address=0;address<65536;address++)for(unsigned q=1;q<=2;q++)check(kind,(uint16_t)address,(uint16_t)q,(uint8_t)(kind?q*2:(q+7)/8),SIZE_MAX,4,0);
  static const ModbusWriteMultipleCoilsReq ro={0};static const ModbusClientConnection connection={0};
  for(size_t n=0;n<6;n++){
   assert(invoke(kind,NULL,NULL,n)==ERROR_INVALID_LENGTH);tests++;
   assert(invoke(kind,(ModbusClientConnection*)&connection,&ro,n)==ERROR_INVALID_LENGTH);tests++;
   assert(invoke(kind,(ModbusClientConnection*)(&connection+1),&ro+1,n)==ERROR_INVALID_LENGTH);tests++;
  }
  /* Only the first value exists. The declared wire length may be larger,
     but an absent callback causes an immediate return after the first read. */
  static const ModbusServerContext owner={0};static const ModbusClientConnection readonly={.context=(ModbusServerContext*)&owner};
  for(unsigned q=1;q<=max;q++){
   size_t n=kind?8:7;uint8_t *request=malloc(n);assert(request);memset(request,0x5A,n);request[3]=(uint8_t)(q>>8);request[4]=(uint8_t)q;request[5]=(uint8_t)(kind?q*2:(q+7)/8);
   assert(invoke(kind,(ModbusClientConnection*)&readonly,request,SIZE_MAX)==ERROR_INVALID_ADDRESS);tests++;free(request);
  }
 }
 printf("ORIGINAL_MULTIPLE_WRITE calls=%lu validation_commit_order=checked first_payload_only=checked\n",tests);return 0;
}
''')
extra={pathlib.Path(__file__),src,run/'run-inputs.json',profile/'native-command.txt',profile/'config/net_config.h'};before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
try:
 cmd=shlex.split((profile/'native-command.txt').read_text());cmd[0]='gcc';cmd.remove('-fsyntax-only');cmd=cmd[:-1]+['-O1','-g','-fno-inline','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-fno-omit-frame-pointer','modbus/modbus_server_pdu.c','modbus/modbus_server_misc.c','modbus/modbus_debug.c',str(r.parent/'Common/cpu_endian.c'),str(src),'-Wl,--gc-sections','-o',str(w/'test')];v.command_run(cmd,w,'compile',120);command=[str(w/'test')];v.write_json(w/'run.json',command);cp=subprocess.run(command,capture_output=True,text=True,timeout=60);(w/'run.log').write_text(cp.stdout+cp.stderr);row={'exit_code':cp.returncode,'expectation_met':cp.returncode==0 and 'ORIGINAL_MULTIPLE_WRITE calls=' in cp.stdout and not cp.stderr,'qualification':'Original targets/helpers; explicit concrete native callback models. Validation and commit failure/success controls, first-payload-only allocations, embedded and read-only connections. ASan/UBSan do not detect general uninitialized reads.'};v.write_json(w/'result.json',row);print(row,flush=True);assert row['expectation_met']
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
