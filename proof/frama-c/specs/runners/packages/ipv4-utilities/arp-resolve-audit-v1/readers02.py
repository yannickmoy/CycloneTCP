"""Strict completed WP exports and literal seven-column Frama report reader."""
from pathlib import Path
import collections,hashlib,json,re
HEADER=['directory','file','line','function','property kind','status','property']
def h(p):
 digest=hashlib.sha256()
 with Path(p).open('rb') as f:
  for chunk in iter(lambda:f.read(1024*1024),b''):digest.update(chunk)
 return digest.hexdigest()
# Only these two measured Frama-C pretty-printer continuations are admitted.
# Formula bytes and original source clauses are bound separately by source_witness().
QUANTIFIER_HEAD='∀ struct _NetInterface *node;'
QUANTIFIER_TAILS=[
 r'∀ ℤ k; 0 ≤ k < (interface->netContext)->numInterfaces ∧ nicLogicalReached(interface, node, k) ⇒ \valid_read((char *)(&node->macAddr) + (0 .. 5)) ∧ \initialized((char *)(&node->macAddr) + (0 .. 5))',
 r'∀ ℤ k; 0 ≤ k < (interface->netContext)->numInterfaces ∧ nicLogicalReached(interface, node, k) ∧ nicLogicalZero(node) ⇒ \valid_read(&node->parent) ∧ \initialized(&node->parent) ∧ (node->parent ≡ \null ∨ \object_pointer(node->parent))']
SOURCE_CLAUSES=[
 r'\forall struct _NetInterface *node; \forall integer k; 0 <= k < (interface->netContext)->numInterfaces && nicLogicalReached(interface, node, k) ==> \valid_read((char *)(&node->macAddr) + (0 .. 5)) && \initialized((char *)(&node->macAddr) + (0 .. 5));',
 r'\forall struct _NetInterface *node; \forall integer k; 0 <= k < (interface->netContext)->numInterfaces && nicLogicalReached(interface, node, k) && nicLogicalZero(node) ==> \valid_read(&node->parent) && \initialized(&node->parent) && (node->parent == \null || \object_pointer(node->parent));']
QUANTIFIER_CALLERS={'ethSendFrame','ethCheckDestAddr','netGetMacAddr','netGetEui64','arpProcessPacket','arpProcessRequest','arpSendProbe','arpSendRequest','arpSendReply'}
def source_witness(source,inputs):
 source=Path(source).resolve();assert inputs.get(str(source))==h(source), 'Quantifier source missing/changed in actual input capture'
 text=source.read_text();signature='function nicGetLogicalInterface:';assert text.count(signature)==1
 position=text.index(signature);end=text.find('\nfunction ',position+len(signature));assert end>position
 block=text[position:end];compact=lambda x:re.sub(r'\s+','',x)
 for clause in SOURCE_CLAUSES:assert compact(block).count('requires'+compact(clause))==1, 'Missing or changed exact imported clause'
 return {'source':str(source),'sha256':h(source),'definition_line':text[:position].count('\n')+1,'clauses':SOURCE_CLAUSES,'printed_tail_forms':QUANTIFIER_TAILS,'scope':'Two exact imported interface quantified precondition printer forms, rehashed against actual input capture and effective-consumption checks; no formula rewriting/status conversion or assumption of inline production mirrors.'}

def rows(p):
 raw=p.read_bytes();table=[];physical=[];corrections=[];previous_ending=b''
 for n,line in enumerate(raw.splitlines(keepends=True),1):
  ending=b'\r\n' if line.endswith(b'\r\n') else b'\n' if line.endswith(b'\n') else b'';body=line[:-len(ending)] if ending else line;fields=body.split(b'\t');decoded=[x.decode('utf-8') for x in fields];physical.append(b'\t'.join(x.encode('utf-8') for x in decoded)+ending)
  if len(fields)==7:table.append(decoded)
  else:
   assert len(fields)==1 and table
   row=table[-1];tail=decoded[0]
   if row[4] in ['complete behaviors','disjoint behaviors']:
    word={'complete behaviors':'complete','disjoint behaviors':'disjoint'}[row[4]];assert row[6]==word and re.fullmatch(r' [A-Za-z_][A-Za-z_0-9]*(?:, [A-Za-z_][A-Za-z_0-9]*)*',tail);kind='behavior-list'
   else:
    assert row[6]==QUANTIFIER_HEAD and tail in QUANTIFIER_TAILS
    assert (row[4]=='precondition' and row[3]=='nicGetLogicalInterface') or (row[4]=='precondition of nicGetLogicalInterface' and row[3] in QUANTIFIER_CALLERS)
    kind='exact-nic-quantified-precondition'
   assert previous_ending in [b'\n',b'\r\n']
   corrections.append({'physical_line':n,'previous_row':row[:],'continuation':tail,'literal_separator':previous_ending.decode(),'recognized_form':kind});row[6]+=previous_ending.decode()+tail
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
