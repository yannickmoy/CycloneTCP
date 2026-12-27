"""Original bit-read handlers: absent/failing callbacks, response frames and successful callback controls."""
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
static unsigned count,base,cbMode;
static unsigned long tests;
static error_t capture(ModbusClientConnection *c,uint16_t address,bool_t *state){(void)c;assert(address==(uint16_t)(base+count));count++;if(cbMode==1)return ERROR_INVALID_ADDRESS;*state=(address&1)?-7:0;return NO_ERROR;}
static error_t invoke(unsigned kind,ModbusClientConnection *c,const void *request,size_t length){if(kind==0)return modbusServerProcessReadCoilsReq(c,(const ModbusReadCoilsReq *)request,length);return modbusServerProcessReadDiscreteInputsReq(c,(const ModbusReadDiscreteInputsReq *)request,length);}
static void check(unsigned kind,uint16_t address,uint16_t quantity,uint8_t code,size_t length,unsigned mode,unsigned alias){
 ModbusClientConnection c,expected;ModbusServerContext owner={0};ModbusReadCoilsReq coil={.functionCode=code,.startingAddr=HTONS(address),.quantityOfCoils=HTONS(quantity)};ModbusReadDiscreteInputsReq input={.functionCode=code,.startingAddr=HTONS(address),.quantityOfInputs=HTONS(quantity)};
 const void *request=kind?(const void *)&input:(const void *)&coil;
 memset(&c,0xA5,sizeof c);c.context=&owner;c.requestAduPos=7;count=0;base=address;cbMode=mode==1?1:2;
 if(mode){if(kind==0 || mode==3)owner.readCoilCallback=capture;else owner.readDiscreteInputCallback=capture;}
 if(alias){memcpy(c.requestAdu+7,request,5);request=c.requestAdu+7;}
 memcpy(&expected,&c,sizeof c);error_t result;
 if(length<5)result=ERROR_INVALID_LENGTH;
 else if(quantity<1 || quantity>2000)result=ERROR_INVALID_VALUE;
 else{
  unsigned bytes=(quantity+7)/8;expected.responseAdu[7]=code;expected.responseAdu[8]=(uint8_t)bytes;if(quantity%8)expected.responseAdu[8+bytes]=0;
  if(mode<2)result=ERROR_INVALID_ADDRESS;
  else{
   for(unsigned i=0;i<quantity;i++){unsigned char mask=(unsigned char)(1U<<(i%8));if(((uint16_t)(address+i))&1)expected.responseAdu[9+i/8]|=mask;else expected.responseAdu[9+i/8]&=(unsigned char)~mask;}
   for(unsigned i=0;i<4;i++)expected.responseAdu[i]=c.requestAdu[i];expected.responseAdu[4]=(uint8_t)((bytes+3)>>8);expected.responseAdu[5]=(uint8_t)(bytes+3);expected.responseAdu[6]=c.requestAdu[6];expected.responseAduLen=9+bytes;expected.responseAduPos=0;expected.state=MODBUS_CONNECTION_STATE_SEND;result=NO_ERROR;
  }
 }
 assert(invoke(kind,&c,request,length)==result);tests++;assert(!memcmp(&c,&expected,sizeof c));assert(count==((length<5 || quantity<1 || quantity>2000 || mode==0)?0:mode==1?1:quantity));
}
int main(void){
 const size_t lengths[]={5,6,SIZE_MAX};
 for(unsigned kind=0;kind<2;kind++){
  for(unsigned q=0;q<65536;q++)for(unsigned j=0;j<3;j++)check(kind,(uint16_t)(q*257U+17U),(uint16_t)q,(uint8_t)(q>>5),lengths[j],0,0);
  for(unsigned q=1;q<=2000;q++)for(unsigned j=0;j<3;j++){check(kind,(uint16_t)(q*257U+17U),(uint16_t)q,(uint8_t)q,lengths[j],1,0);check(kind,(uint16_t)(q*257U+17U),(uint16_t)q,(uint8_t)q,lengths[j],0,1);}
  const unsigned quantities[]={1,7,8,9,16};for(unsigned address=0;address<65536;address++)for(unsigned j=0;j<5;j++)check(kind,(uint16_t)address,(uint16_t)quantities[j],(uint8_t)(kind+1),5,2,0);
  const unsigned big[]={1999,2000};const uint16_t addresses[]={0,1,32768,65535};for(unsigned q=0;q<2;q++)for(unsigned a=0;a<4;a++)check(kind,addresses[a],(uint16_t)big[q],(uint8_t)(kind+1),SIZE_MAX,2,1);
  static const ModbusReadCoilsReq ro={0};static const ModbusClientConnection connection={0};for(size_t n=0;n<5;n++){
   assert(invoke(kind,NULL,NULL,n)==ERROR_INVALID_LENGTH);tests++;
   assert(invoke(kind,(ModbusClientConnection *)&connection,&ro,n)==ERROR_INVALID_LENGTH);tests++;
   assert(invoke(kind,(ModbusClientConnection *)(&connection+1),&ro+1,n)==ERROR_INVALID_LENGTH);tests++;
  }
 }
 /* Discrete-input fallback to the coil callback, with success and failure. */
 for(unsigned a=0;a<65536;a++)check(1,(uint16_t)a,9,2,5,3,0);
 for(unsigned q=1;q<=2000;q++){
  ModbusClientConnection c,before;ModbusServerContext owner={.readCoilCallback=capture};ModbusReadDiscreteInputsReq req={.functionCode=2,.startingAddr=HTONS(65535),.quantityOfInputs=HTONS(q)};memset(&c,0x5A,sizeof c);c.context=&owner;memcpy(&before,&c,sizeof c);before.responseAdu[7]=2;before.responseAdu[8]=(uint8_t)((q+7)/8);if(q%8)before.responseAdu[8+(q+7)/8]=0;count=0;base=65535;cbMode=1;assert(modbusServerProcessReadDiscreteInputsReq(&c,&req,5)==ERROR_INVALID_ADDRESS);assert(count==1 && !memcmp(&c,&before,sizeof c));tests++;
 }

 for(unsigned kind=0;kind<2;kind++)for(unsigned q=0;q<=2000;q++){
  ModbusServerContext owner={0},expected;ModbusClientConnection *c=&owner.connection[0];memset(c,0xA5,sizeof *c);c->context=&owner;
  ModbusReadCoilsReq coil={.functionCode=1,.startingAddr=HTONS((uint16_t)(q*257U)),.quantityOfCoils=HTONS(q)};ModbusReadDiscreteInputsReq input={.functionCode=2,.startingAddr=HTONS((uint16_t)(q*257U)),.quantityOfInputs=HTONS(q)};memcpy(c->requestAdu+7,kind?(const void *)&input:(const void *)&coil,5);memcpy(&expected,&owner,sizeof owner);
  error_t wanted=q?ERROR_INVALID_ADDRESS:ERROR_INVALID_VALUE;
  if(q){expected.connection[0].responseAdu[7]=(uint8_t)(kind+1);expected.connection[0].responseAdu[8]=(uint8_t)((q+7)/8);if(q%8)expected.connection[0].responseAdu[8+(q+7)/8]=0;}
  assert(invoke(kind,c,c->requestAdu+7,5)==wanted);assert(!memcmp(&owner,&expected,sizeof owner));tests++;
 }
 printf("ORIGINAL_BIT_READ calls=%lu callback_primary_fallback_success_failure=checked\n",tests);return 0;
}
''')
extra={pathlib.Path(__file__),src,run/'run-inputs.json',profile/'native-command.txt',profile/'config/net_config.h'};before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
try:
 cmd=shlex.split((profile/'native-command.txt').read_text());cmd[0]='gcc';cmd.remove('-fsyntax-only');cmd=cmd[:-1]+['-O1','-g','-fno-inline','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-fno-omit-frame-pointer','modbus/modbus_server_pdu.c','modbus/modbus_server_misc.c','modbus/modbus_debug.c',str(r.parent/'Common/cpu_endian.c'),str(src),'-Wl,--gc-sections','-o',str(w/'test')];v.command_run(cmd,w,'compile',120);command=[str(w/'test')];v.write_json(w/'run.json',command);cp=subprocess.run(command,capture_output=True,text=True,timeout=60);(w/'run.log').write_text(cp.stdout+cp.stderr);row={'exit_code':cp.returncode,'expectation_met':cp.returncode==0 and 'ORIGINAL_BIT_READ calls=' in cp.stdout and not cp.stderr,'qualification':'Original target/helpers; explicit concrete callback models for native positive/failure controls. ASan/UBSan do not detect general uninitialized reads; formal absent-callback paths track state initialization.'};v.write_json(w/'result.json',row);print(row,flush=True);assert row['expectation_met']
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
