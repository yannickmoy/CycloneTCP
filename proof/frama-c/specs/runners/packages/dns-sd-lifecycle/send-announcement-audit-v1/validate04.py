"""Read-only explicit-phase validator; incomplete exports remain diagnostic."""
from pathlib import Path
import argparse,collections,hashlib,json,re
from readers import h,rows,wp
SELECT={'dnsSdResponderSendAnnouncement','dnsSdResponderTick','dnsEncodeName','mdnsEncodeName','dnsSdResponderFormatServiceEnumPtrRecord','dnsSdResponderFormatPtrRecord','dnsSdResponderFormatSrvRecord','dnsSdResponderFormatTxtRecord','mdnsCreateMessage','mdnsDeleteMessage','mdnsSendMessage','udpAllocBuffer','ipAllocBuffer','ethAllocBuffer','netBufferAlloc','netBufferFree','netBufferSetLength','ordinary','invalidService','nullInterface','initializedNullInterface','missingContext','nullService','falseReturn'}
def main():
 p=argparse.ArgumentParser();p.add_argument('--formal',type=Path,required=True);p.add_argument('--map',type=Path,required=True);p.add_argument('--out',type=Path,required=True);p.add_argument('--freeze',type=Path,action='append',default=[]);a=p.parse_args();assert not a.out.exists();stages=json.loads((a.formal/'schedule.json').read_text());expected=json.loads(a.map.read_text())['plans'];assert stages==expected and len(stages)==21 and len({r['name'] for r in stages})==21;result={'stages':{},'overlaps':[],'capture_integrity':[],'reviewed':False,'accepted':False,'certified':False}
 for directory in a.freeze:
  before=json.loads((directory/'inputs-before.json').read_text());after=json.loads((directory/'inputs-after.json').read_text());f=json.loads((directory/'freeze.json').read_text());assert before==after and f.get('stable',f.get('unchanged')) is True;result['capture_integrity'].append({'path':str(directory),'inputs':len(before),'before_sha256':h(directory/'inputs-before.json'),'after_sha256':h(directory/'inputs-after.json'),'historical_stable':True,'current_rehash':'not inferred; later source additions do not rewrite closed manifests'})
 for row in stages:
  stage=a.formal/row['name'];assert json.loads((stage/'command.json').read_text())==row;status=json.loads((stage/'status.json').read_text());assert h(stage/'proof.log')==status['log_sha256'];item={'status':status,'kind':row['kind'],'argv':row['argv']};log=(stage/'proof.log').read_text();item['warnings']=[x for x in log.splitlines() if re.search(r'Warning|Degenerated|not supported|unsupported|Neither code nor|using specification',x,re.I)]
  item['tool_error_lines']=[line for line in log.splitlines() if re.search(r'Why3 Error|anomaly:|\[kernel:.*error|User Error|Abort',line,re.I)];item['why3_unbound_variable_mentions']=log.count('unbound variable in of_term')
  if 'wp' in row['kind']:item['wp']=wp(stage,status,row['argv'])
  csv=stage/'properties.csv'
  if csv.exists():
   data=rows(csv);item['properties']=data;relevant=[r for r in data['rows'] if r[3] in SELECT];item['selected_status_counts']={f:dict(collections.Counter(r[5] for r in relevant if r[3]==f)) for f in sorted({r[3] for r in relevant})};item['from_rows']=[r for r in relevant if r[4]=='from clause'];item['nonpositive_rows']=[r for r in relevant if r[5] not in ['Valid','Considered valid']]
   paths=[Path(x) for x in row['argv'] if re.search(r'/contexts\d*\.c$',x)];assert len(paths)==1;source=paths[0];lines=source.read_text().splitlines();named=[i+1 for i,line in enumerate(lines) if 'assert negative_post:' in line];assert len(named)==1;line=named[0];matched=[r for r in relevant if r[3]=='falseReturn' and r[4]=='user assertion' and r[2]==str(line) and (Path(r[0])/r[1]).resolve()==source.resolve()];assert len(matched)<=1
   alarm="assertion 'negative_post' got status invalid (stopping propagation).";blocks=re.findall(r'\[eva:final-states\] Values at end of function dnsSdResponderSendAnnouncement:\n(.*?)(?=\[eva:|\Z)',log,re.S);reached=[b for b in blocks if re.search(r'(?:\\result|__retres|__fc_result).*?∈',b) and 'NON TERMINATING FUNCTION' not in b];prefix=log.split(alarm,1)[0] if alarm in log else '';prior_cut=bool(re.search(r'(?:precondition|requires|function contract).*?(?:invalid|unknown)',prefix,re.I));item['false_control']={'source':str(source),'source_sha256':h(source),'line':line,'source_line':lines[line-1],'row':matched[0] if matched else None,'alarm_present':alarm in log,'target_end_blocks':blocks,'target_nonbottom_result_observed':bool(reached),'earlier_invalid_or_unknown_requirement_text':prior_cut,'effective_invalid':bool(status['returncode']==0 and status['timeout'] is False and matched and matched[0][5]=='Invalid or unreachable' and alarm in log and reached and not prior_cut),'scope':'A surviving allocation-error exit alone is not successful formatter/send-path evidence; earlier pruning and unrecognized end-state spellings remain nonpositive.'}
   report_blocks=re.findall(r"\[\s*Alarm\s*\] Assertion 'negative_post'.*?(?=\n\[|\n-{5,}|\Z)",log,re.S);item['false_control']['report_blocks']=report_blocks;item['false_control']['pending_unreachable_point_reported']=any('Unreachable program point' in b for b in report_blocks);item['false_control']['qualification']='Direct invalid assertion alarm and non-bottom target return are recorded separately from the report pending-unreachable annotation. Helper Unknown clauses remain open; no universal control/property certificate.'
   item['requirement_controls']=[r for r in relevant if r[3] in ['missingContext','nullService','nullInterface','initializedNullInterface'] and r[4].startswith('precondition')]
  item['invalid_pointer_creation_observed']='invalid pointer creation.' in log
  if 'false_control' in item:
   control=item['false_control'];control['qualified_surviving_model_alarm']=control['effective_invalid'];control['earlier_or_parallel_helper_pointer_pruning']=item['invalid_pointer_creation_observed']
   if item['invalid_pointer_creation_observed']:control['effective_invalid']=False
   control['pruning_qualification']='Direct invalid named assertion and target non-bottom results are retained. Earlier or parallel helper pointer-creation pruning prevents an unqualified effective-control claim; surviving model paths alone remain qualified observations.'
  if item.get('from_rows'):item['from_scope']='Finite actual-body contexts only; invalid/pruned or Unknown helper paths are not complete positive caller/dependency validation. See raw rows and pointer-pruning flag.'
  result['stages'][row['name']]=item
 for n,x in result['stages'].items():
  if not x.get('wp',{}).get('completed'):continue
  for m,y in result['stages'].items():
   if m<=n or not y.get('wp',{}).get('completed'):continue
   both=set(map(tuple,x['wp']['goal_keys']))&set(map(tuple,y['wp']['goal_keys']))
   if both:result['overlaps'].append({'stages':[n,m],'keys':sorted(both),'aggregate_allowed':False})
 a.out.mkdir(parents=True);(a.out/'result.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps({'stages':len(stages),'wp':{n:[x['wp'].get('passed'),x['wp'].get('total'),x['wp']['completed']] for n,x in result['stages'].items() if 'wp' in x},'overlapping_stage_pairs':len(result['overlaps'])}))
if __name__=='__main__':main()
