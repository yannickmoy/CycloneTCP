"""DNS cache first-match lookup in the existing null-name mode."""
import argparse,pathlib,json,sys,shlex,re,subprocess,csv,collections
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v;import inventory
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();view=w/'view';(view/'dns').mkdir(parents=True);source='dns/dns_cache.c';fn='dnsFindEntry';profile=run/'dns__dns_cache.c';target=profile/fn;cache='interface->netContext->dnsCache'
def hit(k):
 c=cache+'['+k+']';return '('+c+'.state!=DNS_STATE_NONE && '+c+'.interface==interface && ('+c+'.type==type || type==HOST_TYPE_ANY) && ('+c+'.protocol==protocol || protocol==HOST_NAME_RESOLVER_ANY))'
spec=r'''/*@
 requires name!=\null ==> valid_read_string(name);
 requires name!=\null ==> \initialized(name+(0 .. strlen(name)));
 requires \valid_read(&interface->netContext);
 requires \initialized(&interface->netContext);
 requires \object_pointer(interface->netContext);
 requires \valid_read(interface->netContext->dnsCache+(0 .. DNS_CACHE_SIZE-1));
 requires \initialized(&interface->netContext->dnsCache[0 .. DNS_CACHE_SIZE-1].state);
'''
for field,guard in [('interface',cache+'[k].state!=DNS_STATE_NONE'),('type',cache+'[k].state!=DNS_STATE_NONE && '+cache+'[k].interface==interface'),('protocol',cache+'[k].state!=DNS_STATE_NONE && '+cache+'[k].interface==interface && ('+cache+'[k].type==type || type==HOST_TYPE_ANY)')]:spec+=' requires \\forall integer k;0<=k<DNS_CACHE_SIZE && ('+guard+r') ==> \initialized(&'+cache+'[k].'+field+');\n'
spec+=' requires \\forall integer k;0<=k<DNS_CACHE_SIZE && name!=\\null && '+hit('k')+' ==> valid_read_string(&'+cache+'[k].name[0]) && 0<=strlen(&'+cache+'[k].name[0])<=DNS_MAX_NAME_LEN;\n requires \\forall integer k;0<=k<DNS_CACHE_SIZE && name!=\\null && '+hit('k')+' ==> \\initialized('+cache+'[k].name+(0 .. strlen(&'+cache+'[k].name[0])));\n'
spec+=' requires \\forall integer k;0<=k<DNS_CACHE_SIZE && '+cache+'[k].state!=DNS_STATE_NONE ==> ('+cache+'[k].interface==\\null || \\object_pointer('+cache+'[k].interface));\n'
spec+=r''' terminates \true;
 exits \false;
 assigns \result \from interface->netContext,indirect:interface->netContext,indirect:name,indirect:interface,indirect:type,indirect:protocol,indirect:name[0 .. (name==\null ? -1 : strlen(name))],indirect:interface->netContext->dnsCache[0 .. DNS_CACHE_SIZE-1].name[0 .. DNS_MAX_NAME_LEN],indirect:interface->netContext->dnsCache[0 .. DNS_CACHE_SIZE-1].state,indirect:interface->netContext->dnsCache[0 .. DNS_CACHE_SIZE-1].interface,indirect:interface->netContext->dnsCache[0 .. DNS_CACHE_SIZE-1].type,indirect:interface->netContext->dnsCache[0 .. DNS_CACHE_SIZE-1].protocol;
'''
spec+=' ensures name==\\null ==> (\\result==\\null <==> (\\forall integer k;0<=k<DNS_CACHE_SIZE ==> !'+hit('k')+'));\n ensures \\result!=\\null ==> (\\exists integer k;0<=k<DNS_CACHE_SIZE && \\result==&'+cache+'[k] && '+hit('k')+' && (name!=\\null || (\\forall integer j;0<=j<k ==> !'+hit('j')+')));\n*/\n'
loop='/*@\n loop invariant 0<=i<=DNS_CACHE_SIZE;\n loop invariant context==interface->netContext;\n loop invariant name==\\null ==> (\\forall integer k;0<=k<i ==> !'+hit('k')+');\n loop assigns i,entry;\n loop variant DNS_CACHE_SIZE-i;\n*/\n'
for rel in [source,source[:-1]+'h']:
 old=(r/rel).read_text();s=old;i=s.index('DnsCacheEntry *'+fn+'(');a=s.rfind('/*@',0,i);z=s.index('*/',a)+2;assert not s[z:i].strip();s=s[:a]+(spec if rel.endswith('.c') else '/*@ */\n')+s[i:]
 if rel.endswith('.c'):
  ff=next(x for x in inventory.definitions(s) if x['name']==fn);body=s[ff['body_start']:ff['end']];marker='   for(i = 0; i < DNS_CACHE_SIZE; i++)';assert body.count(marker)==1;body=body.replace(marker,'   '+loop+marker);marker='      if(name == NULL ||';assert body.count(marker)==1;body=body.replace(marker,r'      /*@ assert reached_filter: entry->state!=DNS_STATE_NONE && entry->interface==interface; */'+'\n'+marker);s=s[:ff['body_start']]+body+s[ff['end']:]
 assert v.verify.tokens(old)==v.verify.tokens(s);s=s.replace('#include "dns/dns_cache.h"','#include "'+str(view/'dns/dns_cache.h')+'"');(view/rel).write_text(s)
late=view/'contract.h';late.write_text(spec+'DnsCacheEntry *dnsFindEntry(NetInterface *interface,const char_t *name,HostType type,HostnameResolver protocol);\n');profileh=view/'profile.h';profileh.write_text('#include "core/net.h"\n#include "'+str(late)+'"\n');unit=view/source
an=shlex.split((profile/'native-command.txt').read_text());an.remove('-fsyntax-only');an[1:1]=['-E','-P'];old=subprocess.check_output(an);an[-1]=str(unit);new=subprocess.check_output(an);assert old==new
body='NetContext ctx;NetInterface iface;iface.netContext=&ctx;DnsCacheEntry *got;\n'+''.join('ctx.dnsCache['+str(i)+'].state=DNS_STATE_NONE;\n' for i in range(8))
body+='got='+fn+'(&iface,NULL,(HostType)UINT32_MAX,(HostnameResolver)UINT32_MAX);\n'+r'/*@ assert empty: got==\null; */'+'\n'
for k in range(8):
 body+='ctx.dnsCache['+str(k)+'].state=(DnsState)UINT32_MAX;ctx.dnsCache['+str(k)+'].interface=&iface;ctx.dnsCache['+str(k)+'].type=HOST_TYPE_IPV4;ctx.dnsCache['+str(k)+'].protocol=HOST_NAME_RESOLVER_DNS;\n'
 body+='got='+fn+'(&iface,NULL,HOST_TYPE_ANY,HOST_NAME_RESOLVER_ANY);\n/*@ assert first_'+str(k)+': got==&ctx.dnsCache['+str(k)+']; */\nctx.dnsCache['+str(k)+'].state=DNS_STATE_NONE;\n'
body+='ctx.dnsCache[0].state=DNS_STATE_RESOLVED;ctx.dnsCache[0].interface=NULL;ctx.dnsCache[1].state=DNS_STATE_RESOLVED;ctx.dnsCache[1].interface=&iface;ctx.dnsCache[1].type=HOST_TYPE_IPV6;ctx.dnsCache[2].state=DNS_STATE_RESOLVED;ctx.dnsCache[2].interface=&iface;ctx.dnsCache[2].type=HOST_TYPE_IPV4;ctx.dnsCache[2].protocol=HOST_NAME_RESOLVER_MDNS;ctx.dnsCache[3].state=DNS_STATE_RESOLVED;ctx.dnsCache[3].interface=&iface;ctx.dnsCache[3].type=HOST_TYPE_IPV4;ctx.dnsCache[3].protocol=HOST_NAME_RESOLVER_DNS;\n'
body+='got='+fn+'(&iface,NULL,HOST_TYPE_IPV4,HOST_NAME_RESOLVER_DNS);\n'+r'/*@ assert filtered: got==&ctx.dnsCache[3]; */'+'\n'+r'/*@ assert unused: !\initialized(&ctx.dnsCache[0].name[0]) && !\initialized(&iface.id); */'+'\n'+'ctx.dnsCache[3].name[0]=65;ctx.dnsCache[3].name[1]=0;\n'+'got='+fn+'(&iface,\"a\",HOST_TYPE_IPV4,HOST_NAME_RESOLVER_DNS);\n'+r'/*@ assert named_casefold: got==&ctx.dnsCache[3]; */'+'\n'+'got='+fn+'(&iface,\"missing\",HOST_TYPE_IPV4,HOST_NAME_RESOLVER_DNS);\n'+r'/*@ assert named_miss: got==\null; */'+'\n'+'got='+fn+'(&iface,ctx.dnsCache[3].name,HOST_TYPE_IPV4,HOST_NAME_RESOLVER_DNS);\n'+r'/*@ assert named_alias: got==&ctx.dnsCache[3]; */'+'\n'+r'/*@ assert deliberately_false: \false; */'+'\n';entry=w/'entry.c';entry.write_text('#include "'+str(unit)+'"\n#include <__fc_builtin.h>\nvoid proofEvaGeneratedEntry(void){\n'+body+'}\n')
wp_src=target/'command.txt';a=shlex.split(wp_src.read_text());a[a.index(source)]=str(unit);a=[x for x in a if not x.endswith('/interfaces/callee-contracts.c') and x!='-wp-split'];a[a.index('-wp-prover')+1]='alt-ergo,z3,cvc5';i=a.index('-wp-strategy');del a[i:i+2];a[a.index('-wp-script')+1]='init';a[a.index('-wp-report-json')+1]=str(w/'independent/report.json');a[a.index('-wp-session')+1]=str(w/'independent/session')
if '-wp-no-pruning' in a:a[a.index('-wp-no-pruning')]='-wp-pruning'
a[a.index('-wp-no-init-const')]='-wp-init-const';a+=['-wp-no-filter-init','-wp-print','-wp-model','Typed']
eva_src=target/('eva/'+fn+'/command.txt');ev=shlex.split(eva_src.read_text());ev=[str(entry) if x.endswith('/entry.c') else x for x in ev];ev=[x for x in ev if not x.endswith('/interfaces/callee-contracts.c')];ev[ev.index('-report-csv')+1]=str(w/'eva/properties.csv');ev[ev.index('-save')+1]=str(w/'eva/eva.sav');i=ev.index('-eva');ev[i:i]=['-deps','-show-indirect-deps','-from-verify-assigns']
a=[x.replace('-cpp-extra-args=','-cpp-extra-args=-iquote '+str(view)+' ',1)+' -include '+str(profileh) if x.startswith('-cpp-extra-args=') else x for x in a];ev=[x.replace('-cpp-extra-args=','-cpp-extra-args=-iquote '+str(view)+' ',1)+' -include '+str(profileh) if x.startswith('-cpp-extra-args=') else x for x in ev]
extra={unit,wp_src,eva_src,entry,pathlib.Path(__file__),run/'run-inputs.json',run/'why3.conf',profile/'config/net_config.h',profile/'native-command.txt'}|set(view.rglob('*.[ch]'))|set(pathlib.Path('/opt/frama-c/share/frama-c/share/libc').rglob('*.h'));before=v.inputs(extra);v.write_json(w/'inputs-before.json',before);status={}
try:
 c=['-no-eva','-lib-entry','-wp-why3-config',str(run/'why3.conf')]+a[a.index('-wp'):];c.remove('-wp-rte');c.remove('-wp-print');c[c.index('-wp-fct')+1]=fn+',proofEvaGeneratedEntry';c[c.index('-wp-report-json')+1]=str(w/'combined/report.json');c[c.index('-wp-session')+1]=str(w/'combined/session');c+=['-then','-report','-report-csv',str(w/'combined/properties.csv')]
 for mode,cmd in [('eva',ev),('independent',a),('combined',ev+['-then']+c)]:
  try:v.command_run(cmd,w/mode,timeout=180)
  except (RuntimeError,subprocess.TimeoutExpired) as e:status[mode]=str(e)
  if (w/mode/'properties.csv').exists():
   rows=[x for x in csv.DictReader((w/mode/'properties.csv').open(),delimiter='\t') if x['function'] in [fn,'proofEvaGeneratedEntry']];v.write_json(w/mode/'properties.json',rows);print(mode,collections.Counter(x['status'] for x in rows),flush=True)
  if (w/mode/'report.json').exists():
   g=json.load((w/mode/'report.json').open());assert g;assert len({(x['goal'],x.get('behavior')) for x in g})==len(g);assert re.findall(r'\[wp\] (\d+) goals? scheduled',(w/mode/'command.log').read_text())==[str(len(g))];print(mode,sum(x['passed'] for x in g),len(g),flush=True)
   for x in g:
    if not x['passed']:print(x['goal'],flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);status['inputs_unchanged']=before==after;v.write_json(w/'status.json',status);assert before==after
