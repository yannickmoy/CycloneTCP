"""Original discovery state setters, clock and no-RTOS lock bodies."""
import argparse,pathlib,json,sys,shlex,re,subprocess
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
items={'dhcp':('dhcp/dhcp_client_misc.c','dhcp/dhcp_client.h','dhcpClientChangeState','DhcpClientContext','DhcpState'),'dhcpv6':('dhcpv6/dhcpv6_client_misc.c','dhcpv6/dhcpv6_client.h','dhcpv6ClientChangeState','Dhcpv6ClientContext','Dhcpv6State'),'mdns':('mdns/mdns_responder_misc.c','mdns/mdns_responder.h','mdnsResponderChangeState','MdnsResponderContext','MdnsState'),'dns_sd':('dns_sd/dns_sd_responder_misc.c','dns_sd/dns_sd_responder.h','dnsSdResponderChangeState','DnsSdResponderService','MdnsState')}
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();extra={pathlib.Path(__file__),run/'run-inputs.json'};jobs=[]
for name,(source,mainheader,fn,ctype,stype) in items.items():
 d=w/name;d.mkdir();profile=run/source.replace('/','__');native=profile/'native-command.txt';src=d/'entry.c';dns=name=='dns_sd'
 s='#include "core/net.h"\n#include "'+mainheader+'"\n#include "'+source[:-1]+'h"\n#include <assert.h>\n#include <string.h>\n#include <stdio.h>\n'
 s+='static unsigned observed;static '+ctype+' *expectedPointer;static systime_t expectedDelay;\nstatic void callback('+ctype+' *c,NetInterface *interface,'+stype+' state){assert(c==expectedPointer&&interface==NULL&&c->timestamp==systemTicks&&c->timeout==expectedDelay&&c->state==state&&c->retransmitCount==0);observed++;c->retransmitCount=42;}\n'
 s+='int main(void){\n _Static_assert(sizeof(systime_t)==4&&OS_SYSTICKS_TO_MS(123)==123,"clock profile");\n#if !defined(USE_NO_RTOS) || defined(__linux__) || defined(__FreeBSD__) || defined(_WIN32)\n#error Unsupported clock backend\n#endif\n unsigned long calls=0;\n'
 s+=' for(unsigned part=0;part<3;part++)for(uint32_t seed=0;seed<65536;seed++)for(unsigned mode=0;mode<4;mode++){uint32_t state=part==0?seed:part==1?(seed<<16)|seed:UINT32_MAX-seed;uint32_t tick=mode==0?0:mode==1?UINT32_MAX:mode==2?seed:(seed<<16)|seed;uint32_t delay=mode==0?UINT32_MAX:mode==1?0:mode==2?~seed:(seed<<16)|seed;\n'
 s+=' struct {unsigned char before[16];'+ctype+' c;unsigned char after[16];} x,expected;memset(&x,seed%256,sizeof x);'
 if dns:s+='static const DnsSdResponderContext owner={0};x.c.context=(DnsSdResponderContext*)&owner;'
 else:s+='x.c.stateChangeEvent=NULL;'
 s+='memcpy(&expected,&x,sizeof x);expected.c.timestamp=tick;expected.c.timeout=delay;expected.c.retransmitCount=0;expected.c.state=('+stype+')state;systemTicks=tick;'+fn+'(&x.c,('+stype+')state,delay);assert(memcmp(&x,&expected,sizeof x)==0&&systemTicks==tick&&observed==0);calls++;}\n'
 s+=' for(unsigned n=0;n<256;n++){'+ctype+' c={0};NetContext net={0};'
 if dns:s+='DnsSdResponderContext owner={0};c.context=&owner;owner.stateChangeEvent=callback;owner.netContext=&net;'
 else:s+='c.stateChangeEvent=callback;c.netContext=&net;'
 s+='expectedPointer=&c;expectedDelay=n*0x01010101U;systemTicks=~expectedDelay;unsigned before=observed;'+fn+'(&c,('+stype+')(n*0x01010101U),expectedDelay);assert(observed==before+1&&c.retransmitCount==42&&systemTicks==(uint32_t)~expectedDelay);}\n'
 s+='printf("absent=%lu callback=%u\\n",calls,observed);assert(calls==786432&&observed==256);return 0;}\n';src.write_text(s);cmd=shlex.split(native.read_text());cmd.remove('-fsyntax-only');cmd[-1]=str(src);cmd+=[source,'core/net.c',str(r.parent/'Common/os_port_none.c'),'-O1','-fno-inline','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Werror=implicit-function-declaration','-Wl,--gc-sections','-o',str(d/'native')];jobs.append((name,d,cmd));extra|={native,src,profile/'config/net_config.h'}
before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
try:
 results=[]
 for name,d,cmd in jobs:
  rec={'function':items[name][2]}
  try:
   v.command_run(cmd,d,'compile',timeout=120);v.command_run([str(d/'native')],d,'run',timeout=180);log=(d/'run.log').read_text();m=re.search(r'absent=(\d+) callback=(\d+)',log);assert m;rec.update(passed=True,absent_calls=int(m[1]),callback_calls=int(m[2]));assert rec['absent_calls']==786432 and rec['callback_calls']==256
  except (RuntimeError,subprocess.TimeoutExpired) as e:rec.update(passed=False,error=str(e))
  results.append(rec);print(rec,flush=True)
 v.write_json(w/'result.json',{'all_passed':all(x['passed'] for x in results),'functions':results,'instrumentation':'Original target, core/net.c lock/unlock and Common/os_port_none.c clock/mutex bodies. No helper replacements, O1/no-inline ASan/UBSan. Explicit application callback observes updates then sets retransmitCount=42; finite controls only.'})
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
