"""Complete schedule reference and audited union of existing source-identical property partitions."""
import argparse,pathlib,json,sys,re,subprocess
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--parent',type=pathlib.Path,required=True);p.add_argument('--parts',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);p.add_argument('--reference',type=pathlib.Path);a=p.parse_args();parent=a.parent.resolve();parts=a.parts.resolve();w=a.out.resolve();w.mkdir();base=json.loads((parent/'independent/command.json').read_text());names=['assertions','posts','frames','callee-requirements'];extra={pathlib.Path(__file__),parent/'independent/command.json',parts/'status.json'}|{pathlib.Path(k) for k in json.loads((parent/'inputs-before.json').read_text())};cmd=base.copy();cmd[cmd.index('-wp-report-json')+1]=str(w/'report.json');cmd[cmd.index('-wp-session')+1]=str(w/'session');cmd[cmd.index('-wp-prover')+1]='alt-ergo';cmd+=['-wp-steps','1']
def normalized(c):
 c=c.copy()
 for opt in ['-wp-report-json','-wp-session','-wp-prover','-wp-prop','-wp-steps']:
  if opt in c:i=c.index(opt);del c[i:i+2]
 return c
assert normalized(cmd)==normalized(base)
for name in names:
 pp=parts/name;pc=json.loads((pp/'command.json').read_text());assert normalized(pc)==normalized(base) and pc[pc.index('-wp-prover')+1]==base[base.index('-wp-prover')+1];extra|={pp/'command.json',pp/'command.log',pp/'report.json'}
ref=a.reference.resolve() if a.reference else w
if a.reference:
 rc=json.loads((ref/'command.json').read_text());assert normalized(rc)==normalized(base) and rc[rc.index('-wp-prover')+1]=='alt-ergo' and rc[rc.index('-wp-steps')+1]=='1';extra|={ref/'command.json',ref/'command.log',ref/'report.json'}
before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
def goals(p):
 g=json.loads((p/'report.json').read_text());assert g and len({(x['goal'],x.get('behavior')) for x in g})==len(g);assert re.findall(r'\[wp\] (\d+) goals? scheduled',(p/'command.log').read_text())==[str(len(g))];return g
try:
 if not a.reference:v.command_run(cmd,w,timeout=180)
 coverage_cmd=base.copy();coverage_cmd[coverage_cmd.index('-wp-report-json')+1]=str(w/'coverage/report.json');coverage_cmd[coverage_cmd.index('-wp-session')+1]=str(w/'coverage/session');coverage_cmd+=['-wp-prop','@complete_behaviors,@disjoint_behaviors,@exits,@terminates'];assert normalized(coverage_cmd)==normalized(base);v.command_run(coverage_cmd,w/'coverage',timeout=180)
 rows=goals(ref);key=lambda x:(x['goal'],x.get('behavior'));full={key(x):x for x in rows};passes={key(x) for x in rows if x['passed']};coverage=set(passes);records={}
 for name in names+['coverage']:
  pp=w/'coverage' if name=='coverage' else parts/name;g=goals(pp);kk={key(x) for x in g};assert kk<=full.keys();coverage|=kk;passes|={key(x) for x in g if x['passed']};records[name]={'path':str(pp),'passed':sum(x['passed'] for x in g),'goals':len(g)}
 assert coverage==full.keys(),full.keys()-coverage
 merged=[dict(x,partition_passed=key(x) in passes) for x in rows];v.write_json(w/'result.json',{'parent':str(parent),'reference_path':str(ref),'permitted_option_differences':['output report/session paths','Alt-Ergo one-step reference prover selection and step limit','property selector for existing portfolio partitions'],'full_schedule':len(full),'unique_passed':len(passes),'complete_property_coverage':True,'parts':records,'merged':merged,'remaining':[x['goal'] for x in merged if not x['partition_passed']]});print('unique',len(passes),len(full),flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
