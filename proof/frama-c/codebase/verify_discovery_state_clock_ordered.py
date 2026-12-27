"""Callback-free discovery state transitions with actual no-RTOS clock body."""
import argparse,pathlib,json,sys,shlex,re,subprocess,csv,collections
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
items={'dhcp':('dhcp/dhcp_client_misc.c','dhcp/dhcp_client.h','dhcpClientChangeState','DhcpClientContext','DhcpState'),'dhcpv6':('dhcpv6/dhcpv6_client_misc.c','dhcpv6/dhcpv6_client.h','dhcpv6ClientChangeState','Dhcpv6ClientContext','Dhcpv6State'),'mdns':('mdns/mdns_responder_misc.c','mdns/mdns_responder.h','mdnsResponderChangeState','MdnsResponderContext','MdnsState'),'dns_sd':('dns_sd/dns_sd_responder_misc.c','dns_sd/dns_sd_responder.h','dnsSdResponderChangeState','DnsSdResponderService','MdnsState')}
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--function',choices=items,required=True);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();view=w/'view';source,mainheader,fn,ctype,stype=items[args.function];(view/pathlib.Path(source).parent).mkdir(parents=True);profile=run/source.replace('/','__');target=profile/fn;dns=args.function=='dns_sd';param='service' if dns else 'context';ctx='service->context' if dns else 'context';clock=r.parent/'Common/os_port_none.c';clockheader=r/'proof/frama-c/models/snmp_boot_clock.h'
spec='/*@\n requires \\valid('+param+');\n'
if dns:spec+=r' requires \initialized(&service->context);'+'\n'+r' requires \valid_read(service->context);'+'\n'
spec+=r' requires \initialized(&'+ctx+'->stateChangeEvent);\n requires '+ctx+r'->stateChangeEvent==\null;'+'\n'+r' requires \initialized(&systemTicks);'+'\n'+r' terminates \true;'+'\n'+r' exits \false;'+'\n'
for field,dep in [('timestamp','systemTicks,'),('timeout','delay,'),('retransmitCount',''),('state','newState,')]:spec+=' assigns '+param+'->'+field+r' \from '+dep+'indirect:'+param+';\n'+r' ensures \initialized(&'+param+'->'+field+');\n'
for field,value in [('timeout','delay'),('retransmitCount','0'),('state','newState')]:spec+=' ensures '+param+'->'+field+'=='+value+';\n'
spec+='*/\n'
for rel in [source,source[:-1]+'h']:
 old=(r/rel).read_text();s=old;i=s.index('void '+fn+'(');a=s.rfind('/*@',0,i);z=s.index('*/',a)+2;assert not s[z:i].strip();s=s[:a]+spec+s[i:];assert v.verify.tokens(old)==v.verify.tokens(s);s=s.replace('#include "'+source[:-1]+'h"','#include "'+str(view/(source[:-1]+'h'))+'"');(view/rel).write_text(s)
profileh=view/'profile.h';profileh.write_text('#include "core/net.h"\n#include "'+mainheader+'"\n#include "'+str(view/(source[:-1]+'h'))+'"\n');unit=w/'unit.c';unit.write_text('#include "'+str(clock)+'"\n#include "'+str(view/source)+'"\n')
a=shlex.split((profile/'native-command.txt').read_text());a.remove('-fsyntax-only');a[1:1]=['-E','-P'];a[-1]=source;old=subprocess.check_output(a);a[-1]=str(view/source);new=subprocess.check_output(a);assert old==new
body=stype+' state=('+stype+')Frama_C_unsigned_int_interval(0,4294967295U);systime_t delay=Frama_C_unsigned_int_interval(0,4294967295U);systemTicks=Frama_C_unsigned_int_interval(0,4294967295U);\n'
for mode in ['partial','initialized']+(['readonly_context'] if dns else []):
 body+='{'+ctype+' c;'
 if dns:
  body+=('static const DnsSdResponderContext owner={0};c.context=(DnsSdResponderContext*)&owner;' if mode=='readonly_context' else 'DnsSdResponderContext owner;c.context=&owner;owner.stateChangeEvent=NULL;')
 else:body+='c.stateChangeEvent=NULL;'
 if mode=='initialized':body+='c.timestamp=17;c.timeout=19;c.retransmitCount=23;c.state=('+stype+')4294967295U;'
 body+=fn+'(&c,state,delay);\n';terms=['c.timeout==delay','c.retransmitCount==0','c.state==state']+[r'\initialized(&c.'+field+')' for field in ['timestamp','timeout','retransmitCount','state']]
 if dns:terms+=['c.context==&owner',r'owner.stateChangeEvent==\null',r'!\initialized(&c.instanceName[0])']+([r'!\initialized(&owner.interface) && !\initialized(&owner.netContext)'] if mode!='readonly_context' else ['owner.interface==NULL && owner.netContext==NULL'])
 else:terms+=[r'c.stateChangeEvent==\null',r'!\initialized(&c.interface) && !\initialized(&c.netContext)']
 body+=''.join('/*@ assert case_'+mode+'_'+str(i)+': '+t+'; */\n' for i,t in enumerate(terms))+'}\n'
body+=r'/*@ assert deliberately_false: \false; */'+'\n';entry=w/'entry.c';entry.write_text('#include "'+str(unit)+'"\n#include <__fc_builtin.h>\nvoid proofEvaGeneratedEntry(void){\n'+body+'}\n')
wp_src=target/'command.txt';a=shlex.split(wp_src.read_text());a[a.index(source)]=str(unit);a=[x for x in a if not x.endswith('/interfaces/callee-contracts.c') and x!='-wp-split'];a[a.index('-wp-prover')+1]='alt-ergo,z3,cvc5';i=a.index('-wp-strategy');del a[i:i+2];a[a.index('-wp-script')+1]='init';a[a.index('-wp-report-json')+1]=str(w/'independent/report.json');a[a.index('-wp-session')+1]=str(w/'independent/session');a[a.index('-wp-fct')+1]=fn;a[a.index('-rte-initialized')+1]=fn
if '-wp-no-pruning' in a:a[a.index('-wp-no-pruning')]='-wp-pruning'
a[a.index('-then'):a.index('-then')]=['-inline-calls','osGetSystemTime','-generated-spec-mode','safe'];a+=['-wp-no-filter-init','-wp-print','-wp-model','Typed']
eva_src=target/('eva/'+fn+'/command.txt');ev=shlex.split(eva_src.read_text());ev=[str(entry) if x.endswith('/entry.c') else x for x in ev];ev=[x for x in ev if not x.endswith('/interfaces/callee-contracts.c')];ev[ev.index('-report-csv')+1]=str(w/'eva/properties.csv');ev[ev.index('-save')+1]=str(w/'eva/eva.sav');ev[ev.index('-rte-select')+1]=fn+',osGetSystemTime';ev[ev.index('-rte-initialized')+1]=fn+',osGetSystemTime';ev[ev.index('-main'):ev.index('-main')]=['-inline-calls','osGetSystemTime','-generated-spec-mode','safe'];i=ev.index('-eva');ev[i:i]=['-deps','-show-indirect-deps','-from-verify-assigns']
a=[x+' -include '+str(profileh) if x.startswith('-cpp-extra-args=') else x for x in a];ev=[x+' -include '+str(profileh) if x.startswith('-cpp-extra-args=') else x for x in ev]
mod=a.copy();i=mod.index('-inline-calls');del mod[i:i+2];mod=[x+' -include '+str(clockheader) if x.startswith('-cpp-extra-args=') else x for x in mod];mod[mod.index('-wp-report-json')+1]=str(w/'modular/report.json');mod[mod.index('-wp-session')+1]=str(w/'modular/session');helper=mod.copy();helper[helper.index('-wp-fct')+1]='osGetSystemTime';helper[helper.index('-rte-initialized')+1]='osGetSystemTime';helper[helper.index('-wp-report-json')+1]=str(w/'clock/report.json');helper[helper.index('-wp-session')+1]=str(w/'clock/session')
extra={unit,clock,clockheader,wp_src,eva_src,entry,pathlib.Path(__file__),run/'run-inputs.json',run/'why3.conf',profile/'config/net_config.h',profile/'native-command.txt'}|set(view.rglob('*.[ch]'))|set(pathlib.Path('/opt/frama-c/share/frama-c/share/libc').rglob('*.h'));before=v.inputs(extra);v.write_json(w/'inputs-before.json',before);status={}
try:
 c=['-no-eva','-lib-entry','-wp-why3-config',str(run/'why3.conf')]+a[a.index('-wp'):];c.remove('-wp-rte');c.remove('-wp-print');c[c.index('-wp-fct')+1]=fn+',proofEvaGeneratedEntry';c[c.index('-wp-report-json')+1]=str(w/'combined/report.json');c[c.index('-wp-session')+1]=str(w/'combined/session');c+=['-then','-report','-report-csv',str(w/'combined/properties.csv')]
 for mode,cmd in [('eva',ev),('modular',mod),('clock',helper),('independent',a),('combined',ev+['-then']+c)]:
  try:v.command_run(cmd,w/mode,timeout=180)
  except (RuntimeError,subprocess.TimeoutExpired) as e:status[mode]=str(e)
  if (w/mode/'properties.csv').exists():
   rows=[x for x in csv.DictReader((w/mode/'properties.csv').open(),delimiter='\t') if x['function'] in [fn,'proofEvaGeneratedEntry','osGetSystemTime']];v.write_json(w/mode/'properties.json',rows);print(args.function,mode,collections.Counter(x['status'] for x in rows),flush=True)
  if (w/mode/'report.json').exists():
   g=json.load((w/mode/'report.json').open());assert g;assert len({(x['goal'],x.get('behavior')) for x in g})==len(g);assert re.findall(r'\[wp\] (\d+) goals? scheduled',(w/mode/'command.log').read_text())==[str(len(g))];print(args.function,mode,sum(x['passed'] for x in g),len(g),flush=True)
   for x in g:
    if not x['passed']:print(x['goal'],flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);status['inputs_unchanged']=before==after;v.write_json(w/'status.json',status);assert before==after
