"""Original full-unit Modbus server context erasure checks."""
import argparse,pathlib,json,sys,shlex,subprocess
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);a=p.parse_args();run=a.run.resolve();w=a.out.resolve();w.mkdir();profile=run/'modbus__modbus_server.c';test=w/'test.c';test.write_text(r'''
#include "modbus/modbus_server.h"
#include <assert.h>
#include <string.h>
#include <stdio.h>
#include <stdint.h>
_Static_assert(MODBUS_SERVER_TLS_SUPPORT==ENABLED && TLS_TICKET_SUPPORT==DISABLED && NET_RTOS_SUPPORT==DISABLED,"recorded profile");
static unsigned long cases;
static void check(unsigned x){
 struct {unsigned char before[33];ModbusServerContext context;unsigned char after[35];} o;
 unsigned char expected[sizeof o];
 for(size_t i=0;i<sizeof o;i++)((unsigned char*)&o)[i]=(unsigned char)((i*17U)^(x>>((i%4)*8)));
 memcpy(expected,&o,sizeof o);memset(expected+((unsigned char*)&o.context-(unsigned char*)&o),0,sizeof o.context);
 modbusServerDeinit(&o.context);assert(!memcmp(&o,expected,sizeof o));cases++;
 modbusServerDeinit(&o.context);assert(!memcmp(&o,expected,sizeof o));cases++;
}
int main(void){
 modbusServerDeinit(NULL);cases++;
 for(unsigned x=0;x<65536;x++){check(x);check(x*65537U);check(0xffff0000U|x);}
 printf("ORIGINAL_DEINIT calls=%lu whole_object_and_surrounding_frames=checked repeated_clear=1\n",cases);return 0;
}
''')
units=[r/'modbus/modbus_server.c',r.parent/'Common/os_port_none.c'];extra={pathlib.Path(__file__),test,run/'run-inputs.json',profile/'native-command.txt',profile/'config/net_config.h'}|set(units);before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
try:
 cmd=shlex.split((profile/'native-command.txt').read_text());cmd[0]='gcc';cmd.remove('-fsyntax-only');cmd=cmd[:-1]+['-O1','-g','-fno-inline','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-fno-omit-frame-pointer','-Werror=incompatible-pointer-types','-Werror=implicit-function-declaration']+[str(x) for x in units]+[str(test),'-Wl,--gc-sections','-o',str(w/'test')];v.command_run(cmd,w,'compile',120);v.command_run([str(w/'test')],w,'run',60);s=(w/'run.log').read_text();assert s=='ORIGINAL_DEINIT calls=393217 whole_object_and_surrounding_frames=checked repeated_clear=1\n';v.write_json(w/'result.json',{'passed':True,'source_cases':393217,'original_full_units':[str(x) for x in units],'qualification':'Original no-RTOS event deletion and host memset. Arbitrary initial object bytes, complete cleared object and surrounding-byte frames; repeated cleanup. TLS enabled, tickets disabled.'});print(s,end='')
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
