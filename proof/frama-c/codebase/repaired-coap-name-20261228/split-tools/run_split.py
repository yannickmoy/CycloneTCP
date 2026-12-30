import json,subprocess,pathlib,re,collections,csv
a=pathlib.Path(__file__).resolve().parent;w=a.parent;r=w/'CycloneTCP';o=w/'coap-split-validation';o.mkdir();results={}
def run(name,cmd,limit):
 d=o/name;d.mkdir();(d/'argv.json').write_text(json.dumps(cmd,indent=2)+'\n')
 with (d/'command.log').open('wb') as log:
  try:p=subprocess.run(cmd,cwd=r,stdout=log,stderr=subprocess.STDOUT,timeout=limit);s={'exit':p.returncode}
  except subprocess.TimeoutExpired:s={'timeout':limit}
 (d/'status.json').write_text(json.dumps(s,indent=2)+'\n');results[name]=s;print(name,s,flush=True);return s
c=json.loads((a/'eva-argv.json').read_text());c[c.index('-save')+1]=str(o/'eva/eva.sav');c[c.index('-report-csv')+1]=str(o/'eva/properties.csv');s=run('eva',c,90);assert s=={'exit':0};allgoals=[]
for name,fn in [('target','coapGetParamName'),('caller','proofEvaGeneratedEntry')]:
 c=[c[0],'-load',str(o/'eva/eva.sav')]+json.loads((a/'wp-tail.json').read_text());c[c.index('-wp-fct')+1]=fn
 for flag,file in [('-wp-report-json','report.json'),('-wp-session','session'),('-report-csv','properties.csv')]:c[c.index(flag)+1]=str(o/name/file)
 run(name,c,120)
 p=o/name/'report.json'
 if p.exists():
  g=json.loads(p.read_text());assert g;assert re.findall(r'\[wp\] (\d+) goals? scheduled',(o/name/'command.log').read_text())==[str(len(g))];results[name].update(scheduled=len(g),valid=sum(x['passed'] for x in g));allgoals+=g
assert len(allgoals)==len({(x['goal'],x.get('behavior')) for x in allgoals});(o/'results.json').write_text(json.dumps(results,indent=2)+'\n');print(results,flush=True)
