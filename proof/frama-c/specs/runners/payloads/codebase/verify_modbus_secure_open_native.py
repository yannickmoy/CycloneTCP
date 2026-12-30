"""Original secure opener and TLS setup; explicit malloc failure injection."""
import argparse,pathlib,json,sys,shlex,re,subprocess
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v;import inventory
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();profile=run/'modbus__modbus_server_security.c';fn='modbusServerOpenSecureConnection';source=r/'modbus/modbus_server_security.c';prefix='#include "core/net.h"\n#include "modbus/modbus_server.h"\n#include "modbus/modbus_server_security.h"\n';s=source.read_text();f=next(x for x in inventory.definitions(s) if x['name']==fn);unit=w/'opener.c';unit.write_text(prefix+'error_t modbusServerParseCertificate(TlsContext *,const X509CertInfo *,uint_t,void *);\n'+s[f['start']:f['end']]+'\n');test=w/'test.c'
test.write_text(prefix+r'''
#include <assert.h>
#include <stdlib.h>
#include <stdio.h>
#include <stdint.h>
#include <string.h>
_Static_assert(MODBUS_SERVER_TLS_SUPPORT==ENABLED && TLS_MIN_VERSION==TLS_VERSION_1_2 && TLS_MAX_VERSION==TLS_VERSION_1_3 && TLS_TICKET_SUPPORT==DISABLED && DTLS_SUPPORT==DISABLED && NET_RTOS_SUPPORT==DISABLED,"recorded profile");
void *__real_malloc(size_t n);void __real_free(void *p);
static unsigned fail,attempts,live,freed,callbackCalls;static void *allocated;static error_t callbackError;static ModbusClientConnection *expectedConnection;
static unsigned long cases;
void *__wrap_malloc(size_t n){assert(n==sizeof(TlsContext));attempts++;if(fail)return NULL;assert(!live);allocated=__real_malloc(n);assert(allocated);live++;memset(allocated,0xa5,n);return allocated;}
void __wrap_free(void *p){if(p){assert(live==1 && p==allocated);live--;freed++;__real_free(p);}}
error_t socketSend(Socket *s,const void *p,size_t n,size_t *written,uint_t flags){fputs("EXCLUDED socketSend\n",stderr);abort();}
error_t socketReceive(Socket *s,void *p,size_t n,size_t *received,uint_t flags){fputs("EXCLUDED socketReceive\n",stderr);abort();}
error_t modbusServerParseCertificate(TlsContext *t,const X509CertInfo *c,uint_t path,void *param){fputs("EXCLUDED certificate\n",stderr);abort();}
static void fields(ModbusClientConnection *c,TlsContext *t){
 assert(t && c->tlsContext==t && t==allocated);
 assert(t->state==TLS_STATE_INIT && t->entity==TLS_CONNECTION_END_SERVER && t->transportProtocol==TLS_TRANSPORT_PROTOCOL_STREAM);
 assert(t->versionMin==TLS_VERSION_1_2 && t->versionMax==TLS_VERSION_1_3 && t->version==TLS_VERSION_1_2 && t->encryptionEngine[0].version==TLS_VERSION_1_2);
 assert(t->socketHandle==c->socket && t->socketSendCallback==(TlsSocketSendCallback)socketSend && t->socketReceiveCallback==(TlsSocketReceiveCallback)socketReceive);
 assert(t->certVerifyCallback==modbusServerParseCertificate && t->certVerifyParam==c);
 assert(t->txBufferMaxLen==MODBUS_SERVER_TLS_TX_BUFFER_SIZE && t->rxBufferMaxLen==MODBUS_SERVER_TLS_RX_BUFFER_SIZE);
 assert(t->txBufferSize==MODBUS_SERVER_TLS_TX_BUFFER_SIZE+sizeof(TlsRecord)+TLS_MAX_RECORD_OVERHEAD && t->rxBufferSize==MODBUS_SERVER_TLS_RX_BUFFER_SIZE+sizeof(TlsRecord)+TLS_MAX_RECORD_OVERHEAD);
 assert(t->clientAuthMode==TLS_CLIENT_AUTH_NONE && t->certChainValidation && t->certValidityCheck);
 assert(t->txBuffer==NULL && t->rxBuffer==NULL && t->prngAlgo==NULL && t->prngContext==NULL);
 assert(t->preferredGroup==TLS_GROUP_X25519);
 assert(t->dhContext.xa.data==NULL && t->dhContext.xa.size==0 && t->dhContext.xa.sign==1);
 assert(t->peerRsaPublicKey.n.data==NULL && t->peerRsaPublicKey.n.size==0 && t->peerRsaPublicKey.n.sign==1);
 assert(t->ecdhContext.curve==NULL && t->ecdhContext.da.slot==-1 && t->peerEcPublicKey.curve==NULL);
}
static error_t callback(ModbusClientConnection *c,TlsContext *t){assert(c==expectedConnection);fields(c,t);callbackCalls++;return callbackError;}
static void check(uint32_t x,unsigned mode,error_t ce){
 struct {uint32_t left;ModbusClientConnection c;uint32_t right;} box,want;
 ModbusServerContext server,before;Socket socket;memset(&socket,(unsigned char)x,sizeof socket);
 memset(&box,(unsigned char)x,sizeof box);box.left=x;box.right=~x;box.c.socket=(mode&1)?&socket:NULL;
 memset(&server,(unsigned char)(x>>8),sizeof server);server.tlsInitCallback=(mode&4)?callback:NULL;
 memcpy(&want,&box,sizeof box);memcpy(&before,&server,sizeof server);
 fail=(mode>>1)&1;attempts=freed=callbackCalls=0;assert(!live);allocated=NULL;callbackError=ce;expectedConnection=&box.c;
 error_t e=modbusServerOpenSecureConnection(&server,&box.c);assert(attempts==1 && !freed);
 if(fail){assert(e==ERROR_OPEN_FAILED && box.c.tlsContext==NULL && !live && !callbackCalls);}
 else {fields(&box.c,box.c.tlsContext);assert(e==((mode&4)?ce:NO_ERROR));assert(callbackCalls==((mode&4)?1:0));assert(live==1);}
 want.c.tlsContext=box.c.tlsContext;assert(!memcmp(&box,&want,sizeof box));assert(!memcmp(&server,&before,sizeof server));
 unsigned char bytes[sizeof socket];memset(bytes,(unsigned char)x,sizeof bytes);assert(!memcmp(&socket,bytes,sizeof socket));
 if(!fail){__wrap_free(box.c.tlsContext);assert(freed==1 && !live);}cases++;
}
int main(int argc,char **argv){
 if(argc==2){unsigned n=(unsigned)atoi(argv[1]);if(n==0)socketSend(NULL,NULL,0,NULL,0);else if(n==1)socketReceive(NULL,NULL,0,NULL,0);else modbusServerParseCertificate(NULL,NULL,0,NULL);return 9;}
 for(uint32_t x=0;x<16384;x++)for(unsigned mode=0;mode<8;mode++)check((x<<16)|x,mode,(error_t)(x%3==0?0:x%3==1?0x80000000U+x:0x7fffffffU-x));
 printf("ORIGINAL_SECURE_OPEN calls=%lu allocation_success_and_failure=checked frame=checked callbacks=checked\n",cases);return 0;
}
''')
cmd=shlex.split((profile/'native-command.txt').read_text());an=list(cmd);an.remove('-fsyntax-only');an[1:1]=['-E','-P'];an[-1]=str(source);old=subprocess.check_output(an,text=True);an[-1]=str(unit);new=subprocess.check_output(an,text=True)
f1=next(f for f in inventory.definitions(old) if f['name']==fn);f2=next(f for f in inventory.definitions(new) if f['name']==fn);assert v.verify.tokens(old[f1['start']:f1['end']])==v.verify.tokens(new[f2['start']:f2['end']])
ssl=r.parent/'CycloneSSL';crypto=r.parent/'CycloneCRYPTO';units=[unit,r.parent/'Common/os_port_none.c']+[ssl/x for x in ['tls/tls.c','tls13/tls13_misc.c','tls/tls_misc.c']]+[crypto/x for x in ['pkc/dh.c','pkc/rsa.c','mpi/mpi.c','ecc/ecdh.c','ecc/ec.c','ecc/ec_misc.c','ecc/ec_curves.c','core/crypto_mem.c','encoding/oid.c']]
v.write_json(w/'source-audit.json',{'original_selected_bodies':[fn],'original_full_units':[str(x) for x in units[1:]],'excluded_backends':['socketSend','socketReceive','modbusServerParseCertificate'],'libc_instrumentation':['malloc','free']})
extra={pathlib.Path(__file__),test,run/'run-inputs.json',profile/'native-command.txt',profile/'config/net_config.h'}|set(units);before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
try:
 cmd.remove('-fsyntax-only');cmd=cmd[:-1]+['-O1','-g','-fno-inline','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-fno-omit-frame-pointer','-Werror=incompatible-pointer-types','-Werror=implicit-function-declaration']+[str(x) for x in units]+[str(test),'-Wl,--gc-sections','-Wl,--wrap=malloc','-Wl,--wrap=free','-o',str(w/'test')];v.command_run(cmd,w,'compile',120);rows=[];cases=0
 for label,argv in [('run',[str(w/'test')])]+[('excluded-'+str(i),[str(w/'test'),str(i)]) for i in range(3)]:
  cp=subprocess.run(argv,capture_output=True,text=True,timeout=60);(w/(label+'.log')).write_text(cp.stdout+cp.stderr)
  if label=='run':
   m=re.fullmatch(r'ORIGINAL_SECURE_OPEN calls=(\d+) allocation_success_and_failure=checked frame=checked callbacks=checked\n',cp.stdout);ok=cp.returncode==0 and bool(m) and not cp.stderr;cases=int(m[1]) if m else 0
  else:ok=cp.returncode==-6 and 'EXCLUDED '+['socketSend','socketReceive','certificate'][int(label[-1])] in cp.stderr
  row={'case':label,'exit_code':cp.returncode,'expectation_met':ok};rows.append(row);print(row,flush=True);assert ok
 v.write_json(w/'result.json',{'all_passed':True,'source_cases':cases,'results':rows,'qualification':'Original selected opener and full original TLS/initialization units. malloc/free wrapped for tracked success and explicit failure. Callback tests supplement the callback-free formal scope. No cryptographic operations invoked.'})
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
