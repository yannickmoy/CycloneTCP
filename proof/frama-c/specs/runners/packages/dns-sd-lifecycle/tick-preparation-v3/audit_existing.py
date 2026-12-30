"""Read-only continuation of completed parse evidence; no analyzer invocation."""
from pathlib import Path
import argparse,hashlib,json,re,sys
from prepare import load,check_bodies,h,save,TARGETS,UNITS

def main():
 p=argparse.ArgumentParser();p.add_argument('--root',type=Path,required=True);p.add_argument('--prepared',type=Path,required=True);p.add_argument('--closed',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();assert not a.out.exists();a.out.mkdir(parents=True)
 before=json.loads((a.closed/'inputs-before.json').read_text());after=json.loads((a.closed/'inputs-after.json').read_text());freeze=json.loads((a.closed/'freeze.json').read_text());assert before==after and freeze.get('stable',freeze.get('unchanged')) is True
 assert json.loads((a.closed/'status.json').read_text())=={'exit':1}
 assert 'No unchecked structural normalization for Tick/clock/mutex' in (a.closed/'command.log').read_text()
 m=load(a.root);share=Path(json.loads((a.prepared/'share-path.json').read_text())['path']);bodies={};effective={};deps={};allrows={};inputs={}
 for label,variant in [('reference','reference'),('bare','candidate'),('imported','candidate')]:
  for suffix in ['.c','.log','-argv.json','-status.json','-audit.json']:inputs[str(a.prepared/(label+suffix))]=h(a.prepared/(label+suffix))
  assert json.loads((a.prepared/(label+'-status.json')).read_text())=={'returncode':0,'timeout':False}
  command=json.loads((a.prepared/(label+'-argv.json')).read_text());argv=command['argv'];assert argv[-6:-4]==['-no-unicode','-audit-prepare'] or '-audit-prepare' in argv
  assert not set(argv)&{'-wp','-eva','-rte'}
  assert command['cwd']==str(a.prepared/variant/'CycloneTCP')
  s=(a.prepared/(label+'.c')).read_text();bodies[label]={}
  for name in TARGETS:
   ret='(?:systime_t|uint32_t|unsigned int)' if name=='osGetSystemTime' else 'void';matches=list(re.finditer(r'^'+ret+r'\s+'+name+r'\s*\([^;{}]*\)\s*\{',s,re.M));assert len(matches)==1
   start=matches[0].end()-1;depth=0
   for token in m.TOKENS.finditer(s,start):
    if token[0]=='{':depth+=1
    elif token[0]=='}':
     depth-=1
     if not depth:end=token.end();break
   body=s[start:end];bodies[label][name]=m.c_tokens(body)
   if name=='dnsSdResponderTick':
    # All local definitions occur before the loop. Reject any lexical declaration
    # in the compared wrapped region, including mixed declarations.
    loop=body[body.index('while (i < context->numServices)'):]
    declarations=re.findall(r'^(?!\s*(?:goto|return|else)\b)\s*(?:const\s+|volatile\s+|static\s+)?(?:struct\s+\w+|enum\s+\w+|union\s+\w+|\w+)\s+\**\w+\s*(?:[=;\[])',loop,re.M)
    assert not declarations,declarations
  assert 'systemTicks' in bodies[label]['osGetSystemTime'] and all(x not in bodies[label]['osGetSystemTime'] for x in ['gettimeofday','GetTickCount'])
  rows=m.extract(s);assert len(rows)==len({r['function'] for r in rows})
  allrows[label]={r['function']:re.sub(r'\s+',' ',r['body']).strip() for r in rows};effective[label]={k:v for k,v in allrows[label].items() if k in TARGETS}
  paths=m.stable_dependencies(m.audit_sources(a.prepared/(label+'-audit.json'),Path(command['cwd'])));paths=[share/str(x)[len('/FRAMAC_SHARE/'):] if str(x).startswith('/FRAMAC_SHARE/') else x for x in paths];deps[label]={str(x):h(x) for x in paths}
 rule,normalized=check_bodies(bodies)
 assert set(effective['reference'])==set(TARGETS) and effective['reference']==effective['imported'] and not effective['bare']
 assert allrows['reference']==allrows['imported']
 assert {k:v for k,v in allrows['bare'].items() if k not in TARGETS}=={k:v for k,v in allrows['reference'].items() if k not in TARGETS}
 def norm(d,v):return sorted(p.replace(str(a.prepared/v),'PRIVATE') for p in d)
 assert norm(deps['reference'],'reference')==norm(deps['bare'],'candidate')==norm(deps['imported'],'candidate')
 # Bind every actually consumed project/header byte to the closed preparation input,
 # or a generated view whose executable tokens must equal the original source.
 changes=[];files={}
 for repo,relative,names in [('CycloneTCP','dns_sd/dns_sd_responder.c',TARGETS[:1]),('CycloneTCP','dns_sd/dns_sd_responder.h',TARGETS[:1]),('Common','os_port_none.c',TARGETS[1:]),('Common','os_port_none.h',TARGETS[1:])]:
  original=a.root.parent/repo/relative;ref=a.prepared/'reference'/repo/relative;candidate=a.prepared/'candidate'/repo/relative
  assert m.c_tokens(original.read_text())==m.c_tokens(ref.read_text())==m.c_tokens(candidate.read_text())
  changes.append({'path':repo+'/'+relative,'original_sha256':h(original),'reference_sha256':h(ref),'candidate_sha256':h(candidate),'functions':names,'scope':'Only selected function annotations differ; executable tokens equal.'})
 for repo in ['CycloneTCP','Common','CycloneCRYPTO','CycloneSSL']:
  for x in (a.prepared/'reference'/repo).rglob('*'):
   if x.is_file() and x.suffix in ('.c','.h'):files[str(Path(repo)/x.relative_to(a.prepared/'reference'/repo))]=h(a.root.parent/repo/x.relative_to(a.prepared/'reference'/repo))
 command=json.loads((a.prepared/'imported-argv.json').read_text());argv=command['argv'];idx=argv.index('-acsl-import-keep-unused-symbols');frontend=argv[1:idx];sources=argv[idx+3:argv.index('-then')];assert len(sources)==len(UNITS)
 save(a.out/'profile-body-audit.json',{'normalization':rule,'body_tokens':bodies,'normalized_body_tokens':normalized,'scope':'Exactly one declaration-free loop compound; equality of all remaining tokens and actual original source tokens. No analysis rerun.'})
 save(a.out/'consumption.json',{'source_inputs':files,'changes':changes,'matched_effective_contracts':effective['imported'],'all_effective_interfaces':len(allrows['imported']),'unchanged_interfaces_equal':True,'candidate_functions':TARGETS,'frontend':frontend,'sources':sources,'cwd':command['cwd'],'sidecar':str(a.prepared/'contracts.acsl'),'sidecar_sha256':h(a.prepared/'contracts.acsl'),'dependencies':deps,'root':str(a.root),'view':str(a.prepared),'original':str(a.prepared/'reference/CycloneTCP'),'reviewed':False,'accepted':False,'certified':False})
 save(a.out/'audit.json',{'parsed_inputs':inputs,'closed_before_sha256':h(a.closed/'inputs-before.json'),'closed_after_sha256':h(a.closed/'inputs-after.json'),'historical_failed_stage':'body comparison after three successful zero-goal parses','normalization':rule,'analyzer_invocations':0,'no_proof_claim':True})
 print(json.dumps({'interfaces':len(allrows['imported']),'units':len(sources),'rules':rule,'no_analysis_rerun':True}))
if __name__=='__main__':main()
