#!/usr/bin/env python3
"""Read-only explicit-path evidence validator; solver variance is preserved."""
from pathlib import Path
import argparse,collections,hashlib,json,re
HEADER=['directory','file','line','function','property kind','status','property']
def h(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def csv_rows(p):
 raw=p.read_bytes();lines=raw.splitlines(keepends=True);rows=[];rebuilt=[]
 for n,line in enumerate(lines,1):
  ending=b'\r\n' if line.endswith(b'\r\n') else b'\n' if line.endswith(b'\n') else b'';body=line[:-len(ending)] if ending else line;fields=body.split(b'\t');assert len(fields)==7,(str(p),n,fields)
  text=[x.decode('utf-8') for x in fields];rows.append(text);rebuilt.append(b'\t'.join(x.encode('utf-8') for x in text)+ending)
 assert rows[0]==HEADER and b''.join(rebuilt)==raw
 return {'raw_sha256':h(p),'literal_bytes_preserved':True,'rows':rows[1:],'duplicate_multiplicity':sum(n-1 for n in collections.Counter(tuple(x) for x in rows[1:]).values())}
def key(g):return (g['function'],g['goal'],g.get('behavior') or '',g['property'])
def wp(stage,status,argv):
 p=stage/'report.json';text=(stage/'proof.log').read_text();announced=re.findall(r'\[wp\] (\d+) goals? scheduled',text);present=p.exists();raw=p.read_bytes() if present else None;parsed=None;error=None
 if present:
  try:parsed=json.loads(raw)
  except (ValueError,UnicodeError) as e:error=repr(e)
 complete=status['returncode']==0 and status['timeout'] is False and isinstance(parsed,list) and bool(parsed)
 result={'report_present':present,'sha256':h(p) if present else None,'bytes':len(raw) if raw is not None else None,'parse_error':error,'announced':announced,'completed':complete,'diagnostic_only':not complete,'goals':[]}
 if not complete:return result
 assert announced==[str(len(parsed))]
 fns=argv[argv.index('-wp-fct')+1].split(',');assert argv[argv.index('-wp-par')+1]=='1' and argv[argv.index('-wp-timeout')+1]=='1' and argv[argv.index('-wp-model')+1]=='Typed'
 for g in parsed:
  assert all(isinstance(g[x],str) and g[x] for x in ['function','goal','property','file','verdict']);assert g['function'] in fns and type(g['passed']) is bool and g['passed']==(g['verdict']=='valid') and type(g['line']) is int
  assert bool(re.search(r'_assert_rte(?:_|$)',g['goal']))==bool(re.search(r'_assert_rte(?:_|$)',g['property']))
 assert len({key(g) for g in parsed})==len(parsed) and len({(g['goal'],g.get('behavior') or '') for g in parsed})==len(parsed)
 result.update(goals=parsed,goal_keys=[key(g) for g in parsed],passed=sum(g['passed'] for g in parsed),total=len(parsed),rte_total=sum(bool(re.search(r'_assert_rte(?:_|$)',g['goal'])) for g in parsed),rte_passed=sum(g['passed'] and bool(re.search(r'_assert_rte(?:_|$)',g['goal'])) for g in parsed));return result

def main():
 p=argparse.ArgumentParser();p.add_argument('--formal',type=Path,required=True);p.add_argument('--out',type=Path,required=True);p.add_argument('--freeze',type=Path,action='append',default=[]);a=p.parse_args();assert not a.out.exists();stages=json.loads((a.formal/'schedule.json').read_text());assert len({r['name'] for r in stages})==len(stages);result={'stages':{},'overlaps':[],'capture_integrity':[],'reviewed':False,'accepted':False,'certified':False}
 for directory in a.freeze:
  before=json.loads((directory/'inputs-before.json').read_text());after=json.loads((directory/'inputs-after.json').read_text());assert before==after and json.loads((directory/'freeze.json').read_text())['stable'];result['capture_integrity'].append({'path':str(directory),'inputs':len(before),'before_sha256':h(directory/'inputs-before.json'),'after_sha256':h(directory/'inputs-after.json'),'historical_stable':True,'current_rehash':'not inferred; source packages may gain later files after closed phases'})
 for row in stages:
  stage=a.formal/row['name'];assert json.loads((stage/'command.json').read_text())==row;status=json.loads((stage/'status.json').read_text());assert h(stage/'proof.log')==status['log_sha256'];item={'status':status,'kind':row['kind'],'argv':row['argv']}
  if 'wp' in row['kind']:item['wp']=wp(stage,status,row['argv'])
  csv=stage/'properties.csv'
  if csv.exists():
   data=csv_rows(csv);item['properties']=data
   relevant=[r for r in data['rows'] if r[3] in ['dnsSdResponderChangeState','osGetSystemTime','osAcquireMutex','osReleaseMutex','netLock','netUnlock','dnsSdResponderTick','callbackMutate','quiet','mutating','falseQuiet','falseCallbackState','missingEvent','nullContext','tickTieBreak']]
   item['selected_status_counts']={f:dict(collections.Counter(r[5] for r in relevant if r[3]==f)) for f in sorted({r[3] for r in relevant})}
   item['from_rows']=[r for r in relevant if r[4]=='from clause']
   context_paths=[Path(x) for x in row['argv'] if x.endswith('/contexts.c')];assert len(context_paths)==1
   source=context_paths[0];source_lines=source.read_text().splitlines();controls=[];log=(stage/'proof.log').read_text()
   for label,owner in [('negative_post','falseQuiet'),('negative_general_state','falseCallbackState')]:
    matches=[i+1 for i,line in enumerate(source_lines) if 'assert '+label+':' in line];assert len(matches)==1;line=matches[0]
    matched=[r for r in relevant if r[3]==owner and r[4]=='user assertion' and r[2]==str(line) and (Path(r[0])/r[1]).resolve()==source.resolve()]
    assert len(matched)<=1
    blocks=re.findall(r'\[eva:final-states\] Values at end of function dnsSdResponderChangeState:\n(.*?)(?=\[eva:|\Z)',log,re.S)
    reached=[b for b in blocks if 'service.state ∈' in b and 'NON TERMINATING FUNCTION' not in b]
    alarm="assertion '"+label+"' got status invalid (stopping propagation)."
    # Earlier failed requirements remain an explicit disqualifier. Dead rows
    # belonging to unrelated fixtures are not reached requirements.
    alarm_prefix=log.split(alarm,1)[0] if alarm in log else ''
    earlier_invalid=bool(re.search(r'(?:precondition|requires|function contract).*?(?:invalid|unknown)',alarm_prefix,re.I))
    effective=bool(status['returncode']==0 and status['timeout'] is False and matched and matched[0][5]=='Invalid or unreachable' and alarm in log and reached and not earlier_invalid)
    controls.append({'label':label,'owner':owner,'source':str(source),'source_sha256':h(source),'line':line,'source_line':source_lines[line-1],'row':matched[0] if matched else None,'alarm_present':alarm in log,'target_end_blocks':blocks,'target_nonbottom_exit_observed':bool(reached),'earlier_invalid_or_unknown_requirement_text':earlier_invalid,'effective_invalid':effective,'scope':'Finite assertion rejection after a separately observed target exit; does not establish a general callback theorem.'})
   item['controls']=controls
   item['requirement_control_rows']=[r for r in relevant if r[3] in ['missingEvent','nullContext'] and r[4].startswith('precondition')]

  result['stages'][row['name']]=item
 for n,x in result['stages'].items():
  if not x.get('wp',{}).get('completed'):continue
  for m,y in result['stages'].items():
   if m<=n or not y.get('wp',{}).get('completed'):continue
   both=set(map(tuple,x['wp']['goal_keys']))&set(map(tuple,y['wp']['goal_keys']))
   if both:result['overlaps'].append({'stages':[n,m],'keys':sorted(both),'aggregate_allowed':False})
 a.out.mkdir(parents=True);(a.out/'result.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps({'stages':len(stages),'wp':{n:[x['wp'].get('passed'),x['wp'].get('total'),x['wp']['completed']] for n,x in result['stages'].items() if 'wp' in x},'overlapping_stage_pairs':len(result['overlaps'])}))
if __name__=='__main__':main()
