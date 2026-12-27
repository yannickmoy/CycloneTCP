"""Reverse-name generation with original formatted-output specifications."""
import argparse,pathlib,json,sys,shlex,re,subprocess,csv,collections
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v;import inventory
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);p.add_argument('--family',choices=['4','6'],required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();view=w/'view';(view/'dns').mkdir(parents=True);source='dns/dns_common.c';fn='dnsGenerateIpv'+args.family+'ReverseName';profile=run/'dns__dns_common.c';target=profile/fn;cap=16 if args.family=='4' else 64
spec='/*@\n requires \\valid(buffer+(0 .. '+str(cap-1)+'));\n'
if args.family=='6':spec+=r''' requires \valid_read(ipv6Addr->b+(0 .. 15));
 requires \initialized(ipv6Addr->b+(0 .. 15));
 requires \separated(buffer+(0 .. 63),ipv6Addr->b+(0 .. 15));
'''
spec+=r' terminates \true;'+'\n'+r' exits \false;'+'\n assigns buffer[0 .. '+str(cap-1)+r'] \from '+('ipv4Addr,indirect:buffer' if args.family=='4' else 'ipv6Addr->b[0 .. 15],indirect:ipv6Addr,indirect:buffer')+';\n'
if args.family=='4':spec+=r''' ensures 7<=strlen(buffer)<=15;
 ensures \initialized(buffer+(0 .. strlen(buffer)));
'''
else:spec+=r''' ensures buffer[63]==0;
 ensures \initialized(buffer+(0 .. 63));
 ensures \forall integer j;0<=j<31 ==> buffer[2*j+1]=='.';
 ensures \forall integer j;0<=j<32 ==> buffer[2*j]==((\old(ipv6Addr->b[(31-j)/2]) >> ((j%2)*4) & 15)<10 ? '0'+(\old(ipv6Addr->b[(31-j)/2]) >> ((j%2)*4) & 15) : 'a'+(\old(ipv6Addr->b[(31-j)/2]) >> ((j%2)*4) & 15)-10);
'''
spec+='*/\n'
loop=r'''/*@
 loop invariant 0<=i<=32;
 loop invariant buffer==\at(buffer,Pre)+(i<32?2*i:63);
 loop invariant \valid(\at(buffer,Pre)+(0 .. 63));
 loop invariant \valid_read(ipv6Addr->b+(0 .. 15));
 loop invariant \initialized(ipv6Addr->b+(0 .. 15));
 loop invariant \forall integer j;0<=j<16 ==> ipv6Addr->b[j]==\at(ipv6Addr->b[j],Pre);
 loop invariant \initialized(\at(buffer,Pre)+(0 .. (i==32?63:2*i-1)));
 loop assigns i,m,n,digit,buffer,\at(buffer,Pre)[0 .. 63];
 loop variant 32-i;
*/
'''
for rel in [source,source[:-1]+'h']:
 old=(r/rel).read_text();s=old;i=s.index('void '+fn+'(');a=s.rfind('/*@',0,i);z=s.index('*/',a)+2;assert not s[z:i].strip();s=s[:a]+spec+s[i:]
 if rel.endswith('.c') and args.family=='6':
  ff=next(x for x in inventory.definitions(s) if x['name']==fn);body=s[ff['body_start']:ff['end']];marker='   for(i = 0; i < 32; i++)';assert body.count(marker)==1;body=body.replace(marker,'   '+loop+marker);s=s[:ff['body_start']]+body+s[ff['end']:]
 assert v.verify.tokens(old)==v.verify.tokens(s);s=s.replace('#include "dns/dns_common.h"','#include "'+str(view/'dns/dns_common.h')+'"');(view/rel).write_text(s)
profileh=view/'profile.h';profileh.write_text('#include "core/net.h"\n#include "'+str(view/'dns/dns_common.h')+'"\n');unit=view/source
an=shlex.split((profile/'native-command.txt').read_text());an.remove('-fsyntax-only');an[1:1]=['-E','-P'];old=subprocess.check_output(an);an[-1]=str(unit);new=subprocess.check_output(an);assert old==new
body='struct {char before; char out['+str(cap)+']; char after;} box;box.before=37;box.after=93;\n'
if args.family=='4':
 body+='Ipv4Addr value=Frama_C_unsigned_int_interval(0,UINT32_MAX);'+fn+'(value,box.out);\n'+r'/*@ assert bound: 7<=strlen(&box.out[0])<=15; */'+'\n'+fn+'(0,box.out);\n'+r'''/*@ assert zeros: box.out[0]=='0' && box.out[1]=='.' && box.out[6]=='0' && box.out[7]==0; */'''+'\n'+fn+'(UINT32_MAX,box.out);\n'+r'''/*@ assert ones: box.out[0]=='2' && box.out[1]=='5' && box.out[2]=='5' && box.out[15]==0; */'''+'\n'
else:
 body+='Ipv6Addr addr;\n'+''.join('addr.b['+str(i)+']=Frama_C_interval(0,255);\n' for i in range(16))+fn+'(&addr,box.out);\n'+r'/*@ assert ending: box.out[63]==0; */'+'\n'+''.join('addr.b['+str(i)+']=0;\n' for i in range(16))+fn+'(&addr,box.out);\n'+r'''/*@ assert zeros: box.out[0]=='0' && box.out[1]=='.' && box.out[62]=='0' && box.out[63]==0; */'''+'\n'+'static const Ipv6Addr fixed={.b={255,255,255,255,255,255,255,255,255,255,255,255,255,255,255,255}};'+fn+'(&fixed,box.out);\n'+r'''/*@ assert ones: box.out[0]=='f' && box.out[1]=='.' && box.out[62]=='f' && box.out[63]==0; */'''+'\n'
body+=r'/*@ assert frames: box.before==37 && box.after==93; */'+'\n'+r'/*@ assert deliberately_false: \false; */'+'\n';entry=w/'entry.c';entry.write_text('#include "'+str(unit)+'"\n#include <__fc_builtin.h>\nvoid proofEvaGeneratedEntry(void){\n'+body+'}\n')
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
