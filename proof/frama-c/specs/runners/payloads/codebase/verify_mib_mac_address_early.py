"""Prove only first-write rejection / empty-input branches using actual inlined helper bodies."""
import argparse,pathlib,sys,shlex,json,re,subprocess,concurrent.futures,hashlib
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();view=w/'view';view.mkdir();names=['mibEncodeMacAddr','mibDecodeMacAddr','mibEncodePhysAddr','mibDecodePhysAddr']
def replace_contract(s,fn,new):
 i=s.index('error_t '+fn+'(');start=s.rfind('/*@',0,i);end=s.index('*/',start)+2;assert not s[end:i].strip();return s[:start]+new+'\n'+s[i:]
specs={}
for fn in names:
 enc='Encode' in fn;phys='Phys' in fn
 s=r'''/*@
 requires \valid_read(pos);
 requires \initialized(pos);
'''
 if enc:
  if not phys:s+=r''' requires \valid_read(&macAddr->b[0]);
 requires \initialized(&macAddr->b[0]);
 requires (size_t)(*pos + (macAddr->b[0]<128 ? 1 : 2)) > maxOidLen;
'''
  else:s+=r' requires (size_t)(*pos+1) > maxOidLen;'+'\n'
 else:s+=' requires *pos >= oidLen;\n'
 s+=r''' terminates \true;
 exits \false;
 assigns \nothing;
 ensures \result == '''+('ERROR_BUFFER_OVERFLOW' if enc else 'ERROR_INSTANCE_NOT_FOUND')+';\n*/';specs[fn]=s
mh=view/'mib_common.h';mc=view/'mib_common.c';oh=view/'oid.h';oc=view/'oid.c'
for src,dst in [(r/'mibs/mib_common.c',mc),(r/'mibs/mib_common.h',mh)]:
 original=src.read_text();s=original
 for fn,spec in specs.items():s=replace_contract(s,fn,spec)
 if src.suffix=='.c':
  i=s.index('error_t mibDecodeMacAddr(');end=s.index('error_t mibEncodePhysAddr(',i);body=s[i:end];needle='   for(i = 0; i < sizeof(MacAddr); i++)';assert needle in body
  inv=r'''   /*@ loop invariant i==0;
       loop invariant *pos==\at(*pos,Pre);
       loop invariant \initialized(pos);
       loop assigns i,error,value;
       loop variant 6-i;
   */
''';s=s[:i]+body.replace(needle,inv+needle)+s[end:]
 if src.suffix=='.c':
  i=s.index('error_t mibEncodeMacAddr(');end=s.index('error_t mibDecodeMacAddr(',i);body=s[i:end];needle='   for(i = 0; i < sizeof(MacAddr); i++)';assert needle in body
  inv=r'''   /*@ loop invariant i==0;
       loop invariant *pos==\at(*pos,Pre);
       loop invariant \initialized(pos);
       loop invariant macAddr->b[0]==\at(macAddr->b[0],Pre);
       loop invariant \initialized(&macAddr->b[0]);
       loop assigns i,error;
       loop variant 6-i;
   */
''';s=s[:i]+body.replace(needle,inv+needle)+s[end:]
 assert v.verify.tokens(original)==v.verify.tokens(s)
 if src.suffix=='.c':s=s.replace('#include "mibs/mib_common.h"',f'#include "{mh}"').replace('#include "encoding/oid.h"',f'#include "{oh}"')
 dst.write_text(s)
for src,dst in [(r.parent/'CycloneCRYPTO/encoding/oid.c',oc),(r.parent/'CycloneCRYPTO/encoding/oid.h',oh)]:
 original=src.read_text();s=original
 for fn in ['oidEncodeSubIdentifier','oidDecodeSubIdentifier']:
  s=replace_contract(s,fn,'')
  if src.suffix=='.c':
   i=s.index('error_t '+fn+'(');end=s.index('\n}',i)+2;body=s[i:end];body=re.sub(r'/\*@.*?\*/',lambda m:'\n'*m.group().count('\n'),body,flags=re.S);s=s[:i]+body+s[end:]
 if src.suffix=='.c':
  s=s.replace('   temp[0] = value & OID_VALUE_MASK;', '   /*@ ghost uint32_t captured = value; */\n   temp[0] = value & OID_VALUE_MASK;',1)
  needle='   for(n = 1; value != 0; n++)';assert needle in s
  inv=r'''   /*@ loop invariant 1<=n<=2;
      loop invariant 0<=value<=1;
      loop invariant 0<=captured<=255;
      loop invariant n==1 ==> value==(captured>>7);
      loop invariant mac_clear: n==2 ==> value==0;
      loop invariant mac_count: (value==0) <==> (n==(captured<128 ? 1 : 2));
      loop assigns n,value,temp[1..4];
      loop variant 2-n;
   */
''';s=s.replace(needle,inv+needle)
 assert v.verify.tokens(original)==v.verify.tokens(s)
 if src.suffix=='.c':s=s.replace('#include "encoding/oid.h"',f'#include "{oh}"')
 dst.write_text(s)
basefile=run/'mibs__mib_common.c/mibDecodeIndex/command.txt';base=shlex.split(basefile.read_text());nativefile=basefile.parent.parent/'native-command.txt';native=shlex.split(nativefile.read_text());native.remove('-fsyntax-only');native[1:1]=['-E','-P'];orig=subprocess.check_output(native,cwd=r);native[-1]=str(mc);new=subprocess.check_output(native,cwd=r);assert orig==new;v.write_json(w/'native.json',{'preprocessing_identical':True,'sha256':hashlib.sha256(new).hexdigest()})
native[-1]='../CycloneCRYPTO/encoding/oid.c';orig=subprocess.check_output(native,cwd=r);native[-1]=str(oc);new=subprocess.check_output(native,cwd=r);assert orig==new;v.write_json(w/'helper-native.json',{'preprocessing_identical':True,'sha256':hashlib.sha256(new).hexdigest()})
strategy=w/'strategy.c';strategy.write_text(r'''/*@ \wp::strategy MacRangeSMT: \prover("alt-ergo","z3","cvc5",1);
 \wp::strategy MacClear:
  \tactic("Wp.range",\ingoal((4294967168 & x)==0),\select(x),\param("inf",0),\param("sup",1),\children(MacRangeSMT)),MacRangeSMT;
 \wp::proof MacClear: mac_clear;
 \wp::proof DecodeByteRange: mac_count;
*/''');jobs=[]
for fn in names:
 d=w/fn;d.mkdir();a=list(base);a.insert(a.index('-then'),str(strategy));a[a.index('mibs/mib_common.c')]=str(mc);a[a.index('../CycloneCRYPTO/encoding/oid.c')]=str(oc)
 for flag in ['-wp-fct','-rte-initialized']:a[a.index(flag)+1]=fn
 for flag,path in [('-wp-report-json',d/'report.json'),('-wp-session',d/'session')]:a[a.index(flag)+1]=str(path)
 a[a.index('-wp-strategy')+1]='DecodeArithSMT';a[a.index('-wp-script')+1]='init';i=a.index('-then');a[i:i]=['-inline-calls','oidEncodeSubIdentifier' if 'Encode' in fn else 'oidDecodeSubIdentifier'];jobs.append((fn,d,a))
def task(job):
 fn,d,a=job;extra={basefile,nativefile,pathlib.Path(__file__),mc,mh,oc,oh,strategy};before=v.inputs(extra);v.write_json(d/'inputs-before.json',before);status={}
 try:v.command_run(a,d)
 except (RuntimeError,subprocess.TimeoutExpired) as e:status['error']=str(e)
 finally:
  after=v.inputs(extra);v.write_json(d/'inputs-after.json',after);status['inputs_unchanged']=before==after;v.write_json(d/'status.json',status);assert before==after
 if (d/'report.json').exists():
  g=json.load((d/'report.json').open());assert g;assert re.findall(r'\[wp\] (\d+) goals? scheduled',(d/'command.log').read_text())==[str(len(g))];assert len({(x['goal'],x.get('behavior')) for x in g})==len(g);print(fn,sum(x['passed'] for x in g),len(g),flush=True)
  assert all(x['function']==fn for x in g)
  assert any('_assert_rte' in x['goal'] for x in g)
  assert 'Statement specifications not yet supported' not in (d/'command.log').read_text()
  v.write_json(d/'result.json',{'goals':g,'all_wp_goals_passed':all(x['passed'] for x in g),'scope':'Early-error specialization only; actual helper body, no executable changes. Typed union warning retained; not a general function certificate.'})
  for x in g:
   if not x['passed']:print(x['goal'],flush=True)
  return all(x['passed'] for x in g)
 else:print(fn,status,flush=True);return False
with concurrent.futures.ThreadPoolExecutor(2) as pool:passed=list(pool.map(task,jobs))
v.write_json(w/'result.json',{'functions':names,'all_wp_goals_passed':all(passed),'accepted_general':False})
if not all(passed):raise SystemExit(1)
