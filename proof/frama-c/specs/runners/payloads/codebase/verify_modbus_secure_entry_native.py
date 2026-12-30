"""Original secure entry checks with abort controls for excluded handshake and callbacks."""
import argparse,pathlib,json,sys,shlex,re,subprocess
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v;import inventory
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);a=p.parse_args();run=a.run.resolve();w=a.out.resolve();w.mkdir();profile=run/'modbus__modbus_server_security.c';test=w/'test.c';fn='modbusServerEstablishSecureConnection';tls=r.parent/'CycloneSSL/tls/tls.c'
prefix='#include "core/net.h"\n#include "modbus/modbus_server.h"\n#include "modbus/modbus_server_security.h"\n#include "tls/tls_handshake.h"\n#include "tls/tls_misc.h"\n'
s=tls.read_text();f=next(x for x in inventory.definitions(s) if x['name']=='tlsConnect');helper=w/'tls_connect.c';helper.write_text(prefix+s[f['start']:f['end']]+'\n')
test.write_text(prefix+r'''
#include <assert.h>
#include <stdlib.h>
#include <stdio.h>
#include <stdint.h>
#include <string.h>
_Static_assert(MODBUS_SERVER_TLS_SUPPORT==ENABLED && DTLS_SUPPORT==DISABLED,"recorded profile");
error_t tlsPerformHandshake(TlsContext *t){abort();}
void tlsChangeState(TlsContext *t,TlsState state){abort();}
static error_t sendCallback(TlsSocketHandle h,const void *p,size_t n,size_t *w,uint_t f){abort();}
static error_t recvCallback(TlsSocketHandle h,void *p,size_t n,size_t *w,uint_t f){abort();}
static unsigned long cases;
static void check(uint32_t x,unsigned mode){
 ModbusClientConnection c,saved;TlsContext t,old;PrngAlgo algo,want;
 memset(&c,(unsigned char)x,sizeof c);memset(&t,(unsigned char)(x>>8),sizeof t);memset(&algo,0x3c,sizeof algo);
 c.tlsContext=mode?&t:NULL;
 if(mode)t.socketSendCallback=mode==1?NULL:sendCallback;
 if(mode>1)t.socketReceiveCallback=mode==2?NULL:recvCallback;
 if(mode>2)t.prngAlgo=mode==3?NULL:&algo;
 if(mode==4)t.prngContext=NULL;
 memcpy(&saved,&c,sizeof c);memcpy(&old,&t,sizeof t);memcpy(&want,&algo,sizeof algo);
 error_t e=modbusServerEstablishSecureConnection(&c);assert(e==(mode?ERROR_NOT_CONFIGURED:ERROR_INVALID_PARAMETER));assert(!memcmp(&c,&saved,sizeof c));assert(!memcmp(&t,&old,sizeof t));assert(!memcmp(&algo,&want,sizeof algo));cases++;
}
int main(int argc,char **argv){
 if(argc==2){switch(atoi(argv[1])){case 0:tlsPerformHandshake(NULL);break;case 1:tlsChangeState(NULL,0);break;case 2:sendCallback(NULL,NULL,0,NULL,0);break;case 3:recvCallback(NULL,NULL,0,NULL,0);break;}return 0;}
 if(argc==3){TlsContext t={0};ModbusClientConnection c={0};PrngAlgo algo={0};int state=0;c.tlsContext=&t;t.socketSendCallback=sendCallback;t.socketReceiveCallback=recvCallback;t.prngAlgo=&algo;t.prngContext=&state;(void)modbusServerEstablishSecureConnection(&c);return 0;}
 for(uint32_t i=0;i<65536;i++)for(unsigned mode=0;mode<5;mode++)check(i,mode);
 static const TlsContext t={.socketSendCallback=sendCallback,.socketReceiveCallback=recvCallback,.prngAlgo=NULL};static const ModbusClientConnection c={.tlsContext=(TlsContext*)&t};assert(modbusServerEstablishSecureConnection((ModbusClientConnection*)&c)==ERROR_NOT_CONFIGURED);cases++;
 printf("ORIGINAL_SECURE_ENTRY calls=%lu whole_connection_tls_algo_frames=checked readonly=1\n",cases);return 0;
}
''')
cmd=shlex.split((profile/'native-command.txt').read_text());an=list(cmd);an.remove('-fsyntax-only');an[1:1]=['-E','-P'];an[-1]=str(tls);x=subprocess.check_output(an,text=True);an[-1]=str(helper);y=subprocess.check_output(an,text=True);f1=next(f for f in inventory.definitions(x) if f['name']=='tlsConnect');f2=next(f for f in inventory.definitions(y) if f['name']=='tlsConnect');assert v.verify.tokens(x[f1['start']:f1['end']])==v.verify.tokens(y[f2['start']:f2['end']]);v.write_json(w/'source-audit.json',{'original_tls_connect_body':True,'original_complete_server_security_unit':True})
units=[r/'modbus/modbus_server_security.c',helper];extra={pathlib.Path(__file__),test,run/'run-inputs.json',profile/'native-command.txt',profile/'config/net_config.h'}|set(units);before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
try:
 cmd[0]='gcc';cmd.remove('-fsyntax-only');cmd=cmd[:-1]+['-O1','-g','-fno-inline','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-fno-omit-frame-pointer','-Werror=incompatible-pointer-types','-Werror=implicit-function-declaration']+[str(x) for x in units]+[str(test),'-Wl,--gc-sections','-o',str(w/'test')];v.command_run(cmd,w,'compile',120);rows=[];cases=0
 for label,argv in [('run',[str(w/'test')])]+[('backend-'+str(i),[str(w/'test'),str(i)]) for i in range(4)]+[('outside-handshake',[str(w/'test'),'outside','1'])]:
  v.write_json(w/(label+'.json'),argv);cp=subprocess.run(argv,capture_output=True,text=True,timeout=60);(w/(label+'.log')).write_text(cp.stdout+cp.stderr)
  if label=='run':
   m=re.fullmatch(r'ORIGINAL_SECURE_ENTRY calls=(\d+) whole_connection_tls_algo_frames=checked readonly=1\n',cp.stdout);ok=cp.returncode==0 and bool(m) and not cp.stderr;cases=int(m[1]) if m else 0
  else:ok=cp.returncode==-6
  row={'case':label,'exit_code':cp.returncode,'expectation_met':ok};rows.append(row);print(row,flush=True);assert ok
 v.write_json(w/'result.json',{'all_passed':True,'source_cases':cases,'results':rows,'qualification':'Original complete Modbus security unit and original tlsConnect body; excluded handshake/state/callback backends abort with direct/path controls. Fully initialized native byte patterns.'})
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
