"""Prove successful unknown-family serialization with actual one-byte OID helper bodies."""
import argparse,pathlib,sys,shlex,json,re,subprocess,concurrent.futures,hashlib
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();view=w/'view';view.mkdir();names=['mibEncodeIpAddr']
def replace_contract(s,fn,new):
 i=s.index('error_t '+fn+'(');start=s.rfind('/*@',0,i);end=s.index('*/',start)+2;assert not s[end:i].strip();return s[:start]+new+'\n'+s[i:]
specs={'mibEncodeIpAddr':r"""/*@
 requires \valid(pos);
 requires \initialized(pos);
 requires \valid_read(&ipAddr->length);
 requires \initialized(&ipAddr->length);
 requires ipAddr->length != 4 && ipAddr->length != 16;
 requires *pos <= SIZE_MAX-2;
 requires *pos+2 <= maxOidLen;
 requires \valid(oid+(*pos .. *pos+1));
 requires \separated(pos,oid+(*pos .. *pos+1));
 terminates \true;
 exits \false;
 assigns *pos \from *pos,indirect:pos,indirect:*pos,indirect:maxOidLen,indirect:ipAddr,indirect:ipAddr->length;
 assigns oid[*pos .. *pos+1] \from indirect:oid,indirect:pos,indirect:*pos,indirect:maxOidLen,indirect:ipAddr,indirect:ipAddr->length;
 assigns \result \from indirect:pos,indirect:*pos,indirect:maxOidLen,indirect:ipAddr,indirect:ipAddr->length;
 ensures \result == NO_ERROR;
 ensures *pos == \old(*pos)+2;
 ensures \initialized(pos);
 ensures \initialized(oid+(\old(*pos) .. \old(*pos)+1));
 ensures oid[\old(*pos)]==0 && oid[\old(*pos)+1]==0;
*/"""}
mh=view/'mib_common.h';mc=view/'mib_common.c';oh=view/'oid.h';oc=view/'oid.c'
for src,dst in [(r/'mibs/mib_common.c',mc),(r/'mibs/mib_common.h',mh)]:
 original=src.read_text();s=original
 for fn,spec in specs.items():s=replace_contract(s,fn,spec)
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
  needle='   for(n = 1; value != 0; n++)';assert needle in s;inv=r'''   /*@ loop invariant value==0;
      loop invariant n==1;
      loop invariant \initialized(&temp[0]);
      loop assigns n,value,temp[1..4];
      loop variant 0;
   */
''';s=s.replace(needle,inv+needle)
  i=s.index('error_t oidEncodeSubIdentifier(');end=s.index('\n}',i)+2;body=s[i:end];body=body.replace('   uint8_t temp[5];','   uint8_t temp[5];\n   /*@ ghost size_t start=*pos; */')
  needle='   for(i = 0; i < n; i++)';assert needle in body
  inv=r"""   /*@ loop invariant 0<=i<=1;
       loop invariant n==1;
      loop invariant \initialized(&temp[0]);
       loop invariant temp[0]==0;
       loop invariant \initialized(&temp[0]);
       loop invariant *pos==start;
       loop invariant \initialized(pos);
       loop invariant \valid(pos);
       loop invariant \valid(oid+start);
       loop invariant \separated(pos,oid+start);
       loop invariant \initialized(oid+(start .. start+i-1));
       loop invariant i==1 ==> oid[start]==0;
       loop assigns i,oid[start .. start];
       loop variant 1-i;
   */
"""
  body=body.replace(needle,inv+needle);s=s[:i]+body+s[end:]
 assert v.verify.tokens(original)==v.verify.tokens(s)
 if src.suffix=='.c':s=s.replace('#include "encoding/oid.h"',f'#include "{oh}"')
 dst.write_text(s)
basefile=run/'mibs__mib_common.c/mibDecodeIndex/command.txt';base=shlex.split(basefile.read_text());base.insert(base.index('-then'),'core/ip.c');nativefile=basefile.parent.parent/'native-command.txt';native=shlex.split(nativefile.read_text());native.remove('-fsyntax-only');native[1:1]=['-E','-P'];orig=subprocess.check_output(native,cwd=r);native[-1]=str(mc);new=subprocess.check_output(native,cwd=r);assert orig==new;v.write_json(w/'native.json',{'preprocessing_identical':True,'sha256':hashlib.sha256(new).hexdigest()});native[-1]='../CycloneCRYPTO/encoding/oid.c';orig=subprocess.check_output(native,cwd=r);native[-1]=str(oc);new=subprocess.check_output(native,cwd=r);assert orig==new;v.write_json(w/'helper-native.json',{'preprocessing_identical':True,'sha256':hashlib.sha256(new).hexdigest()});jobs=[]
for fn in names:
 d=w/fn;d.mkdir();a=list(base);a[a.index('mibs/mib_common.c')]=str(mc);a[a.index('../CycloneCRYPTO/encoding/oid.c')]=str(oc)
 for flag in ['-wp-fct','-rte-initialized']:a[a.index(flag)+1]=fn
 for flag,path in [('-wp-report-json',d/'report.json'),('-wp-session',d/'session')]:a[a.index(flag)+1]=str(path)
 a+=['-wp-alias-vars','IP_ADDR_ANY'];a[a.index('-wp-strategy')+1]='DecodeArithSMT';a[a.index('-wp-script')+1]='init';i=a.index('-then');a[i:i]=['-inline-calls','oidEncodeSubIdentifier' if 'Encode' in fn else 'oidDecodeSubIdentifier'];jobs.append((fn,d,a))
def task(job):
 fn,d,a=job;extra={basefile,nativefile,run/'why3.conf',run/'run-inputs.json',basefile.parent.parent/'config/net_config.h',pathlib.Path(__file__),mc,mh,oc,oh};before=v.inputs(extra);v.write_json(d/'inputs-before.json',before);status={}
 try:v.command_run(a,d)
 except (RuntimeError,subprocess.TimeoutExpired) as e:status['error']=str(e)
 finally:
  after=v.inputs(extra);v.write_json(d/'inputs-after.json',after);status['inputs_unchanged']=before==after;v.write_json(d/'status.json',status);assert before==after
 if (d/'report.json').exists():
  g=json.load((d/'report.json').open());assert g;assert re.findall(r'\[wp\] (\d+) goals? scheduled',(d/'command.log').read_text())==[str(len(g))];assert len({(x['goal'],x.get('behavior')) for x in g})==len(g);assert all(x['function']==fn for x in g);assert any('_assert_rte' in x['goal'] for x in g);assert 'Statement specifications not yet supported' not in (d/'command.log').read_text();v.write_json(d/'result.json',{'goals':g,'all_wp_goals_passed':all(x['passed'] for x in g),'scope':'Unknown-family success specialization only; actual helper body, no executable changes. No general function certificate.'});print(fn,sum(x['passed'] for x in g),len(g),flush=True)
  for x in g:
   if not x['passed']:print(x['goal'],flush=True)
  return all(x['passed'] for x in g)
 else:print(fn,status,flush=True);return False
with concurrent.futures.ThreadPoolExecutor(2) as pool:passed=list(pool.map(task,jobs))
v.write_json(w/'result.json',{'functions':names,'all_wp_goals_passed':all(passed),'accepted_general':False})
if not all(passed):raise SystemExit(1)
