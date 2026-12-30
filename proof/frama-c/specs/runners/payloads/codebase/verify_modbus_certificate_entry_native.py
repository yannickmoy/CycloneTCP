"""Original certificate callback, with explicit controls for excluded extension parsing."""
import argparse,pathlib,json,sys,shlex,subprocess,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v;import inventory
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);a=p.parse_args();run=a.run.resolve();w=a.out.resolve();w.mkdir();profile=run/'modbus__modbus_server_security.c';test=w/'test.c'
s=(r/'modbus/modbus_server_security.c').read_text();f=next(x for x in inventory.definitions(s) if x['name']=='modbusServerParseCertificate');prototype=s[f['start']:f['body_start']-1].strip()+';\n';stubs=[]
for src,name in [('../CycloneCRYPTO/pkix/x509_cert_ext_parse.c','x509ParseExtension'),('../CycloneCRYPTO/encoding/oid.c','oidComp')]:
 s=(r/src).read_text();f=next(x for x in inventory.definitions(s) if x['name']==name);stubs.append(s[f['start']:f['body_start']-1].strip()+'{abort();}\n')
test.write_text(r'''
#include "modbus/modbus_server.h"
#include "modbus/modbus_server_security.h"
#include <assert.h>
#include <string.h>
#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>
_Static_assert(MODBUS_SERVER_TLS_SUPPORT==ENABLED,"recorded profile");
'''+prototype+''.join(stubs)+r'''
static unsigned long cases;
static void check(uint32_t depth,unsigned mode){
 X509CertInfo cert,saved;ModbusClientConnection c,want;TlsContext t,old;uint8_t data=0x5a;
 memset(&cert,0xa5,sizeof cert);memset(&c,0x71,sizeof c);memset(&t,0x3c,sizeof t);
 if(depth==0){cert.tbsCert.extensions.raw.length=0;cert.tbsCert.extensions.raw.value=mode==0?NULL:mode==1?&data:&data+1;}
 memcpy(&saved,&cert,sizeof cert);memcpy(&want,&c,sizeof c);memcpy(&old,&t,sizeof t);
 error_t e=modbusServerParseCertificate(&t,&cert,depth,&c);assert(e==ERROR_UNKNOWN_CA);assert(!memcmp(&cert,&saved,sizeof cert));assert(!memcmp(&c,&want,sizeof c));assert(!memcmp(&t,&old,sizeof t));assert(data==0x5a);cases++;
 if(depth!=0){assert(modbusServerParseCertificate(NULL,NULL,depth,NULL)==ERROR_UNKNOWN_CA);cases++;}
}
int main(int argc,char **argv){
 if(argc==2){if(atoi(argv[1])==1)x509ParseExtension(NULL,0,NULL,NULL);else oidComp(NULL,0,NULL,0);return 0;}
 if(argc==3){X509CertInfo cert={0};uint8_t data=0;cert.tbsCert.extensions.raw.value=&data;cert.tbsCert.extensions.raw.length=1;(void)modbusServerParseCertificate(NULL,&cert,0,NULL);return 0;}
 for(uint32_t x=0;x<65536;x++){uint32_t depths[]={x,0xffff0000U|x,0x80000000U|x,x<<16};for(unsigned j=0;j<4;j++)check(depths[j],0);for(unsigned mode=0;mode<3;mode++)check(0,mode);}
 static const X509CertInfo cert={0};static const ModbusClientConnection c={0};assert(modbusServerParseCertificate(NULL,&cert,0,(void*)&c)==ERROR_UNKNOWN_CA);cases++;
 printf("ORIGINAL_CERTIFICATE_ENTRY calls=%lu whole_certificate_connection_tls_frames=checked readonly=1\n",cases);return 0;
}
''')
units=[r/'modbus/modbus_server_security.c',r.parent/'CycloneCRYPTO/encoding/asn1.c'];extra={pathlib.Path(__file__),test,run/'run-inputs.json',profile/'native-command.txt',profile/'config/net_config.h'}|set(units);before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
try:
 cmd=shlex.split((profile/'native-command.txt').read_text());cmd[0]='gcc';cmd.remove('-fsyntax-only');cmd=cmd[:-1]+['-O1','-g','-fno-inline','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-fno-omit-frame-pointer','-Werror=incompatible-pointer-types','-Werror=implicit-function-declaration']+[str(x) for x in units]+[str(test),'-Wl,--gc-sections','-o',str(w/'test')];v.command_run(cmd,w,'compile',120);rows=[];cases=0
 for label,argv in [('run',[str(w/'test')]),('backend-extension',[str(w/'test'),'1']),('backend-oid',[str(w/'test'),'2']),('outside-leaf-extensions',[str(w/'test'),'outside','1'])]:
  v.write_json(w/(label+'.json'),argv);cp=subprocess.run(argv,capture_output=True,text=True,timeout=60);(w/(label+'.log')).write_text(cp.stdout+cp.stderr)
  if label=='run':
   m=re.fullmatch(r'ORIGINAL_CERTIFICATE_ENTRY calls=(\d+) whole_certificate_connection_tls_frames=checked readonly=1\n',cp.stdout);ok=cp.returncode==0 and bool(m) and not cp.stderr;cases=int(m[1]) if m else 0
  else:ok=cp.returncode==-6
  row={'case':label,'exit_code':cp.returncode,'expectation_met':ok};rows.append(row);print(row,flush=True);assert ok
 v.write_json(w/'result.json',{'all_passed':True,'source_cases':cases,'results':rows,'original_full_units':[str(x) for x in units],'qualification':'Original full Modbus security and ASN.1 units; excluded extension and OID helpers explicitly abort with direct/path controls. Nonleaf or empty leaf extensions only; native fields initialized.'})
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
