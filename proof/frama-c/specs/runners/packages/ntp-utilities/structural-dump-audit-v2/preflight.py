"""Synthetic reader controls only; no analyzed target result is generated."""
from pathlib import Path
import argparse,json
from readers02 import rows,wp
from validate import stream_log,recognized_target_exit,read_properties
p=argparse.ArgumentParser();p.add_argument('--out',type=Path,required=True);p.add_argument('--formal',type=Path,required=True);p.add_argument('--contexts',type=Path,required=True);a=p.parse_args();assert not a.out.exists();a.out.mkdir(parents=True)
observations=[]
def record(name,expected,actual):
 assert actual==expected,(name,actual,expected)
 observations.append({'name':name,'expected':expected,'actual':actual})
def rejects(action):
 try:action()
 except (AssertionError,KeyError,UnicodeError,ValueError):return True
 return False
header=b'directory\tfile\tline\tfunction\tproperty kind\tstatus\tproperty\r\n'
line=b'/tmp\tx.c\t1\tx\tuser assertion\tUnknown\tassert p;\r\n'
raw=header+line+line+b'/tmp\tx.c\t2\tx\tcomplete behaviors\tValid\tcomplete\r\n a, b\r\n'
f=a.out/'literal.tsv';f.write_bytes(raw);r=rows(f)
record('literal-seven-fields-and-duplicate',True,r['literal_bytes_preserved'] and r['duplicate_multiplicity']==1 and r['rows'][-1][-1]=='complete\r\n a, b')
for name,text in [('six-fields',header+b'a\tb\tc\td\te\tf\n'),('wrong-continuation',header+line+b' not_behavior_list\n')]:
 f=a.out/(name+'.tsv');f.write_bytes(text);record(name,True,rejects(lambda:rows(f)))
argv=['-wp-fct','target','-wp-par','1','-wp-timeout','1','-wp-model','Typed']
goal={'function':'target','goal':'g','property':'p','file':'synthetic.c','line':1,'passed':True,'verdict':'valid'}
cases=[('completed',0,False,[goal],'1',True),('timeout-partial',-15,True,'MALFORMED','1',False),('failed-nonempty',1,False,[goal],'1',False),('empty',0,False,[],'0',False)]
for name,rc,timeout,data,count,want in cases:
 d=a.out/name;d.mkdir();(d/'proof.log').write_text('[wp] '+count+' goal scheduled\n');(d/'report.json').write_text(data if isinstance(data,str) else json.dumps(data));result=wp(d,{'returncode':rc,'timeout':timeout},argv);record(name,want,result['completed']);record(name+'-diagnostic',not want,result['diagnostic_only'])
d=a.out/'empty-without-announcement';d.mkdir();(d/'proof.log').write_text('[wp] No proof obligations\n');(d/'report.json').write_text('[]');r=wp(d,{'returncode':0,'timeout':False},argv);record('empty-without-numeric-announcement',False,r['completed'])
for name,data,count in [('verdict-disagreement',[{**goal,'passed':False}],'1'),('duplicate',[goal,goal],'2'),('count-disagreement',[goal],'2')]:
 d=a.out/name;d.mkdir();(d/'proof.log').write_text('[wp] '+count+' goals scheduled\n');(d/'report.json').write_text(json.dumps(data));record(name,True,rejects(lambda:wp(d,{'returncode':0,'timeout':False},argv)))
for name,lines,want in [('structural-exit',['  nonceLen ∈ {0}'],True),('structural-no-effects',['  NO EFFECTS'],True),('structural-stream',['  S___fc_stderr[0..1] ∈ [--..--]'],True),('structural-stream-bottom',['  S___fc_stderr[0..1] ∈ ⊥'],False),('structural-stream-bottom-spaces',['  S___fc_stderr[0..1] ∈   ⊥'],False),('nontermination',['NON TERMINATING FUNCTION','  nonceLen ∈ {31}'],False),('bottom',['  nonceLen ∈ ⊥'],False),('unrecognized',['  unrelated ∈ {1}'],False),('empty',[],False)]:
 record('exit-'+name,want,bool(recognized_target_exit([{'lines':lines}])))
for name,line,want in [('valid',"  assertion 'rte,mem_access' got status valid.\n",False),('invalid',"  assertion 'rte,mem_access' got status invalid (stopping propagation).\n",True),('unknown',"  assertion 'rte,initialization' got status unknown.\n",True),('generic-stop',"  stopping propagation after invalid storage\n",True),('own-false',"  assertion 'negative_post' got status invalid (stopping propagation).\n",False)]:
 f=a.out/(name+'.log');f.write_text(line+'[eva:final-states] Values at end of function ntpDumpNtsAeadExtension:\n  nonceLen ∈ {0}\n');r=stream_log(f);record('cut-'+name,want,bool(r['runtime_cut_lines']));record('own-target-'+name,True,bool(recognized_target_exit(r['target_end_blocks'])))
bad=a.out/'interrupted-partial.tsv';bad.write_bytes(b'partial\trow\xff')
r=read_properties(bad,{'returncode':-15,'timeout':True});record('interrupted-malformed-csv-is-diagnostic',True,r['diagnostic_only'] and r['data'] is None and bool(r['parse_error']))
record('successful-malformed-csv-rejected',True,rejects(lambda:read_properties(bad,{'returncode':0,'timeout':False})))
source_lines=a.contexts.read_text().splitlines()
for fn in ['falseStructuralShort','falseStructuralEmpty','falseStructuralInvalid']:
 matches=[(i,line) for i,line in enumerate(source_lines,1) if line.startswith('void '+fn+'(') and 'assert negative_post: \\false;' in line]
 assert len(matches)==1;number,line=matches[0];table=rows(a.formal/('eva-'+fn)/'properties.csv')
 actual=[row for row in table['rows'] if row[3]==fn and row[4]=='user assertion' and row[2]==str(number) and (Path(row[0])/row[1]).resolve()==a.contexts.resolve()]
 record('actual-csv-literal-'+fn,True,len(actual)==1 and actual[0][6]==r'\false')
(a.out/'result.json').write_text(json.dumps({'scope':'Synthetic validator regression controls, not Frama proof exports or target executions. All synthetic files confined to this directory. Actual analysis reports remain untouched.','controls':observations},indent=2)+'\n')
print(json.dumps({'reader_controls':len(observations)}))
