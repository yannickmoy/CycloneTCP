"""Original role parser and ASN.1 units, with complete frames and independent short-form oracle."""
import argparse,pathlib,json,sys,shlex,subprocess,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);a=p.parse_args();run=a.run.resolve();w=a.out.resolve();w.mkdir();profile=run/'modbus__modbus_server_security.c';test=w/'test.c';test.write_text(r'''
#include "modbus/modbus_server.h"
#include "modbus/modbus_server_security.h"
#include <assert.h>
#include <string.h>
#include <stdio.h>
#include <stdint.h>
_Static_assert(MODBUS_SERVER_TLS_SUPPORT==ENABLED && MODBUS_SERVER_MAX_ROLE_LEN==32,"recorded profile");
static unsigned long cases,oversize,empty_or_binary;
static void check(unsigned tag,unsigned len,size_t supplied,unsigned seed){
 uint8_t data[132],saved[132];ModbusClientConnection c,want;
 for(size_t i=0;i<sizeof data;i++)data[i]=(uint8_t)(seed+i*17U);
 data[0]=(uint8_t)tag;data[1]=(uint8_t)len;memcpy(saved,data,sizeof data);memset(&c,0x71,sizeof c);memcpy(&want,&c,sizeof c);
 error_t expected;
 if(supplied<2 || len>supplied-2)expected=ERROR_INVALID_TAG;
 else if(tag&32)expected=ERROR_WRONG_ENCODING;
 else if(tag&192)expected=ERROR_INVALID_CLASS;
 else if((tag&31)!=12)expected=ERROR_INVALID_TYPE;
 else expected=NO_ERROR;
 unsigned copied=expected==NO_ERROR && len<=32;
 if(copied){memcpy(want.role,data+2,len);want.role[len]=0;}
 error_t got=modbusServerParseRoleOid(&c,data,supplied);assert(got==expected);assert(!memcmp(&c,&want,sizeof c));assert(!memcmp(data,saved,sizeof data));cases++;
 if(expected==NO_ERROR && len>32)oversize++;
 if(!copied){assert(modbusServerParseRoleOid(NULL,data,supplied)==expected);cases++;}
}
int main(void){
 assert(modbusServerParseRoleOid(NULL,NULL,0)==ERROR_INVALID_TAG);cases++;
 for(unsigned tag=0;tag<256;tag++){uint8_t b=(uint8_t)tag;assert(modbusServerParseRoleOid(NULL,&b,1)==ERROR_INVALID_TAG);cases++;}
 for(unsigned tag=0;tag<256;tag++)if((tag&31)<31)for(unsigned n=0;n<128;n++){
  check(tag,n,n+2,tag^n);check(tag,n,n? n+1:1,~tag);check(tag,n,131,n*3);
 }
 for(unsigned seed=0;seed<256;seed++)for(unsigned n=0;n<128;n++)check(12,n,n+2,seed);
 {ModbusClientConnection c;memset(&c,0x71,sizeof c);uint8_t d[]={12,3,0xff,0,0x80};assert(modbusServerParseRoleOid(&c,d,sizeof d)==NO_ERROR);assert((uint8_t)c.role[0]==255 && c.role[1]==0 && (uint8_t)c.role[2]==128 && c.role[3]==0);empty_or_binary++;cases++;}
 printf("ORIGINAL_ROLE_PARSE calls=%lu oversized_success_preserved=%lu binary_string_accepted=%lu whole_connection_input_frames=checked\n",cases,oversize,empty_or_binary);return 0;
}
''')
units=[r/'modbus/modbus_server_security.c',r.parent/'CycloneCRYPTO/encoding/asn1.c'];extra={pathlib.Path(__file__),test,run/'run-inputs.json',profile/'native-command.txt',profile/'config/net_config.h'}|set(units);before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
try:
 cmd=shlex.split((profile/'native-command.txt').read_text());cmd[0]='gcc';cmd.remove('-fsyntax-only');cmd=cmd[:-1]+['-O1','-g','-fno-inline','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-fno-omit-frame-pointer','-Werror=incompatible-pointer-types','-Werror=implicit-function-declaration']+[str(x) for x in units]+[str(test),'-Wl,--gc-sections','-o',str(w/'test')];v.command_run(cmd,w,'compile',120);v.command_run([str(w/'test')],w,'run',60);s=(w/'run.log').read_text();m=re.fullmatch(r'ORIGINAL_ROLE_PARSE calls=(\d+) oversized_success_preserved=(\d+) binary_string_accepted=(\d+) whole_connection_input_frames=checked\n',s);assert m;v.write_json(w/'result.json',{'passed':True,'source_cases':int(m[1]),'oversized_success_preserved':int(m[2]),'binary_string_accepted':int(m[3]),'original_full_units':[str(x) for x in units],'qualification':'Original ASN.1 helpers and host memcpy. Short-form and 0/1-byte inputs; full connection/input frames. No selected helper or backend replacements.'});print(s,end='')
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
