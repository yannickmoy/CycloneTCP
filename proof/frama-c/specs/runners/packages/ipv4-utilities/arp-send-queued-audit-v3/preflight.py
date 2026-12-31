"""Synthetic reader controls only; no analyzed target result is generated."""
from pathlib import Path
import argparse,json
from readers02 import rows,wp,h,source_witness,QUANTIFIER_HEAD,QUANTIFIER_TAILS,SOURCE_CLAUSES
from validate import stream_log,recognized_target_exit,read_properties,bind_goal_source
p=argparse.ArgumentParser();p.add_argument('--out',type=Path,required=True);p.add_argument('--formal',type=Path,required=True);p.add_argument('--contexts',type=Path,required=True);p.add_argument('--nic-source',type=Path,required=True);a=p.parse_args();assert not a.out.exists();a.out.mkdir(parents=True)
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
# Exact physical multiline property preservation; no arbitrary continuation accepted.
for index,tail in enumerate(QUANTIFIER_TAILS):
 for newline in ['\n','\r\n']:
  lead='core\tnic.c\t73\tnicGetLogicalInterface\tprecondition\tUnknown\t'+QUANTIFIER_HEAD
  text=('\t'.join(['directory','file','line','function','property kind','status','property'])+newline+lead+newline+tail+newline+lead+newline+tail+newline).encode()
  q=a.out/('quantified-'+str(index)+'-'+str(len(newline))+'.tsv');q.write_bytes(text);data=rows(q)
  record('quantified-literal-'+str(index)+'-'+str(len(newline)),True,data['literal_bytes_preserved'] and data['duplicate_multiplicity']==1 and data['rows'][0][6]==QUANTIFIER_HEAD+newline+tail)
base='core\tethernet.c\t523\tethSendFrame\tprecondition of nicGetLogicalInterface\tUnknown\t'+QUANTIFIER_HEAD+'\n'
for name,body in [('wrong-target',base.replace('ethSendFrame','other')+QUANTIFIER_TAILS[0]+'\n'),('wrong-kind',base.replace('precondition of nicGetLogicalInterface','postcondition')+QUANTIFIER_TAILS[0]+'\n'),('changed-formula',base+QUANTIFIER_TAILS[0].replace('0 .. 5','0 .. 6')+'\n'),('extra-continuation',base+QUANTIFIER_TAILS[0]+'\n'+QUANTIFIER_TAILS[1]+'\n'),('named-member',base.replace(QUANTIFIER_HEAD,'∀ struct _Other *node;')+QUANTIFIER_TAILS[0]+'\n')]:
 q=a.out/(name+'.tsv');q.write_bytes(header+body.encode());record('quantified-reject-'+name,True,rejects(lambda:rows(q)))
witness=source_witness(a.nic_source,{str(a.nic_source.resolve()):h(a.nic_source)})
record('quantified-original-source-witness',True,len(witness['clauses'])==2)
record('quantified-source-missing',True,rejects(lambda:source_witness(a.nic_source,{})))
q=a.out/'changed-nic.c';q.write_text(a.nic_source.read_text().replace('nicLogicalReached(interface,node,k) ==>','nicLogicalReached(interface,node,k) <==>'))
record('quantified-source-changed-clause',True,rejects(lambda:source_witness(q,{str(q.resolve()):h(q)})))
q.write_text(a.nic_source.read_text());prior=h(q);q.write_text(q.read_text()+'\n')
record('quantified-source-changed-hash',True,rejects(lambda:source_witness(q,{str(q.resolve()):prior})))
argv=['-wp-fct','target','-wp-par','1','-wp-timeout','1','-wp-model','Typed']
goal={'function':'target','goal':'g','property':'p','file':'synthetic.c','line':1,'passed':True,'verdict':'valid'}
cases=[('completed',0,False,[goal],'1',True),('timeout-partial',-15,True,'MALFORMED','1',False),('failed-nonempty',1,False,[goal],'1',False),('empty',0,False,[],'0',False)]
for name,rc,timeout,data,count,want in cases:
 d=a.out/name;d.mkdir();(d/'proof.log').write_text('[wp] '+count+' goal scheduled\n');(d/'report.json').write_text(data if isinstance(data,str) else json.dumps(data));result=wp(d,{'returncode':rc,'timeout':timeout},argv);record(name,want,result['completed']);record(name+'-diagnostic',not want,result['diagnostic_only'])
d=a.out/'empty-without-announcement';d.mkdir();(d/'proof.log').write_text('[wp] No proof obligations\n');(d/'report.json').write_text('[]');r=wp(d,{'returncode':0,'timeout':False},argv);record('empty-without-numeric-announcement',False,r['completed'])
for name,data,count in [('verdict-disagreement',[{**goal,'passed':False}],'1'),('duplicate',[goal,goal],'2'),('count-disagreement',[goal],'2')]:
 d=a.out/name;d.mkdir();(d/'proof.log').write_text('[wp] '+count+' goals scheduled\n');(d/'report.json').write_text(json.dumps(data));record(name,True,rejects(lambda:wp(d,{'returncode':0,'timeout':False},argv)))
for name,fn,lines,want in [('zero','arpSendQueuedPackets',[' e.queueSize ∈ {0}'],True),('global-zero','arpSendQueuedPackets',[' send_fixture_entry.queueSize ∈ {0}'],True),('nonzero','arpSendQueuedPackets',[' e.queueSize ∈ {2}'],False),('wrong-target','entry',[' e.queueSize ∈ {0}'],False),('bottom','arpSendQueuedPackets',[' e.queueSize ∈ ⊥'],False),('bottom-spaces','arpSendQueuedPackets',[' e.queueSize ∈   ⊥'],False),('nontermination','arpSendQueuedPackets',['NON TERMINATING FUNCTION',' e.queueSize ∈ {0}'],False),('state-only','arpSendQueuedPackets',[' e.state ∈ {0}'],False),('no-effects','arpSendQueuedPackets',[' NO EFFECTS'],False),('empty','arpSendQueuedPackets',[],False)]:
 record('exit-'+name,want,bool(recognized_target_exit([{'function':fn,'lines':lines}])))
for name,lines,want in [('wrong-object',['  other.queueSize ∈ {0}'],False),('nested-count',['  e.queue[0].queueSize ∈ {0}'],False),('owned-continuation',['  e.state ∈ {0}','   .queueSize ∈ {0}'],True),('wrong-owned-continuation',['  other.state ∈ {0}','   .queueSize ∈ {0}'],False),('grouped-wrapped-unrecognized',['  send_fixture_entry.state ∈ {0}','   {.queueSize; .queue[0]} ∈','   {0}'],False)]:
 record('exit-binding-'+name,want,bool(recognized_target_exit([{'function':'arpSendQueuedPackets','lines':lines}])))
for name,line,want in [('valid',"  assertion 'rte,mem_access' got status valid.\n",False),('invalid',"  assertion 'rte,mem_access' got status invalid (stopping propagation).\n",True),('unknown',"  assertion 'rte,initialization' got status unknown.\n",True),('generic-stop',"  stopping propagation after invalid storage\n",True),('own-false',"  postcondition 'negative_post' got status invalid (stopping propagation).\n",False)]:
 f=a.out/(name+'.log');f.write_text(line+'[eva:final-states] Values at end of function arpSendQueuedPackets:\n  e.queueSize ∈ {0}\n');r=stream_log(f);record('cut-'+name,want,bool(r['runtime_cut_lines']));record('own-target-'+name,True,bool(recognized_target_exit(r['target_end_blocks'])))
bad=a.out/'interrupted-partial.tsv';bad.write_bytes(b'partial\trow\xff')
r=read_properties(bad,{'returncode':-15,'timeout':True});record('interrupted-malformed-csv-is-diagnostic',True,r['diagnostic_only'] and r['data'] is None and bool(r['parse_error']))
record('successful-malformed-csv-rejected',True,rejects(lambda:read_properties(bad,{'returncode':0,'timeout':False})))
source_lines=a.contexts.read_text().splitlines()
for fn in ['falseInactive','falseEmpty','falsePending']:
 matches=[(i,line)for i,line in enumerate(source_lines,1)if line.startswith('void '+fn+'(')]
 assert len(matches)==1;number,line=matches[0];number-=1;assert source_lines[number-1]==r'/*@ ensures negative_post: \false; */';table=rows(a.formal/('eva-'+fn)/'properties.csv')
 actual=[row for row in table['rows']if row[3]==fn and row[4]=='postcondition'and row[2]==str(number)and(Path(row[0])/row[1]).resolve()==a.contexts.resolve()]
 record('actual-csv-literal-'+fn,True,len(actual)==1 and actual[0][6]==r'negative_post: \false')
source=a.out/'bound-source.c';source.write_text('void target(void) {}\n');g={**goal,'file':str(source),'line':1};bound={str(source.resolve()):h(source)}
record('goal-source-actual-manifest-match',True,bind_goal_source(g,a.out,bound)['physical_line_available'])
record('goal-source-missing-input',True,rejects(lambda:bind_goal_source(g,a.out,{})))
source.write_text('void changed(void) {}\n');record('goal-source-changed-input',True,rejects(lambda:bind_goal_source(g,a.out,bound)))
(a.out/'result.json').write_text(json.dumps({'scope':'Synthetic validator regression controls, not Frama proof exports or target executions. All synthetic files confined to this directory. Actual analysis reports remain untouched.','controls':observations},indent=2)+'\n')
print(json.dumps({'reader_controls':len(observations)}))
