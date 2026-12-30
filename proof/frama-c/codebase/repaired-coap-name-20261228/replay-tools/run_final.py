import json,subprocess,pathlib,re,csv,collections,sys
a=pathlib.Path(__file__).resolve().parent;w=a.parent;r=w/'CycloneTCP';out=w/'coap-final-validation';out.mkdir();results={}
def run(name,cmd,timeout):
 d=out/name;d.mkdir();(d/'argv.json').write_text(json.dumps(cmd,indent=2)+'\n')
 with (d/'command.log').open('wb') as log:
  try:p=subprocess.run(cmd,cwd=r,stdout=log,stderr=subprocess.STDOUT,timeout=timeout);status={'exit':p.returncode}
  except subprocess.TimeoutExpired:status={'timeout':timeout}
 (d/'status.json').write_text(json.dumps(status,indent=2)+'\n');results[name]=status;print(name,status,flush=True);return d
for name,source in [('independent','independent-argv.json'),('negative','negative-argv.json')]:
 cmd=json.loads((a/source).read_text());d=out/name
 for flag,file in [('-wp-report-json','report.json'),('-wp-session','session')]:cmd[cmd.index(flag)+1]=str(d/file)
 run(name,cmd,120 if name=='independent' else 60)
cmd=['python3',str(a/'caller.py'),'--run',str(r/'proof/frama-c/codebase/out-repaired-coap-name-01'),'--out',str(out/'caller-evidence')]
run('caller-driver',cmd,150)
run('native-driver',['python3',str(a/'run_regressions.py'),'coap','--out',str(out/'native-evidence')],120)
for name,want in [('independent',(26,26)),('negative',(0,1))]:
 d=out/name;g=json.loads((d/'report.json').read_text());assert len({(x['goal'],x.get('behavior')) for x in g})==len(g);assert re.findall(r'\[wp\] (\d+) goals? scheduled',(d/'command.log').read_text())==[str(len(g))];assert all(x['passed']==(x['verdict']=='valid') for x in g);assert (sum(x['passed'] for x in g),len(g))==want;results[name].update(valid=want[0],scheduled=want[1])
p=out/'caller-evidence/coapGetParamName';g=json.loads((p/'report.json').read_text());assert len(g)==14 and all(x['passed'] for x in g);rows=list(csv.DictReader((p/'properties.csv').open(),delimiter='\t'));rows=[x for x in rows if x['function'] in ['coapGetParamName','proofEvaGeneratedEntry']];assert len(rows)==77 and all(x['status']=='Valid' for x in rows);assert any(x['property kind']=='from clause' for x in rows);results['caller-driver'].update(scheduled=14,valid=14,selected_properties=77)
assert json.loads((out/'native-evidence/result.json').read_text())['passed'];assert all(x.get('exit')==0 for x in results.values());(out/'results.json').write_text(json.dumps(results,indent=2)+'\n')
