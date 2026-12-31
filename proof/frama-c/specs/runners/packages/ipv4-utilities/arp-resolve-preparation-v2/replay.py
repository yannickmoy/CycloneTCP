"""Fixed source-bound Resolve schedules; incomplete exports remain diagnostic."""
from pathlib import Path
import argparse,hashlib,importlib.util,json,os,re,signal,subprocess,sys,time
HERE=Path(__file__).resolve().parent
TARGET='arpResolve'
HELPERS=['osGetSystemTime','arpFindEntry','arpChangeState','arpCreateEntry','arpSendRequest','arpFlushQueuedPackets','nicGetLogicalInterface','ipv4SelectSourceAddr']
ENTRIES=['resolveDisabled','resolvePending','resolveReadonlyPending','resolveCached','resolveStale','resolveSelf','resolveLate','resolveDuplicate','resolveFullPermanent','resolveCreateNoInterfaces','resolveMissingState','resolveMissingIp','resolveMissingOutput','resolveNullInterface']
def h(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def load(p):return json.loads(Path(p).read_text())
def save(p,x):
    with p.open('x')as f:json.dump(x,f,indent=2);f.write('\n');f.flush();os.fsync(f.fileno())

def schedule(a):
    c=load(a.consumption);rows=[];variants=load(a.variants)['variants']
    def add(name,args,kind,original=False,variant=None):
        base=list(c['original_argv']if original else c['candidate_argv'])
        if variant:
            i=base.index('-acsl-import');base[i+1]=variants[variant]['path']
        base[1:1]=['-wp-why3-config',str(a.why3.resolve())]
        rows.append({'name':name,'kind':kind,'argv':base+[str(HERE/'contexts.c'),*args],'cwd':c['cwd'],'wall_seconds':90,'original':original,'variant':variant})
    def wp(out,fct):return ['-wp','-wp-rte','-wp-fct',fct,'-rte-initialized',fct,'-warn-invalid-pointer','-wp-init-const','-wp-no-init-summarize-array','-wp-literals','-wp-pruning','-wp-cache','none','-wp-par','1','-wp-timeout','1','-wp-report-json',str(out/'report.json'),'-wp-session',str(out/'session'),'-wp-script','dry','-wp-prover','qed,alt-ergo,z3,cvc5','-wp-model','Typed','-wp-variant-with-terminates','-wp-alias-vars','systemTicks,__fc_heap_status,__fc_errno']
    def eva(entry):
        selected=','.join([TARGET,*HELPERS,entry]);return ['-main',entry,'-then','-warn-invalid-pointer','-rte','-rte-select',selected,'-rte-initialized',selected,'-then','-no-rte','-eva','-eva-msg-key=-initial-state','-eva-precision','4','-eva-no-skip-stdlib-specs','-eva-no-remove-redundant-alarms','-eva-context-depth','2','-eva-context-width','2']
    for mode in ['candidate','original']:
        name='parse-'+mode;out=a.out/name;add(name,['-then','-print','-no-unicode','-audit-prepare',str(out/'audit.json'),'-ocode',str(out/'effective.c')],'zero-goal',mode=='original')
    for f in HELPERS:
        name='wp-'+f;out=a.out/name;add(name,['-then',*wp(out,f),'-then','-report','-report-csv',str(out/'properties.csv')],'independent-helper-wp')
    for entry in ENTRIES:
        name='eva-'+entry;out=a.out/name;add(name,[*eva(entry),'-then','-from-verify-assigns','-show-indirect-deps','-deps','-then','-report','-report-csv',str(out/'properties.csv')],'finite-eva-from')
    for entry in ['resolveDisabled','resolveCached','resolveCreateNoInterfaces']:
        name='eva-original-'+entry;out=a.out/name;add(name,[*eva(entry),'-then','-from-verify-assigns','-show-indirect-deps','-deps','-then','-report','-report-csv',str(out/'properties.csv')],'finite-original-eva-from',True)
    for entry in ['resolveDisabled','resolvePending','resolveCached','resolveStale','resolveFullPermanent','resolveCreateNoInterfaces']:
        name='combined-'+entry;out=a.out/name;add(name,[*eva(entry),'-then','-no-eva',*wp(out,TARGET),'-then','-report','-report-csv',str(out/'properties.csv')],'finite-eva-wp')
    name='wp-'+TARGET;out=a.out/name;add(name,['-then',*wp(out,TARGET),'-then','-report','-report-csv',str(out/'properties.csv')],'independent-wp')
    for behavior in ['pending','disabled','cached']:
        name='wp-behavior-'+behavior;out=a.out/name;add(name,['-then',*wp(out,TARGET),'-wp-bhv',behavior,'-then','-report','-report-csv',str(out/'properties.csv')],'selected-behavior-wp')
    name='wp-caller-requires';out=a.out/name;add(name,['-then',*wp(out,'ipv4SendPacket'),'-wp-prop','@requires','-then','-report','-report-csv',str(out/'properties.csv')],'ordinary-caller-requirements')
    for key in ['missing_state','missing_ip','missing_output','false_post']:
        name='wp-control-'+key;out=a.out/name;add(name,['-then',*wp(out,TARGET),'-then','-report','-report-csv',str(out/'properties.csv')],'negative-target-wp',variant=key)
    for key,entry in [('missing_state','resolveMissingState'),('missing_ip','resolveMissingIp'),('missing_output','resolveMissingOutput'),('false_post','resolvePending'),('false_post','resolveCreateNoInterfaces')]:
        name='eva-control-'+key+'-'+entry;out=a.out/name;add(name,[*eva(entry),'-then','-from-verify-assigns','-show-indirect-deps','-deps','-then','-report','-report-csv',str(out/'properties.csv')],'negative-target-eva',variant=key)
    name='wp-resolveFalsePending';out=a.out/name;add(name,['-then',*wp(out,'resolveFalsePending'),'-then','-report','-report-csv',str(out/'properties.csv')],'negative-constructed-caller-wp')
    assert len(rows)==48 and len({r['name']for r in rows})==48
    return rows

def main():
    p=argparse.ArgumentParser()
    for n in ['consumption','why3','variants','out']:p.add_argument('--'+n,type=Path,required=True)
    p.add_argument('--plan-only',action='store_true');p.add_argument('--parse-only',action='store_true');a=p.parse_args();rows=schedule(a)
    if a.parse_only:rows=[r for r in rows if r['kind']=='zero-goal']
    if a.plan_only:print(json.dumps(rows,indent=2));return
    c=load(a.consumption);assert not a.out.exists();a.out.mkdir(parents=True)
    for path,digest in load(c['generated_inputs']).items():assert h(path)==digest,path
    for path,digest in c['source_sha256'].items():assert h(path)==digest,path
    for item in load(a.variants)['variants'].values():assert h(item['path'])==item['sha256']
    tools=Path(c['root'])/'proof/frama-c/specs/tools';sys.path.insert(0,str(tools));spec=importlib.util.spec_from_file_location('checked_importer',tools/'import_contracts.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
    save(a.out/'schedule.json',rows);statuses=[]
    for row in rows:
        out=a.out/row['name'];out.mkdir();save(out/'command.json',row);start=time.monotonic();timeout=False
        with(out/'proof.log').open('xb')as log:
            child=subprocess.Popen(row['argv'],cwd=row['cwd'],stdout=log,stderr=subprocess.STDOUT,start_new_session=True,env={**os.environ,'PYTHONDONTWRITEBYTECODE':'1'})
            try:rc=child.wait(timeout=row['wall_seconds'])
            except subprocess.TimeoutExpired:
                timeout=True;os.killpg(child.pid,signal.SIGTERM)
                try:rc=child.wait(timeout=3)
                except subprocess.TimeoutExpired:os.killpg(child.pid,signal.SIGKILL);rc=child.wait()
        status={'name':row['name'],'kind':row['kind'],'returncode':rc,'timeout':timeout,'elapsed':time.monotonic()-start,'report_exists':(out/'report.json').exists(),'csv_exists':(out/'properties.csv').exists(),'log_sha256':h(out/'proof.log')};save(out/'status.json',status);statuses.append(status);print(json.dumps(status),flush=True)
        if row['kind']=='zero-goal':
            assert rc==0 and not timeout,'Parse failure; stop subsequent stages'
            expected=c['original_effective']if row['original']else c['candidate_effective'];found={x['function']:re.sub(r'\s+',' ',x['body']).strip()for x in m.extract((out/'effective.c').read_text())if x['function']in expected};assert found==expected,'Unexpected effective contract merge'
            save(out/'consumption-check.json',{'all_interfaces':len(expected),'matched':True,'original':row['original']})
    save(a.out/'statuses.json',statuses);save(a.out/'result.json',{'stages':len(rows),'statuses':statuses,'scope':'Same-source guarded candidate; canonical helper specifications remain assumptions until independently closed. Actual bodies retained for finite contexts; selected behaviors/caller cuts do not constitute full safety. No aggregate goal certificate.','reviewed':False,'accepted':False,'certified':False})

if __name__=='__main__':main()
