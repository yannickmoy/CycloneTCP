"""Original single-write rejection handlers, preserved-memory checks and callback controls."""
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
static unsigned callbacks;static int selected;static uint16_t expectedAddress,expectedValue;
#if PROOF_COIL
#define PROOF_REQUEST ModbusWriteSingleCoilReq
#define PROOF_TARGET modbusServerProcessWriteSingleCoilReq
#define PROOF_ADDR outputAddr
#define PROOF_VALUE outputValue
#define PROOF_CALLBACK writeCoilCallback
static error_t writeCallback(ModbusClientConnection*c,uint16_t a,bool_t state,bool_t commit){(void)c;assert(a==expectedAddress&&state==(expectedValue==0xFF00?TRUE:FALSE)&&commit==TRUE);callbacks++;if(selected>=2){fputs("WRITE_CALLBACK_REACHED\n",stderr);abort();}return ERROR_INVALID_ADDRESS;}
#else
#define PROOF_REQUEST ModbusWriteSingleRegReq
#define PROOF_TARGET modbusServerProcessWriteSingleRegReq
#define PROOF_ADDR regAddr
#define PROOF_VALUE regValue
#define PROOF_CALLBACK writeRegCallback
static error_t writeCallback(ModbusClientConnection*c,uint16_t a,uint16_t value,bool_t commit){(void)c;assert(a==expectedAddress&&value==expectedValue&&commit==TRUE);callbacks++;if(selected>=2){fputs("WRITE_CALLBACK_REACHED\n",stderr);abort();}return ERROR_INVALID_ADDRESS;}
#endif
int main(int argc,char **argv){
 assert(argc==2);selected=atoi(argv[1]);if(selected==3)writeCallback(NULL,0,0,TRUE);
 static const ModbusServerContext roOwner={0};static const ModbusClientConnection roConnection={.context=(ModbusServerContext*)&roOwner};
 ModbusServerContext context=roOwner;ModbusClientConnection connection={0};connection.context=&context;if(selected)context.PROOF_CALLBACK=writeCallback;
 ModbusClientConnection *c=selected?&connection:(ModbusClientConnection*)&roConnection;ModbusClientConnection saved=*c;ModbusServerContext savedOwner=*c->context;
 const size_t lengths[]={5,6,255,65535,SIZE_MAX-1,SIZE_MAX};unsigned long calls=0;
 for(unsigned n=0;n<65536;n++){
  const uint16_t values[]={0,PROOF_COIL?0xFF00:0xFFFF,(uint16_t)n};
  for(unsigned j=0;j<(selected?(PROOF_COIL?2:1):3);j++){
   expectedAddress=n;expectedValue=values[j];const PROOF_REQUEST request={.functionCode=PROOF_COIL?5:6,.PROOF_ADDR=HTONS(n),.PROOF_VALUE=HTONS(values[j])};unsigned char bytes[sizeof request];memcpy(bytes,&request,sizeof request);
   for(unsigned k=0;k<(selected?1:6);k++){
    error_t expected=PROOF_COIL&&values[j]!=0&&values[j]!=0xFF00?ERROR_INVALID_VALUE:ERROR_INVALID_ADDRESS;
    assert(PROOF_TARGET(c,&request,lengths[k])==expected);calls++;
    assert(memcmp(c,&saved,sizeof saved)==0&&memcmp(c->context,&savedOwner,sizeof savedOwner)==0&&memcmp(&request,bytes,sizeof request)==0);
   }
  }
 }
 if(!selected){static const PROOF_REQUEST ro={0};for(size_t n=0;n<5;n++){assert(PROOF_TARGET(NULL,NULL,n)==ERROR_INVALID_LENGTH);assert(PROOF_TARGET((ModbusClientConnection*)&roConnection,&ro,n)==ERROR_INVALID_LENGTH);assert(PROOF_TARGET((ModbusClientConnection*)(&roConnection+1),&ro+1,n)==ERROR_INVALID_LENGTH);calls+=3;}
#if PROOF_COIL
  for(unsigned n=0;n<65536;n++)if(n!=0&&n!=0xFF00){const PROOF_REQUEST invalid={.outputAddr=HTONS(n),.outputValue=HTONS(n)};assert(PROOF_TARGET(NULL,&invalid,SIZE_MAX)==ERROR_INVALID_VALUE);calls++;}
#endif
  assert(callbacks==0);assert(calls==(PROOF_COIL?1245197UL:1179663UL));
 }else {assert(callbacks==(PROOF_COIL?131072U:65536U));assert(calls==callbacks);}
 printf("REJECTION_PRESERVES_MEMORY calls=%lu\n",calls);return 0;
}
''')
extra={pathlib.Path(__file__),src,run/'run-inputs.json',profile/'native-command.txt',profile/'config/net_config.h'};before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
try:
 rows=[]
 for kind in ['Coil','Reg']:
  nd=w/kind;nd.mkdir();cmd=shlex.split((profile/'native-command.txt').read_text());cmd[0]='gcc';cmd.remove('-fsyntax-only');cmd=cmd[:-1]+['-O1','-g','-fno-inline','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-fno-omit-frame-pointer','-DPROOF_COIL='+str(int(kind=='Coil')),'modbus/modbus_server_pdu.c','modbus/modbus_server_misc.c','modbus/modbus_debug.c',str(r.parent/'Common/cpu_endian.c'),str(src),'-Wl,--gc-sections','-o',str(nd/'test')];v.command_run(cmd,nd,'compile',120)
  for mode in range(4):
   command=[str(nd/'test'),str(mode)];v.write_json(nd/('run-'+str(mode)+'.json'),command);cp=subprocess.run(command,capture_output=True,text=True,timeout=60);log=cp.stdout+cp.stderr;(nd/('run-'+str(mode)+'.log')).write_text(log);ok=(cp.returncode==-6 and 'WRITE_CALLBACK_REACHED' in log) if mode in [2,3] else (cp.returncode==0 and 'REJECTION_PRESERVES_MEMORY' in log);row={'kind':kind,'mode':mode,'exit_code':cp.returncode,'expectation_met':ok};rows.append(row);print(row,flush=True)
 v.write_json(w/'result.json',{'results':rows,'original_target_helpers':True,'defined_calls':2621468,'controls':'Original target/helpers, absent callbacks, failing test write callbacks with argument checks, and reached callback/direct abort controls.'});assert all(x['expectation_met'] for x in rows)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
