"""Original MQTT lifecycle bodies and exact extracted TLS session bodies: native complete-byte oracles."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v;import inventory
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();profile=run/'mqtt_sn__mqtt_sn_client.c';src=profile/'native-command.txt';jobs=[];extra={pathlib.Path(__file__),run/'run-inputs.json',src,profile/'config/net_config.h'}
s=(r.parent/'CycloneSSL/tls/tls.c').read_text();helper=w/'tls_session.c';bodies=[]
for fn in ['tlsInitSessionState','tlsFreeSessionState']:
 f=next(x for x in inventory.definitions(s) if x['name']==fn);body=s[f['body_start']:f['end']];bodies+=[('error_t ' if fn=='tlsInitSessionState' else 'void ')+fn+'(TlsSessionState *session)\n{'+body];assert v.verify.tokens(bodies[-1].split('{',1)[1])==v.verify.tokens(body)
helper.write_text('#include "core/net.h"\n#include "tls/tls.h"\n'+'\n'.join(bodies)+'\n');extra.add(helper)
cases=[('init',m) for m in ['null','normal','readonly','one_past','output_alias']]+[('init-null',None),('deinit-null',None)]+[('deinit',p) for p in [0,1,2,3,2147483647,2147483648,4294967295]]
for mode,protocol in cases:
 tag=mode+'-'+str(protocol);d=w/tag;d.mkdir();c=d/'control.c';body=''
 if mode=='init-null':body='assert(mqttSnClientInit(NULL)==ERROR_INVALID_PARAMETER);'
 elif mode=='deinit-null':body='mqttSnClientDeinit(NULL);'
 else:
  body='for(unsigned pattern=0;pattern<256;pattern++){struct { unsigned char before[16];MqttSnClientContext c;unsigned char after[16];} object;memset(&object,(int)pattern,sizeof(object));MqttSnClientContext *p=&object.c;'
  if mode=='init':
   values={'null':'NULL','normal':'&defaultContext','readonly':'(NetContext*)&readonlyContext','one_past':'&defaultContext+1','output_alias':'(NetContext*)p'}
   body+='NetContext defaultContext;static const NetContext readonlyContext={0};NetContext *expectedDefault='+values[protocol]+';netDefaultContext=expectedDefault;'
   body+='assert(mqttSnClientInit(p)==NO_ERROR);MqttSnClientContext expected;memset(&expected,0,sizeof(expected));expected.netContext=expectedDefault;assert(netDefaultContext==expectedDefault);expected.transportProtocol=MQTT_SN_TRANSPORT_PROTOCOL_UDP;expected.keepAlive=MQTT_SN_CLIENT_DEFAULT_KEEP_ALIVE;expected.timeout=MQTT_SN_CLIENT_DEFAULT_TIMEOUT;expected.state=MQTT_SN_CLIENT_STATE_DISCONNECTED;expected.msgId=0;'
  else:
   body+='p->transportProtocol=(MqttSnTransportProtocol)'+str(protocol)+'U;'
   body+='p->socket=NULL;'
   if protocol==2:body+='p->dtlsContext=NULL;'
   body+='p->dtlsSession.ticket=NULL;p->dtlsSession.ticketAlpn=NULL;p->dtlsSession.serverName=NULL;mqttSnClientDeinit(p);MqttSnClientContext expected;memset(&expected,0,sizeof(expected));'
  body+='assert(memcmp(p,&expected,sizeof(expected))==0);for(unsigned i=0;i<16;i++){assert(object.before[i]==pattern);assert(object.after[i]==pattern);}}'
 c.write_text('#include "core/net.c"\n#undef TRACE_LEVEL\n#include "mqtt_sn/mqtt_sn_client.c"\n#include "mqtt_sn/mqtt_sn_client_transport.c"\n#include "'+str(helper)+'"\n#include "'+str(r.parent/'CycloneCRYPTO/core/crypto_mem.c')+'"\n#include <assert.h>\nint main(void){'+body+'return 0;}\n');a=shlex.split(src.read_text());a.remove('-fsyntax-only');a[-1]=str(c);a+=['-O3','-flto','-finline-limit=10000','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Werror=implicit-function-declaration','-Wl,--gc-sections','-o',str(d/'control')];jobs.append((mode,protocol,d,a));extra.add(c)
before=v.inputs(extra);v.write_json(w/'inputs-before.json',before);results=[]
try:
 for mode,protocol,d,a in jobs:
  row={'mode':mode,'protocol':protocol,'source_cases':1 if mode.endswith('null') else 256}
  try:
   v.command_run(a,d,'compile');v.command_run([str(d/'control')],d,'run');v.command_run(['nm','-u',str(d/'control')],d,'undefined');assert not re.search(r'\b(mqtt|socket|tls|webSocket|osGetSystemTime)',(d/'undefined.log').read_text());row['passed']=True
  except RuntimeError as e:row.update(passed=False,error=str(e))
  results.append(row);print(mode,protocol,row['passed'],flush=True)
 v.write_json(w/'result.json',{'fixtures':results,'all_passed':all(x['passed'] for x in results),'source_case_count':sum(x['source_cases'] for x in results),'original_target_bodies':True,'exact_tls_body_tokens':True,'actual_volatile_memset_pointer':True,'helper_replacements':False,'scope':'Fourteen binaries; 256 byte patterns for five default-pointer shapes in init and seven resource-free cleanup protocols, plus two NULL cases. Actual private default-pointer getter included. Complete object byte oracle and adjacent canaries. O3/LTO can eliminate calls; counts source cases, not retained runtime calls.'})
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
