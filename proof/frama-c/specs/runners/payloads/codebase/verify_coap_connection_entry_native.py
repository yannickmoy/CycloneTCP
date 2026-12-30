"""Original CoAP connection entry bodies in resource-free non-DTLS scopes."""
import argparse,pathlib,json,sys,shlex,re,subprocess
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v;import inventory
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();profile=run/'coap__coap_client.c';prefix='#include "core/net.h"\n#include "coap/coap_client.h"\n#include "coap/coap_client_transport.h"\n';mapping={'coap/coap_client.c':['coapClientConnect','coapClientDisconnect'],'coap/coap_client_transport.c':['coapClientShutdownConnection','coapClientCloseConnection']};units=[];audit=[];cmd=shlex.split((profile/'native-command.txt').read_text());an=list(cmd);an.remove('-fsyntax-only');an[1:1]=['-E','-P']
for src,names in mapping.items():
 s=(r/src).read_text();parts=[]
 for name in names:
  f=next(x for x in inventory.definitions(s) if x['name']==name);parts.append(s[f['start']:f['end']])
 unit=w/(pathlib.Path(src).stem+'.c');unit.write_text(prefix+'\n'.join(parts)+'\n');units.append(unit);an[-1]=src;old=subprocess.check_output(an,text=True);an[-1]=str(unit);new=subprocess.check_output(an,text=True)
 for name in names:
  f1=next(f for f in inventory.definitions(old) if f['name']==name);f2=next(f for f in inventory.definitions(new) if f['name']==name);assert v.verify.tokens(old[f1['start']:f1['end']])==v.verify.tokens(new[f2['start']:f2['end']]);audit.append(name)
units.append(r.parent/'Common/os_port_none.c');test=w/'test.c';test.write_text(prefix+r'''
#include <assert.h>
#include <stdlib.h>
#include <stdio.h>
#include <stdint.h>
#include <string.h>
_Static_assert(COAP_CLIENT_DTLS_SUPPORT==ENABLED && NET_RTOS_SUPPORT==DISABLED && sizeof(CoapClientState)==4 && sizeof(CoapTransportProtocol)==4,"recorded profile");
extern volatile systime_t systemTicks;
#define STOP(name) do {fputs("EXCLUDED " name "\n",stderr);abort();}while(0)
error_t coapClientOpenConnection(CoapClientContext *c){STOP("open");}
error_t coapClientEstablishConnection(CoapClientContext *c,const IpAddr *a,uint16_t p){STOP("establish");}
error_t coapClientWaitForDatagram(CoapClientContext *c,systime_t t){STOP("wait");}
error_t tlsShutdown(TlsContext *t){STOP("shutdown");}
void tlsFree(TlsContext *t){STOP("tlsfree");}
void socketClose(Socket *s){STOP("close");}
static unsigned long cases;
static void check(uint32_t state,uint32_t protocol,uint32_t tick,uint16_t port){
 struct {uint32_t left;CoapClientContext c;uint32_t right;} box,want;
 IpAddr addr,oldaddr;memset(&addr,(unsigned char)tick,sizeof addr);memcpy(&oldaddr,&addr,sizeof addr);
 assert(state>=2 && protocol!=COAP_TRANSPORT_PROTOCOL_DTLS);
 memset(&box,(unsigned char)tick,sizeof box);box.left=tick;box.right=~tick;box.c.state=(CoapClientState)state;box.c.transportProtocol=(CoapTransportProtocol)protocol;box.c.socket=NULL;memcpy(&want,&box,sizeof box);systemTicks=tick;
 error_t e=coapClientConnect(&box.c,&addr,port);assert(e==(state==COAP_CLIENT_STATE_CONNECTED?NO_ERROR:ERROR_WRONG_STATE));if(state!=COAP_CLIENT_STATE_CONNECTED)want.c.state=COAP_CLIENT_STATE_DISCONNECTED;assert(!memcmp(&box,&want,sizeof box));assert(!memcmp(&addr,&oldaddr,sizeof addr));assert(systemTicks==tick);cases++;
 memcpy(&box,&want,sizeof box);box.c.state=(CoapClientState)(state-2);memcpy(&want,&box,sizeof box);want.c.state=COAP_CLIENT_STATE_DISCONNECTED;assert(coapClientDisconnect(&box.c)==NO_ERROR);assert(!memcmp(&box,&want,sizeof box));assert(systemTicks==tick);cases++;
 coapClientCloseConnection(&box.c);assert(!memcmp(&box,&want,sizeof box));cases++;
 assert(coapClientShutdownConnection(&box.c)==NO_ERROR);assert(!memcmp(&box,&want,sizeof box));cases++;
}
int main(int argc,char **argv){
 if(argc==2){unsigned k=(unsigned)atoi(argv[1]);CoapClientContext c={0};IpAddr a={0};TlsContext t;Socket s;
 switch(k){case 0:coapClientOpenConnection(NULL);break;case 1:coapClientEstablishConnection(NULL,NULL,0);break;case 2:coapClientWaitForDatagram(NULL,0);break;case 3:tlsShutdown(NULL);break;case 4:tlsFree(NULL);break;case 5:socketClose(NULL);break;
 case 6:c.state=COAP_CLIENT_STATE_DISCONNECTED;coapClientConnect(&c,&a,0);break;case 7:c.state=COAP_CLIENT_STATE_CONNECTING;coapClientConnect(&c,&a,0);break;
 case 8:c.state=COAP_CLIENT_STATE_CONNECTED;c.transportProtocol=COAP_TRANSPORT_PROTOCOL_DTLS;c.dtlsContext=&t;coapClientDisconnect(&c);break;
 case 9:c.transportProtocol=COAP_TRANSPORT_PROTOCOL_DTLS;c.dtlsContext=&t;coapClientCloseConnection(&c);break;
 case 10:c.transportProtocol=COAP_TRANSPORT_PROTOCOL_UDP;c.socket=&s;coapClientCloseConnection(&c);break;
 }return 9;}
 CoapClientContext c;IpAddr addr;assert(coapClientConnect(NULL,NULL,0)==ERROR_INVALID_PARAMETER);assert(coapClientConnect(NULL,&addr,65535)==ERROR_INVALID_PARAMETER);assert(coapClientConnect(&c,NULL,1)==ERROR_INVALID_PARAMETER);assert(coapClientDisconnect(NULL)==ERROR_INVALID_PARAMETER);cases+=4;
 static const CoapClientContext ro={.state=COAP_CLIENT_STATE_CONNECTED,.transportProtocol=COAP_TRANSPORT_PROTOCOL_UDP,.socket=NULL};systemTicks=0xffffffffU;assert(coapClientConnect((CoapClientContext*)&ro,&addr,0)==NO_ERROR);assert(coapClientShutdownConnection((CoapClientContext*)&ro)==NO_ERROR);coapClientCloseConnection((CoapClientContext*)&ro);cases+=3;
 for(uint32_t x=0;x<65536;x++){check(x+2,1,x,(uint16_t)x);check(0x80000000U|x,0xffff0000U|x,~x,(uint16_t)~x);check(0xffff0000U|x,x==2?3:x,x<<16,(uint16_t)x);}
 printf("ORIGINAL_COAP_ENTRY calls=%lu whole_frame=checked clock=checked\n",cases);return 0;
}
''')
v.write_json(w/'source-audit.json',{'original_bodies':audit,'full_original_os_port':True,'excluded_backends':['open','establish','wait','shutdown','tlsfree','close']});extra={pathlib.Path(__file__),test,run/'run-inputs.json',profile/'native-command.txt',profile/'config/net_config.h'}|set(units);before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
try:
 cmd.remove('-fsyntax-only');cmd=cmd[:-1]+['-O1','-g','-fno-inline','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-fno-omit-frame-pointer','-Werror=incompatible-pointer-types','-Werror=implicit-function-declaration']+[str(x) for x in units]+[str(test),'-Wl,--gc-sections','-o',str(w/'test')];v.command_run(cmd,w,'compile',120);rows=[];cases=0;labels=['open','establish','wait','shutdown','tlsfree','close','open','establish','shutdown','tlsfree','close']
 for label,argv in [('run',[str(w/'test')])]+[('control-'+str(i),[str(w/'test'),str(i)]) for i in range(len(labels))]:
  cp=subprocess.run(argv,capture_output=True,text=True,timeout=60);(w/(label+'.log')).write_text(cp.stdout+cp.stderr)
  if label=='run':
   m=re.fullmatch(r'ORIGINAL_COAP_ENTRY calls=(\d+) whole_frame=checked clock=checked\n',cp.stdout);ok=cp.returncode==0 and bool(m) and not cp.stderr;cases=int(m[1]) if m else 0
  else:ok=cp.returncode==-6 and 'EXCLUDED '+labels[int(label.split('-')[1])] in cp.stderr
  row={'case':label,'exit_code':cp.returncode,'expectation_met':ok};rows.append(row);print(row,flush=True);assert ok
 v.write_json(w/'result.json',{'all_passed':True,'source_cases':cases,'results':rows})
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
