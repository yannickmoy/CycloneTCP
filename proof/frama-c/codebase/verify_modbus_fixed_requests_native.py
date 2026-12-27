"""Fixed client requests: original formatter and MBAP/endian/no-RTOS clock bodies."""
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
static unsigned long tests;
static void check(unsigned kind,uint16_t address,uint32_t value,uint16_t other,uint16_t id,uint8_t unit,uint32_t tick){
 ModbusClientContext c,expected;memset(&c,0xA5,sizeof c);c.transactionId=id;c.unitId=unit;systemTicks=tick;memcpy(&expected,&c,sizeof c);unsigned code=kind<6?kind+1:22;unsigned len=kind==6?14:12;uint16_t wireValue=kind==4?((bool_t)value?0xFF00:0):(uint16_t)value;uint16_t next=(uint16_t)(id+1);
 expected.transactionId=next;expected.requestAdu[0]=(uint8_t)(next>>8);expected.requestAdu[1]=(uint8_t)next;expected.requestAdu[2]=0;expected.requestAdu[3]=0;expected.requestAdu[4]=0;expected.requestAdu[5]=(uint8_t)(len-6);expected.requestAdu[6]=unit;expected.requestAdu[7]=(uint8_t)code;expected.requestAdu[8]=(uint8_t)(address>>8);expected.requestAdu[9]=(uint8_t)address;expected.requestAdu[10]=(uint8_t)(wireValue>>8);expected.requestAdu[11]=(uint8_t)wireValue;
 if(kind==6){expected.requestAdu[12]=(uint8_t)(other>>8);expected.requestAdu[13]=(uint8_t)other;}
 expected.requestAduLen=len;expected.requestAduPos=0;expected.timestamp=OS_SYSTICKS_TO_MS(tick);expected.state=MODBUS_CLIENT_STATE_SENDING;error_t result;
 switch(kind){
 case 0:result=modbusClientFormatReadCoilsReq(&c,address,value);break;
 case 1:result=modbusClientFormatReadDiscreteInputsReq(&c,address,value);break;
 case 2:result=modbusClientFormatReadHoldingRegsReq(&c,address,value);break;
 case 3:result=modbusClientFormatReadInputRegsReq(&c,address,value);break;
 case 4:result=modbusClientFormatWriteSingleCoilReq(&c,address,(bool_t)value);break;
 case 5:result=modbusClientFormatWriteSingleRegReq(&c,address,(uint16_t)value);break;
 default:result=modbusClientFormatMaskWriteRegReq(&c,address,(uint16_t)value,other);break;
 }
 assert(result==NO_ERROR && !memcmp(&c,&expected,sizeof c));assert(systemTicks==tick);tests++;
}
int main(void){
 const uint32_t high[]={0,0x12340000U,0xFFFF0000U};
 for(unsigned kind=0;kind<7;kind++)for(unsigned q=0;q<65536;q++)for(unsigned j=0;j<3;j++)check(kind,(uint16_t)(q*257U+17U),high[j]|q,(uint16_t)(q*131U+7U),j==0?(uint16_t)q:j==1?65535:0,(uint8_t)(q>>5),j==0?q*65537U:j==1?UINT32_MAX:0);
 const uint32_t special[]={0,1,UINT32_MAX,INT32_MAX,0x80000000U,0x80000001U};for(unsigned k=0;k<6;k++)check(4,65535,special[k],0,65535,255,UINT32_MAX);
 printf("ORIGINAL_FIXED_REQUESTS calls=%lu whole_context_frame=checked quantity_truncation=checked signed_boolean=checked\n",tests);return 0;
}
''')
extra={pathlib.Path(__file__),src,run/'run-inputs.json',profile/'native-command.txt',profile/'config/net_config.h'};before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
try:
 cmd=shlex.split((profile/'native-command.txt').read_text());cmd[0]='gcc';cmd.remove('-fsyntax-only');cmd=cmd[:-1]+['-O1','-g','-fno-inline','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-fno-omit-frame-pointer','modbus/modbus_client_pdu.c','modbus/modbus_client_misc.c','modbus/modbus_debug.c',str(r.parent/'Common/cpu_endian.c'),str(r.parent/'Common/os_port_none.c'),str(src),'-Wl,--gc-sections','-o',str(w/'test')];v.command_run(cmd,w,'compile',120);command=[str(w/'test')];v.write_json(w/'run.json',command);cp=subprocess.run(command,capture_output=True,text=True,timeout=60);(w/'run.log').write_text(cp.stdout+cp.stderr);row={'exit_code':cp.returncode,'expectation_met':cp.returncode==0 and 'ORIGINAL_FIXED_REQUESTS calls=' in cp.stdout and not cp.stderr,'qualification':'Original fixed formatter targets and helpers; no-RTOS tick source, all 16-bit address/value patterns, selected uint32 upper words, signed boolean boundaries; whole context frame.'};v.write_json(w/'result.json',row);print(row,flush=True);assert row['expectation_met']
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
