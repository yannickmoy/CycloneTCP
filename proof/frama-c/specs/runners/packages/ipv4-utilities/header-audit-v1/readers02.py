"""Strict completed WP exports and literal seven-column Frama report reader."""
from pathlib import Path
import collections,hashlib,json,re
HEADER=['directory','file','line','function','property kind','status','property']
def h(p):
 digest=hashlib.sha256()
 with Path(p).open('rb') as f:
  for chunk in iter(lambda:f.read(1024*1024),b''):digest.update(chunk)
 return digest.hexdigest()
def rows(p):
 raw=p.read_bytes();table=[];physical=[];corrections=[];previous_ending=b''
 for n,line in enumerate(raw.splitlines(keepends=True),1):
  ending=b'\r\n' if line.endswith(b'\r\n') else b'\n' if line.endswith(b'\n') else b'';body=line[:-len(ending)] if ending else line;fields=body.split(b'\t');decoded=[x.decode('utf-8') for x in fields];physical.append(b'\t'.join(x.encode('utf-8') for x in decoded)+ending)
  if len(fields)==7:table.append(decoded)
  else:
   assert len(fields)==1 and table and table[-1][4] in ['complete behaviors','disjoint behaviors'];word={'complete behaviors':'complete','disjoint behaviors':'disjoint'}[table[-1][4]];assert table[-1][6]==word and re.fullmatch(r' [A-Za-z_][A-Za-z_0-9]*(?:, [A-Za-z_][A-Za-z_0-9]*)*',decoded[0]);corrections.append({'physical_line':n,'previous_row':table[-1][:],'continuation':decoded[0],'literal_separator':previous_ending.decode()});table[-1][6]+=previous_ending.decode()+decoded[0]
  previous_ending=ending
 assert table and table[0]==HEADER and b''.join(physical)==raw
 return {'raw_sha256':h(p),'literal_bytes_preserved':True,'rows':table[1:],'continuations':corrections,'duplicate_multiplicity':sum(x-1 for x in collections.Counter(tuple(r) for r in table[1:]).values())}
def key(g):return(g['function'],g['goal'],g.get('behavior') or '',g['property'])
def wp(stage,status,argv):
 p=stage/'report.json';announced=[]
 with (stage/'proof.log').open() as f:
  for line in f:announced.extend(re.findall(r'\[wp\] (\d+) goals? scheduled',line))
 present=p.exists();raw=p.read_bytes() if present else None;parsed=None;error=None
 if present:
  try:parsed=json.loads(raw)
  except (ValueError,UnicodeError) as e:error=repr(e)
 complete=status['returncode']==0 and status['timeout'] is False and isinstance(parsed,list) and bool(parsed);result={'report_present':present,'sha256':h(p) if present else None,'bytes':len(raw) if raw is not None else None,'parse_error':error,'announced':announced,'completed':complete,'diagnostic_only':not complete,'goals':[]}
 if not complete:return result
 assert announced==[str(len(parsed))];fns=argv[argv.index('-wp-fct')+1].split(',');assert argv[argv.index('-wp-par')+1]=='1' and argv[argv.index('-wp-timeout')+1]=='1' and argv[argv.index('-wp-model')+1]=='Typed'
 for g in parsed:
  assert all(isinstance(g[x],str) and g[x] for x in ['function','goal','property','file','verdict']);assert g['function'] in fns and type(g['passed']) is bool and g['passed']==(g['verdict']=='valid') and type(g['line']) is int
 assert len({key(g) for g in parsed})==len(parsed) and len({(g['goal'],g.get('behavior') or '') for g in parsed})==len(parsed)
 rte=lambda g:bool(re.search(r'_assert_rte(?:_|$)',g['goal']));result.update(goals=parsed,goal_keys=[key(g) for g in parsed],passed=sum(g['passed'] for g in parsed),total=len(parsed),rte_total=sum(rte(g) for g in parsed),rte_passed=sum(g['passed'] and rte(g) for g in parsed));return result
