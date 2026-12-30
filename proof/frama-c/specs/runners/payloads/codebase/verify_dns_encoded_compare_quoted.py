"""Recursive encoded-DNS-name comparison with bounded byte spans and actual recursion."""
import argparse,pathlib,json,sys,shlex,re,subprocess,csv,collections
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v;import inventory
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();view=w/'view';(view/'dns').mkdir(parents=True);source='dns/dns_common.c';fn='dnsCompareEncodedName';profile=run/'dns__dns_common.c';target=profile/fn
active='level<DNS_NAME_MAX_RECURSION && pos1>=sizeof(DnsHeader) && pos1<length1 && pos2>=sizeof(DnsHeader) && pos2<length2';deps='indirect:message1,indirect:message2,indirect:length1,indirect:length2,indirect:pos1,indirect:pos2,indirect:level';spec='/*@\n'
for j in [1,2]:
 span='((const uint8_t *)message'+str(j)+')[sizeof(DnsHeader) .. length'+str(j)+'-1]';ptr='(const uint8_t *)message'+str(j)+'+(sizeof(DnsHeader) .. length'+str(j)+'-1)';spec+=' requires ('+active+r') ==> \valid_read('+ptr+');\n requires ('+active+r') ==> \initialized('+ptr+');\n requires ('+active+') ==> length'+str(j)+'<=(size_t)-1-DNS_LABEL_MAX_SIZE;\n';deps+=','+span+',indirect:'+span
spec+=r' terminates \true;'+'\n decreases DNS_NAME_MAX_RECURSION-level;\n'+r' exits \false;'+'\n behavior inactive:\n assumes !('+active+');\n'+r' assigns \result \from indirect:level,indirect:pos1,indirect:length1,indirect:pos2,indirect:length2;'+'\n'+r' ensures \result==-2;'+'\n behavior active:\n assumes '+active+';\n'+r' assigns \result \from '+deps+';\n complete behaviors;\n disjoint behaviors;\n*/\n'
loop='/*@\n loop invariant ('+active+r') ==> \at(('+active+'),Pre);\n loop invariant '+r'\at(('+active+'),Pre) ==> sizeof(DnsHeader)<=pos1<=length1 && sizeof(DnsHeader)<=pos2<=length2;\n'
for j in [1,2]:
 ptr='(const uint8_t *)message'+str(j)+'+(sizeof(DnsHeader) .. length'+str(j)+'-1)';loop+=' loop invariant '+r'\at(('+active+r'),Pre) ==> \valid_read('+ptr+');\n loop invariant '+r'\at(('+active+r'),Pre) ==> \initialized('+ptr+');\n'
loop+=' loop assigns pos1,pos2,n,n1,n2,pointer1,pointer2,res;\n loop variant (length1-pos1)+(length2-pos2);\n*/\n'
for rel in [source,source[:-1]+'h']:
 old=(r/rel).read_text();s=old;i=s.index('int_t '+fn+'(');a=s.rfind('/*@',0,i);z=s.index('*/',a)+2;assert not s[z:i].strip();s=s[:a]+spec+s[i:]
 if rel.endswith('.c'):
  ff=next(x for x in inventory.definitions(s) if x['name']==fn);body=s[ff['body_start']:ff['end']];marker='   while(pos1 >= sizeof(DnsHeader)';assert body.count(marker)==1;body=body.replace(marker,'   '+loop+marker);s=s[:ff['body_start']]+body+s[ff['end']:]
 assert v.verify.tokens(old)==v.verify.tokens(s);s=s.replace('#include "dns/dns_common.h"','#include "'+str(view/'dns/dns_common.h')+'"');(view/rel).write_text(s)
profileh=view/'profile.h';profileh.write_text('#include "core/net.h"\n#include "'+str(view/'dns/dns_common.h')+'"\n');unit=view/source
a=shlex.split((profile/'native-command.txt').read_text());a.remove('-fsyntax-only');a[1:1]=['-E','-P'];a[-1]=source;old=subprocess.check_output(a);a[-1]=str(unit);new=subprocess.check_output(a);assert old==new
body='uint8_t a[80],b[80];\n'+''.join('a['+str(i)+']=0;b['+str(i)+']=0;\n' for i in range(12,80));calls=[]
def call(label,m1,l1,p1,m2,l2,p2,level,expect):
 return '{int_t result='+fn+'('+m1+','+str(l1)+','+str(p1)+','+m2+','+str(l2)+','+str(p2)+','+str(level)+');\n'+('/*@ assert case_'+label+': result=='+str(expect)+'; */\n' if expect is not None else '')+'}\n'
a='(const DnsHeader*)a';bb='(const DnsHeader*)b'
body+=call('depth','NULL','SIZE_MAX','SIZE_MAX','NULL','SIZE_MAX',12,'UINT32_MAX',-2)+call('position','NULL','SIZE_MAX',0,'NULL','SIZE_MAX',0,0,-2)+call('onepast','(const DnsHeader*)(a+80)',0,0,'NULL',0,0,0,-2)
body+=call('roots',a,80,12,bb,80,12,0,0)+'b[12]=1;b[13]=65;\n'+call('root_before_label',a,80,12,bb,80,12,0,-1)+call('label_after_root',bb,80,12,a,80,12,0,1)
body+='a[12]=192;b[12]=192;\n'+call('truncated',a,13,12,bb,13,12,0,-2)+'a[13]=12;b[13]=12;\n'
for level in [0,1,3,4]:body+=call('cycle_'+str(level),a,14,12,bb,14,12,level,-2)
body+='a[12]=64;b[12]=128;\n'+call('bad_tags',a,80,12,bb,80,12,0,-2)
body+='a[12]=0;b[12]=0;b[13]=192;b[14]=12;\n'+call('root_compressed',a,15,12,bb,15,13,0,-1)+call('compressed_root',bb,15,13,a,15,12,0,1)
body+='a[12]=1;a[13]=65;a[14]=0;b[12]=1;b[13]=97;b[14]=0;\n'+call('casefold',a,15,12,bb,15,12,0,0)
body+=r'/*@ assert headers_unread: !\initialized(&a[0]) && !\initialized(&b[0]); */'+'\n'+r'/*@ assert deliberately_false: \false; */'+'\n';entry=w/'entry.c';entry.write_text('#include "'+str(unit)+'"\n#include <__fc_builtin.h>\nvoid proofEvaGeneratedEntry(void){\n'+body+'}\n')
wp_src=target/'command.txt';a=shlex.split(wp_src.read_text());a[a.index(source)]=str(unit);a=[x for x in a if not x.endswith('/interfaces/callee-contracts.c') and x!='-wp-split'];a[a.index('-wp-prover')+1]='alt-ergo,z3,cvc5';i=a.index('-wp-strategy');del a[i:i+2];a[a.index('-wp-script')+1]='init';a[a.index('-wp-report-json')+1]=str(w/'independent/report.json');a[a.index('-wp-session')+1]=str(w/'independent/session')
if '-wp-no-pruning' in a:a[a.index('-wp-no-pruning')]='-wp-pruning'
a+=['-wp-no-filter-init','-wp-print','-wp-model','Typed']
eva_src=target/('eva/'+fn+'/command.txt');ev=shlex.split(eva_src.read_text());ev=[str(entry) if x.endswith('/entry.c') else x for x in ev];ev=[x for x in ev if not x.endswith('/interfaces/callee-contracts.c')];ev[ev.index('-report-csv')+1]=str(w/'eva/properties.csv');ev[ev.index('-save')+1]=str(w/'eva/eva.sav');i=ev.index('-eva');ev[i:i]=['-deps','-show-indirect-deps','-from-verify-assigns','-eva-unroll-recursive-calls','5']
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
