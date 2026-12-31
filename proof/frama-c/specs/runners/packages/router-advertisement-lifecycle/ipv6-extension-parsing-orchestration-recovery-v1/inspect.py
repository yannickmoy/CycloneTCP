"""Preserve interrupted evidence and generate only the two unstarted assessment recipes."""
from pathlib import Path
import argparse,json,hashlib,datetime,os
p=argparse.ArgumentParser();p.add_argument('--evidence',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();e=a.evidence.resolve();a.out.mkdir();h=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
assert not (e/'assess1-full/inputs-after.json').exists() and not (e/'assess1-full/freeze.json').exists() and not (e/'assess1-status.json').exists()
before=json.loads((e/'assess1-full/inputs-before.json').read_text());mismatch=[{'path':p,'before':v,'current':h(p) if Path(p).is_file() else None} for p,v in before.items() if not Path(p).is_file() or h(p)!=v];assert not mismatch,mismatch
schedule=json.loads((e/'plans2/schedule.json').read_text())['phases']['assessment'];stages=json.loads((e/'assess1/stages.json').read_text());assert len(schedule)==11 and len(stages)==8
assert [r['name'] for r in stages]==[r['name'] for r in schedule[:8]];completed=[]
for row in stages:
 d=e/'assess1'/row['name'];assert row['wrapper_exit']==0 and row['analysis']=={'returncode':0}
 receipt=json.loads((d/'reuse-run.json').read_text());assert receipt['analysis']=={'returncode':0} and receipt['dependencies_equal'] is True
 assert json.loads((d/'reuse-inputs-before.json').read_text())==json.loads((d/'reuse-inputs-after.json').read_text())
 completed.append({'name':row['name'],'reuse_receipt_sha256':h(d/'reuse-run.json'),'report_sha256':h(d/'report.json') if (d/'report.json').exists() else None,'qualification':'Inner original-source reuse capture closed. Entire historical outer runtime interval lacks its after-manifest; current equality is a later observation, not recovered historical closure.'})
interrupted=e/'assess1'/schedule[8]['name'];assert schedule[8]['name']=='independent-ipv6SkipExtensionHeaders';assert (interrupted/'analysis.argv.json').is_file() and (interrupted/'analysis.log').is_file();assert not (interrupted/'analysis.status.json').exists() and not (interrupted/'report.json').exists()
assert [r['name'] for r in schedule[9:]]==['context-ipv6ParseOptions','independent-ipv6ParseOptions']
for row in schedule[9:]:assert not (e/'assess1'/row['name']).exists()
plans=a.out/'plans';plans.mkdir();rows=[]
for row in schedule[9:]:
 src=e/'plans2'/row['analysis'];dst=plans/row['analysis'];dst.write_bytes(src.read_bytes());rows.append(row|{'sha256':h(src)})
(plans/'schedule.json').write_text(json.dumps({'phases':{'assessment-continuation':[{'name':r['name'],'analysis':r['analysis']} for r in rows]},'qualification':'Two never-started stages only; no replay of completed8 or interrupted initial Skip. Original fixed final mode remains planned separately.'},indent=2)+'\n')
observed={'observed_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'session_exit_observation':143,'cause':'Unknown. Launcher/last-log timing is consistent with an external session lifetime interruption; no attribution asserted.','before_manifest_sha256':h(e/'assess1-full/inputs-before.json'),'current_inputs_equal_observation':True,'current_input_count':len(before),'historical_outer_closure_available':False,'completed_inner_stages':completed,'interrupted_stage':{'name':interrupted.name,'argv_sha256':h(interrupted/'analysis.argv.json'),'log_sha256':h(interrupted/'analysis.log'),'wp_report_missing':True,'attempt_not_replayed':True},'unstarted_continuation':rows,'per_analyzer_limits_unchanged':{'wall_seconds':100,'prover_seconds':1,'prover_jobs':1},'reviewed':False,'accepted':False,'certified':False}
(a.out/'inspection.json').write_text(json.dumps(observed,indent=2)+'\n');os.sync();print('Historical interruption preserved; current input equality',len(before),'completed8/partial1/unstarted2')
