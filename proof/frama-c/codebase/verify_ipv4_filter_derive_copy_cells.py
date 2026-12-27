"""IPv4 source-filter aggregation with original list and address-comparison bodies."""
import argparse,pathlib,json,sys,shlex,re,subprocess,csv,collections
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v;import inventory
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();view=w/'view';source='ipv4/ipv4_multicast.c';profile=run/'ipv4__ipv4_multicast.c';fn='ipv4DeriveInterfaceState';target=profile/fn;names=[fn,'ipv4AddSrcAddr','ipv4RemoveSrcAddr','ipv4FindSrcAddr','socketFindMulticastSrcAddr'];helpers=['ipCompAddr','socketFindMulticastSrcAddr']
spec=r'''/*@
 requires \valid(entry) && \valid_read(group);
 requires \separated(entry,group);
 requires \initialized(&entry->srcFilterMode) && \initialized(&entry->srcFilter.numSources);
 requires entry->srcFilter.numSources<=IPV4_MAX_MULTICAST_SOURCES;
 requires \forall integer k; 0<=k<entry->srcFilter.numSources ==> \initialized(&entry->srcFilter.sources[k]);
 requires \initialized(&group->filterMode) && \initialized(&group->numSources);
 requires group->numSources<=SOCKET_MAX_MULTICAST_SOURCES;
 requires \forall integer k; 0<=k<group->numSources ==> \initialized(&group->sources[k].length) && \initialized(&group->sources[k].ipv4Addr);
 terminates \true; exits \false;
 assigns entry->srcFilterMode, entry->srcFilter \from entry->srcFilterMode, entry->srcFilter, group->filterMode, group->numSources, group->sources[0..group->numSources-1], indirect:entry, indirect:group, indirect:entry->srcFilterMode, indirect:entry->srcFilter, indirect:group->filterMode, indirect:group->numSources, indirect:group->sources[0..group->numSources-1];
 ensures entry->srcFilter.numSources<=IPV4_MAX_MULTICAST_SOURCES;
 ensures \initialized(&entry->srcFilterMode) && \initialized(&entry->srcFilter.numSources);
 behavior mode_0_0:
 assumes entry->srcFilterMode==0 && group->filterMode==0;
 ensures \forall integer k; 0<=k<entry->srcFilter.numSources ==> \initialized(&entry->srcFilter.sources[k]);
 ensures entry->srcFilterMode==0;
 behavior mode_0_1:
 assumes entry->srcFilterMode==0 && group->filterMode==1;
 ensures \forall integer k; 0<=k<entry->srcFilter.numSources ==> \initialized(&entry->srcFilter.sources[k]);
 ensures entry->srcFilterMode==0;
 behavior mode_1_0:
 assumes entry->srcFilterMode==1 && group->filterMode==0;
 ensures \forall integer k; 0<=k<entry->srcFilter.numSources ==> \initialized(&entry->srcFilter.sources[k]);
 ensures entry->srcFilterMode==0;
 behavior mode_1_1:
 assumes entry->srcFilterMode==1 && group->filterMode==1;
 ensures \forall integer k; 0<=k<entry->srcFilter.numSources ==> \initialized(&entry->srcFilter.sources[k]);
 ensures entry->srcFilterMode==1;
 behavior other_modes:
 assumes entry->srcFilterMode>1 || group->filterMode>1;
 ensures \forall integer k; 0<=k<entry->srcFilter.numSources ==> \initialized(&entry->srcFilter.sources[k]);
 ensures entry->srcFilterMode==\old(entry->srcFilterMode);
 complete behaviors; disjoint behaviors;
*/
'''
lookup=r'''/*@
 requires \valid_read(group) && \valid_read(srcAddr);
 requires \initialized(&group->numSources) && group->numSources<=SOCKET_MAX_MULTICAST_SOURCES;
 requires \initialized(&srcAddr->length) && srcAddr->length==sizeof(Ipv4Addr) && \initialized(&srcAddr->ipv4Addr);
 requires \forall integer k; 0<=k<group->numSources ==> \initialized(&group->sources[k].length) && (group->sources[k].length==sizeof(Ipv4Addr) ==> \initialized(&group->sources[k].ipv4Addr));
 terminates \true; exits \false;
 assigns \result \from indirect:group,indirect:srcAddr,indirect:group->numSources,indirect:group->sources[0..group->numSources-1],indirect:srcAddr->ipv4Addr;
 ensures -1<=\result<group->numSources;
 ensures \result==-1 <==> (\forall integer k; 0<=k<group->numSources ==> group->sources[k].length!=sizeof(Ipv4Addr) || group->sources[k].ipv4Addr!=srcAddr->ipv4Addr);
 ensures \result>=0 ==> group->sources[\result].length==sizeof(Ipv4Addr) && group->sources[\result].ipv4Addr==srcAddr->ipv4Addr;
*/
'''
def replace_contract(s,name,contract):
 m=re.search(r'\b(?:void|int_t|bool_t)\s+'+name+r'\(',s);assert m,name;i=m.start();a=s.rfind('/*@',0,i);z=s.find('*/',a)+2;a=a if a>=0 and not s[z:i].strip() else i;return s[:a]+contract+s[i:]
def extract(rel,name):
 s=(r/rel).read_text();f=next(a for a in inventory.definitions(s) if a['name']==name);return s[f['start']:f['end']]
for rel in [source,'ipv4/ipv4_multicast.h','core/socket_misc.h','core/ip.h']:
 s=(r/rel).read_text();old=s
 if rel.startswith('ipv4/'):
  s=replace_contract(s,fn,spec)
  for helper in ['ipv4AddSrcAddr','ipv4RemoveSrcAddr']:
   i=re.search(r'\b(?:error_t|void)\s+'+helper+r'\(',s).start();a=s.rfind('/*@',0,i);z=s.index('*/',a)+2;contract=s[a:z];addition=(r'   assigns list->numSources, list->sources[0 .. IPV4_MAX_MULTICAST_SOURCES - 1] \from list->numSources, list->sources[0 .. IPV4_MAX_MULTICAST_SOURCES - 1], srcAddr, indirect:list, indirect:list->numSources, indirect:list->sources[0 .. IPV4_MAX_MULTICAST_SOURCES - 1], indirect:srcAddr;'+'\n' if helper=='ipv4AddSrcAddr' else '')+r'   ensures list->numSources<=IPV4_MAX_MULTICAST_SOURCES && \initialized(&list->numSources);'+'\n'+r'   ensures \forall integer k; 0<=k<list->numSources ==> \initialized(&list->sources[k]);'+'\n';contract=contract.replace('   behavior ',addition+'   behavior ',1);s=s[:a]+contract+s[z:]

 if rel=='core/socket_misc.h':s=replace_contract(s,'socketFindMulticastSrcAddr',lookup)
 if rel=='core/ip.h':s=replace_contract(s,'ipCompAddr','/*@ */\n')
 if rel==source:
  f=next(a for a in inventory.definitions(s) if a['name']==fn);body=s[f['body_start']:f['end']];ann=list(re.finditer(r'/\*@.*?\*/',body,re.S));assert len(ann)==5
  for idx,m in reversed(list(enumerate(ann))):
   field='entry->srcFilter' if idx<3 else 'srcFilter';bound='entry->srcFilter.numSources' if idx in [1,4] else 'group->numSources';inv='/*@ loop invariant 0<=i<='+bound+';\n loop invariant '+field+'.numSources<=IPV4_MAX_MULTICAST_SOURCES;\n'+r' loop invariant \initialized(&'+field+'.numSources);\n'+r' loop invariant \forall integer k; 0<=k<'+field+r'.numSources ==> \initialized(&'+field+'.sources[k]);\n loop assigns i,'+field+';\n loop variant '+bound+'-i; */';body=body[:m.start()]+inv+body[m.end():]
  before_copy='/*@ assert source_count: srcFilter.numSources<=IPV4_MAX_MULTICAST_SOURCES;\n'+''.join(' assert source_cell_'+str(k)+': srcFilter.numSources>'+str(k)+r' ==> \initialized(&srcFilter.sources['+str(k)+']);\n' for k in range(4))+'*/\n'
  after_copy='\n/*@ assert copied_count: entry->srcFilter.numSources==srcFilter.numSources;\n'+''.join(' assert copied_cell_'+str(k)+': entry->srcFilter.numSources>'+str(k)+r' ==> \initialized(&entry->srcFilter.sources['+str(k)+']);\n' for k in range(4))+'*/\n'
  before_copy=before_copy.replace(';\n assert ','; */\n/*@ assert ');after_copy=after_copy.replace(';\n assert ','; */\n/*@ assert ');assert body.count('entry->srcFilter = srcFilter;')==1;body=body.replace('entry->srcFilter = srcFilter;',before_copy+'entry->srcFilter = srcFilter;'+after_copy)
  s=s[:f['body_start']]+body+s[f['end']:]
 assert v.verify.tokens(old)==v.verify.tokens(s);dst=view/rel;dst.parent.mkdir(parents=True,exist_ok=True);dst.write_text(s)
ipbody=extract('core/ip.c','ipCompAddr');lookbody=extract('core/socket_misc.c','socketFindMulticastSrcAddr');lookbody=re.sub(r'/\*@.*?\*/',lambda m:r'''/*@ loop invariant 0<=i<=group->numSources;
 loop invariant index==-1;
 loop invariant \forall integer k; 0<=k<i ==> group->sources[k].length!=sizeof(Ipv4Addr) || group->sources[k].ipv4Addr!=srcAddr->ipv4Addr;
 loop assigns i,index; loop variant group->numSources-i; */''',lookbody,flags=re.S)
for helper in [fn,'ipv4AddSrcAddr','ipv4RemoveSrcAddr']:
 cs=[]
 for ext in ['c','h']:
  ss=(view/('ipv4/ipv4_multicast.'+ext)).read_text();ii=re.search(r'\b(?:error_t|void)\s+'+helper+r'\(',ss).start();aa=ss.rfind('/*@',0,ii);zz=ss.index('*/',aa)+2;cs.append(ss[aa:zz])
 assert cs[0]==cs[1],helper
unit=w/'unit.c';unit.write_text('#include "core/net.h"\n#include "core/socket_misc.h"\n'+ipbody+'\n'+lookup+lookbody+'\n#include "'+str(view/source)+'"\n');an=shlex.split((profile/'native-command.txt').read_text());an.remove('-fsyntax-only');an[1:1]=['-E','-P','-iquote',str(view)];an[-1]=str(unit);native=subprocess.check_output(an,text=True);expected={}
for rel,ns in [(source,names[:4]),('core/socket_misc.c',['socketFindMulticastSrcAddr']),('core/ip.c',['ipCompAddr'])]:
 cmd=shlex.split((profile/'native-command.txt').read_text());cmd.remove('-fsyntax-only');cmd[1:1]=['-E','-P'];cmd[-1]=rel;sep=subprocess.check_output(cmd,text=True)
 for name in ns:
  f=next(x for x in inventory.definitions(sep) if x['name']==name);g=next(x for x in inventory.definitions(native) if x['name']==name);assert v.verify.tokens(sep[f['start']:f['end']])==v.verify.tokens(native[g['start']:g['end']]);expected[name]=True
cmd=an.copy();cmd.remove('-P');cmd.insert(1,'-dM');macros=subprocess.check_output(cmd,text=True);assert '#define IPV4_MAX_MULTICAST_SOURCES 4' in macros and '#define SOCKET_MAX_MULTICAST_SOURCES 4' in macros;v.write_json(w/'source-audit.json',{'native_bodies_identical':expected,'capacities':4,'macros':[x for x in macros.splitlines() if re.search(r'\b(?:IPV4_SUPPORT|IPV6_SUPPORT|IPV4_MAX_MULTICAST_SOURCES|SOCKET_MAX_MULTICAST_SOURCES)\b',x)]})
body=''
# All counts and four valid mode combinations at separate call sites preserve dependencies.
for a in range(5):
 for z in range(5):
  for em,gm in [(0,0),(0,1),(1,0),(1,1)]:
   body+='{Ipv4FilterEntry e;SocketMulticastGroup g; e.srcFilterMode='+str(em)+';e.srcFilter.numSources='+str(a)+';g.filterMode='+str(gm)+';g.numSources='+str(z)+';\n'
   for k in range(a):body+='e.srcFilter.sources['+str(k)+']=Frama_C_unsigned_int_interval(0,4294967295U);\n'
   for k in range(z):body+='g.sources['+str(k)+'].length=4;g.sources['+str(k)+'].ipv4Addr=Frama_C_unsigned_int_interval(0,4294967295U);\n'
   body+='ipv4DeriveInterfaceState(&e,&g);\n/*@ assert bounded: e.srcFilter.numSources<=4; */\n/*@ assert mode: e.srcFilterMode=='+str(0 if em==0 or gm==0 else 1)+'; */\n}\n'
body+=r'/*@ assert deliberately_false: \false; */'+'\n';entry=w/'entry.c';entry.write_text('#include "'+str(unit)+'"\n#include <__fc_builtin.h>\nvoid proofEvaGeneratedEntry(void){\n'+body+'}\n')
wp_src=target/'command.txt';a=shlex.split(wp_src.read_text());a[a.index(source)]=str(unit);a=[x for x in a if not x.endswith('/interfaces/callee-contracts.c') and x!='-wp-split'];a[a.index('-wp-prover')+1]='alt-ergo,z3,cvc5';i=a.index('-wp-strategy');del a[i:i+2];a[a.index('-wp-script')+1]='init';a[a.index('-wp-report-json')+1]=str(w/'independent/report.json');a[a.index('-wp-session')+1]=str(w/'independent/session')
if '-wp-no-pruning' in a:a[a.index('-wp-no-pruning')]='-wp-pruning'
a[a.index('-wp-no-init-const')]='-wp-init-const';a[a.index('-wp-fct')+1]=','.join(names);a[a.index('-rte-initialized')+1]=','.join(names);a=[x+' -iquote '+str(view) if x.startswith('-cpp-extra-args=') else x for x in a];a[a.index('-then'):a.index('-then')]=['-inline-calls','ipCompAddr'];a+=['-wp-no-filter-init','-wp-print','-wp-model','Typed']
eva_src=target/('eva/'+fn+'/command.txt');ev=shlex.split(eva_src.read_text());ev=[str(entry) if x.endswith('/entry.c') else x for x in ev];ev=[x for x in ev if not x.endswith('/interfaces/callee-contracts.c')];ev[ev.index('-rte-select')+1]=','.join(names);ev[ev.index('-rte-initialized')+1]=','.join(names);ev[ev.index('-report-csv')+1]=str(w/'eva/properties.csv');ev[ev.index('-save')+1]=str(w/'eva/eva.sav');i=ev.index('-eva');ev[i:i]=['-deps','-show-indirect-deps','-from-verify-assigns']
ev=[x+' -iquote '+str(view) if x.startswith('-cpp-extra-args=') else x for x in ev];ev[ev.index('-then'):ev.index('-then')]=['-inline-calls','ipCompAddr'];
extra={unit,wp_src,eva_src,entry,pathlib.Path(__file__),run/'run-inputs.json',run/'why3.conf',profile/'config/net_config.h',profile/'native-command.txt'}|set(view.rglob('*.[ch]'))|set(pathlib.Path('/opt/frama-c/share/frama-c/share/libc').rglob('*.h'));before=v.inputs(extra);v.write_json(w/'inputs-before.json',before);status={}
try:
 c=['-no-eva','-lib-entry','-wp-why3-config',str(run/'why3.conf')]+a[a.index('-wp'):];c.remove('-wp-rte');c.remove('-wp-print');c[c.index('-wp-fct')+1]=','.join(names+['proofEvaGeneratedEntry']);c[c.index('-wp-report-json')+1]=str(w/'combined/report.json');c[c.index('-wp-session')+1]=str(w/'combined/session');c+=['-then','-report','-report-csv',str(w/'combined/properties.csv')]
 for mode,cmd in [('eva',ev),('independent',a),('combined',ev+['-then']+c)]:
  try:v.command_run(cmd,w/mode,timeout=180)
  except (RuntimeError,subprocess.TimeoutExpired) as e:status[mode]=str(e)
  if (w/mode/'properties.csv').exists():
   rows=[x for x in csv.DictReader((w/mode/'properties.csv').open(),delimiter='\t') if x['function'] in names+['proofEvaGeneratedEntry']];v.write_json(w/mode/'properties.json',rows);print(mode,collections.Counter(x['status'] for x in rows),flush=True)
  if (w/mode/'report.json').exists():
   g=json.load((w/mode/'report.json').open());assert g;assert len({(x['goal'],x.get('behavior')) for x in g})==len(g);assert re.findall(r'\[wp\] (\d+) goals? scheduled',(w/mode/'command.log').read_text())==[str(len(g))];print(mode,sum(x['passed'] for x in g),len(g),flush=True)
   for x in g:
    if not x['passed']:print(x['goal'],flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);status['inputs_unchanged']=before==after;v.write_json(w/'status.json',status);assert before==after
