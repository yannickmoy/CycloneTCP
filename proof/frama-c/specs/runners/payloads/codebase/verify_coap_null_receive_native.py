"""Original CoAP NULL-socket wait/receive pipeline, profile-specific native checks."""
import argparse,pathlib,json,sys,shlex,re,subprocess
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v;import inventory
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);p.add_argument('--profile',choices=['coap_client','coap_client_misc'],default='coap_client');args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();profile=run/('coap__'+args.profile+'.c');prefix='#define TRACE_LEVEL COAP_TRACE_LEVEL\n#include "core/net.h"\n#include "core/socket_misc.h"\n#include "core/tcp.h"\n#include "core/udp.h"\n#include "core/raw_socket.h"\n#include "coap/coap_client.h"\n#include "coap/coap_client_misc.h"\n#include "coap/coap_client_transport.h"\n#include "coap/coap_debug.h"\n#include "tls/tls.h"\n#include "debug.h"\n';mapping={'coap/coap_client.c':['coapClientTask'],'coap/coap_client_misc.c':['coapClientProcessEvents'],'coap/coap_client_transport.c':['coapClientWaitForDatagram','coapClientReceiveDatagram'],'core/socket.c':['socketPoll','socketReceive','socketReceiveFrom']};units=[];audit=[];cmd=shlex.split((profile/'native-command.txt').read_text());an=list(cmd);an.remove('-fsyntax-only');an[1:1]=['-E','-P']
for src,names in mapping.items():
 s=(r/src).read_text();parts=[]
 for name in names:
  f=next(x for x in inventory.definitions(s) if x['name']==name);parts.append(s[f['start']:f['end']])
 unit=w/(pathlib.Path(src).stem+'.c');pre=s[:s.index('\n};')+3] if src=='core/socket.c' else prefix;unit.write_text(pre+'\n'+'\n'.join(parts)+'\n');units.append(unit);an[-1]=src;old=subprocess.check_output(an,text=True);an[-1]=str(unit);new=subprocess.check_output(an,text=True)
 for name in names:
  f1=next(f for f in inventory.definitions(old) if f['name']==name);f2=next(f for f in inventory.definitions(new) if f['name']==name);assert v.verify.tokens(old[f1['start']:f1['end']])==v.verify.tokens(new[f2['start']:f2['end']]),name;audit.append(name)
backends={'core/socket_misc.c':['socketRegisterEvents','socketUnregisterEvents','socketGetEvents'],'core/net.c':['netLock','netUnlock'],'core/tcp.c':['tcpReceive'],'core/udp.c':['udpReceiveDatagram'],'core/raw_socket.c':['rawSocketReceiveIpPacket','rawSocketReceiveEthPacket'],'coap/coap_message.c':['coapParseMessage'],'coap/coap_debug.c':['coapDumpMessage'],'coap/coap_client_misc.c':['coapClientMatchResponse','coapClientProcessResponse','coapClientRejectResponse','coapClientProcessRequestEvents'],'../CycloneSSL/tls/tls.c':['tlsIsRxReady','tlsRead','tlsSaveSessionState']};stub=[];direct=[];labels=[]
for src,names in backends.items():
 s=(r/src).read_text()
 for name in names:
  f=next(x for x in inventory.definitions(s) if x['name']==name);sig=s[f['start']:f['body_start']];stub.append(sig+' fputs("EXCLUDED '+name+'\\n",stderr); abort(); }\n');n=len(sig[sig.index('(')+1:sig.rfind(')')].split(','));direct.append('case '+str(len(labels))+': '+name+'('+','.join(['0']*n)+');return 9;');labels.append(name)
units += [r.parent/'Common/os_port_none.c',r.parent/'Common/cpu_endian.c'];test=w/'test.c';test.write_text(prefix+r'''
#include <assert.h>
#include <stdlib.h>
#include <stdio.h>
#include <stdint.h>
#include <string.h>
_Static_assert(NET_RTOS_SUPPORT==DISABLED && sizeof(size_t)==8,"recorded profile");
extern volatile systime_t systemTicks;
'''+''.join(stub)+r'''
static unsigned long cases;
static void check(uint32_t x,uint32_t protocol,uint32_t event,size_t size){
 struct {uint32_t left;CoapClientContext c;uint32_t right;} box,want,original;
 assert(protocol!=COAP_TRANSPORT_PROTOCOL_DTLS);memset(&box,(unsigned char)x,sizeof box);box.left=x;box.right=~x;box.c.transportProtocol=(CoapTransportProtocol)protocol;box.c.socket=NULL;box.c.event=event;memcpy(&original,&box,sizeof box);memcpy(&want,&box,sizeof box);want.c.event=0;systemTicks=x;
 assert(coapClientWaitForDatagram(&box.c,~x)==(event?ERROR_WAIT_CANCELED:ERROR_TIMEOUT));assert(!memcmp(&box,&want,sizeof box));assert(systemTicks==x);cases++;
 memcpy(&box,&original,sizeof box);want.c.response.length=0;assert(coapClientProcessEvents(&box.c,~x)==ERROR_INVALID_PARAMETER);assert(!memcmp(&box,&want,sizeof box));assert(systemTicks==x);cases++;
 memcpy(&box,&original,sizeof box);assert(coapClientTask(&box.c,~x)==ERROR_INVALID_PARAMETER);assert(!memcmp(&box,&want,sizeof box));assert(systemTicks==x);cases++;
 memcpy(&box,&original,sizeof box);memcpy(&want,&original,sizeof box);struct {size_t a,n,z;} out={0x1357,(size_t)~x,0x2468};unsigned char bytes[8],oldbytes[8];memset(bytes,(unsigned char)x,sizeof bytes);memcpy(oldbytes,bytes,sizeof bytes);void *data=x%3==0?NULL:x%3==1?bytes:bytes+sizeof bytes;
 assert(coapClientReceiveDatagram(&box.c,data,size,&out.n)==ERROR_INVALID_PARAMETER);assert(out.a==0x1357 && out.n==0 && out.z==0x2468);assert(!memcmp(bytes,oldbytes,sizeof bytes));assert(!memcmp(&box,&want,sizeof box));cases++;
 want.c.response.length=0;assert(coapClientReceiveDatagram(&box.c,&box.c.response.length,size,&box.c.response.length)==ERROR_INVALID_PARAMETER);assert(!memcmp(&box,&want,sizeof box));cases++;
}
int main(int argc,char **argv){
 if(argc==2){unsigned k=(unsigned)atoi(argv[1]);CoapClientContext c={0};Socket socket={0};size_t n;char data;c.transportProtocol=COAP_TRANSPORT_PROTOCOL_UDP;switch(k){
'''+''.join(direct)+r'''
 case 100:c.socket=&socket;return coapClientWaitForDatagram(&c,0);
 case 101:c.socket=&socket;return coapClientReceiveDatagram(&c,NULL,0,&n);
#if COAP_CLIENT_DTLS_SUPPORT==ENABLED
 case 102:c.transportProtocol=COAP_TRANSPORT_PROTOCOL_DTLS;return coapClientWaitForDatagram(&c,0);
 case 103:c.transportProtocol=COAP_TRANSPORT_PROTOCOL_DTLS;return coapClientReceiveDatagram(&c,NULL,0,&n);
#endif
 default:if(k>=200 && k<204)return coapClientReceiveDatagram(&c,(k&1)?NULL:&data,(k&2)?SIZE_MAX:0,NULL);return 9;}}
 assert(coapClientTask(NULL,0xffffffffU)==ERROR_INVALID_PARAMETER);cases++;
 static const CoapClientContext ro={.socket=NULL,.transportProtocol=COAP_TRANSPORT_PROTOCOL_UDP};size_t n;assert(coapClientReceiveDatagram((CoapClientContext*)&ro,NULL,SIZE_MAX,&n)==ERROR_INVALID_PARAMETER && n==0);cases++;
 for(uint32_t x=0;x<65536;x++){check(x,x==2?3:x,0,0);check(x<<16,0xffff0000U|x,x,SIZE_MAX);check(~x,1,0x80000000U|x,SIZE_MAX-1);}
 printf("ORIGINAL_COAP_NULL calls=%lu dtls=%d whole_frames=checked\n",cases,COAP_CLIENT_DTLS_SUPPORT==ENABLED);return 0;
}
''')
v.write_json(w/'source-audit.json',{'original_bodies':audit,'full_original_os_port':True,'original_socket_default_constant':True,'excluded_backends':labels,'profile':args.profile});extra={pathlib.Path(__file__),test,run/'run-inputs.json',profile/'native-command.txt',profile/'config/net_config.h'}|set(units);before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
try:
 cmd.remove('-fsyntax-only');cmd=cmd[:-1]+['-O1','-g','-fno-inline','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-fno-omit-frame-pointer','-Werror=incompatible-pointer-types','-Werror=implicit-function-declaration']+[str(x) for x in units]+[str(test),'-Wl,--gc-sections','-o',str(w/'test')];v.command_run(cmd,w,'compile',120);rows=[];cp=subprocess.run([str(w/'test')],capture_output=True,text=True,timeout=60);(w/'run.log').write_text(cp.stdout+cp.stderr);m=re.fullmatch(r'ORIGINAL_COAP_NULL calls=(\d+) dtls=([01]) whole_frames=checked\n',cp.stdout);assert cp.returncode==0 and m and not cp.stderr;cases=int(m[1]);dtls=bool(int(m[2]));rows.append({'case':'run','exit_code':0,'expectation_met':True});print(rows[-1],flush=True)
 checks=[(i,name) for i,name in enumerate(labels)]+[(100,'socketRegisterEvents'),(101,'netLock')]+([(102,'tlsIsRxReady'),(103,'tlsRead')] if dtls else [])+[(200+i,'null-output') for i in range(4)]
 for index,label in checks:
  cp=subprocess.run([str(w/'test'),str(index)],capture_output=True,text=True,timeout=30);(w/('control-'+str(index)+'.log')).write_text(cp.stdout+cp.stderr);ok=(cp.returncode!=0 and 'store to null pointer' in cp.stderr) if label=='null-output' else (cp.returncode==-6 and 'EXCLUDED '+label in cp.stderr);row={'case':str(index)+'-'+label,'exit_code':cp.returncode,'expectation_met':ok};rows.append(row);print(row,flush=True);assert ok
 v.write_json(w/'result.json',{'all_passed':True,'source_cases':cases,'dtls_enabled':dtls,'results':rows,'qualification':'NULL output controls are outside the required writable-output contract; they do not establish an in-scope defect.'})
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
