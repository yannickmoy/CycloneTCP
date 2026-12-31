"""Fixed15-second canonical imported baseline; never a proof certificate."""
from pathlib import Path
import argparse,hashlib,json,os,signal,subprocess,time
def h(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def load(p):return json.loads(Path(p).read_text())
def save(p,x):
    with p.open('x')as f:json.dump(x,f,indent=2);f.write('\n');f.flush();os.fsync(f.fileno())
def main():
    p=argparse.ArgumentParser()
    for n in ['consumption','contexts','why3','out']:p.add_argument('--'+n,type=Path,required=True)
    p.add_argument('--plan-only',action='store_true');a=p.parse_args();c=load(a.consumption);rows=[]
    base=list(c['original_argv']);base[1:1]=['-wp-why3-config',str(a.why3)];base.append(str(a.contexts))
    def wp(out):return ['-wp','-wp-rte','-wp-fct','arpResolve','-rte-initialized','arpResolve','-wp-init-const','-wp-no-init-summarize-array','-wp-literals','-wp-pruning','-wp-cache','none','-wp-par','1','-wp-timeout','1','-wp-prover','qed,alt-ergo,z3,cvc5','-wp-model','Typed','-wp-report-json',str(out/'report.json'),'-wp-session',str(out/'session'),'-wp-script','dry']
    eva=['-main','resolveDisabled','-then','-rte','-rte-select','arpResolve,arpFindEntry,resolveDisabled','-rte-initialized','arpResolve,arpFindEntry,resolveDisabled','-then','-no-rte','-eva','-eva-msg-key=-initial-state','-eva-precision','4','-eva-no-skip-stdlib-specs','-eva-no-remove-redundant-alarms']
    for name,args in [('wp-general',['-then',*wp(a.out/'wp-general')]),('eva-disabled',eva),('combined-disabled',[*eva,'-then','-no-eva',*wp(a.out/'combined-disabled')])]:
        rows.append({'name':name,'argv':[base[0],'-cache',str(a.out/name/'cache'),'-state',str(a.out/name/'state'),*base[1:]]+args+['-then','-report','-report-csv',str(a.out/name/'properties.csv')],'cwd':c['cwd'],'wall_seconds':15})
    if a.plan_only:print(json.dumps(rows,indent=2));return
    assert not a.out.exists();a.out.mkdir(parents=True)
    for f,d in load(c['generated_inputs']).items():assert h(f)==d
    save(a.out/'schedule.json',rows);statuses=[]
    for row in rows:
        out=a.out/row['name'];out.mkdir();save(out/'command.json',row);timed=False;start=time.monotonic()
        with(out/'proof.log').open('xb')as log:
            child=subprocess.Popen(row['argv'],cwd=row['cwd'],stdout=log,stderr=subprocess.STDOUT,start_new_session=True)
            try:rc=child.wait(timeout=15)
            except subprocess.TimeoutExpired:
                timed=True;os.killpg(child.pid,signal.SIGTERM)
                try:rc=child.wait(timeout=3)
                except subprocess.TimeoutExpired:os.killpg(child.pid,signal.SIGKILL);rc=child.wait()
        status={'name':row['name'],'returncode':rc,'timeout':timed,'elapsed':time.monotonic()-start,'json_exists':(out/'report.json').exists(),'csv_exists':(out/'properties.csv').exists(),'log_sha256':h(out/'proof.log')};save(out/'status.json',status);statuses.append(status)
    save(a.out/'result.json',{'statuses':statuses,'scope':'Original canonical sidecars and actual bodies after checked original-body import. Fixed15s diagnostic baseline; finite disabled context distinct from general target. Missing/partial exports and failed paths remain nonpositive. No accepted proof or aggregation with candidate outcomes.','reviewed':False,'accepted':False,'certified':False})
    print(json.dumps(statuses))
if __name__=='__main__':main()
