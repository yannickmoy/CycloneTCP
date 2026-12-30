import pathlib,json,argparse,re,hashlib,collections,sys
sys.dont_write_bytecode=True
from csv_properties import read_report
p=argparse.ArgumentParser();p.add_argument('--phase',type=pathlib.Path,required=True);p.add_argument('--sdk',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);z=p.parse_args();P=z.phase.resolve();S=z.sdk.resolve();O=z.out.resolve();O.mkdir();J=lambda p:json.loads(p.read_text());H=lambda p:hashlib.sha256(p.read_bytes()).hexdigest();assert J(P/'inputs-before.json')==J(P/'inputs-after.json')and J(P/'status.json')['inputs_unchanged'];assert J(S/'status.json')['child_exit']==0 and J(S/'inputs-before.json')==J(S/'inputs-after.json');out={}
for c in J(P/'commands.json'):
 n=c['name'];raw=(P/n/'command.log').read_text();lines=raw.splitlines();issues=[{'line':i+1,'text':'\n'.join(lines[i:i+8])}for i,l in enumerate(lines)if re.search(r'^\[(?:eva:[^\]]*(?:alarm|unsupported)|kernel:[^\]]*warning|from:[^\]]*warning)\]|^\[(?:eva|kernel|from)[^\]]*\].*(?:Warning|warning)|^  (?:Neither code|cannot evaluate|assertion.*(?:unknown|invalid)|precondition.*(?:unknown|invalid))',l)];rec={'status':c,'first_reached_diagnostic':issues[0]if issues else None,'diagnostics':issues,'log_sha256':H(P/n/'command.log')};cp=P/(n+'.csv')
 if cp.exists():
  rows,meta=read_report(cp);rec['csv']=meta;rec['selected']=[x for x in rows if x['function'] in ['tftpClientDeinit','tftpClientCloseFile','tftpClientInit','tftpClientCloseConnection','netGetDefaultContext','socketClose','netLock','netUnlock',n.removesuffix('-eva')]];rec['statuses']=dict(collections.Counter(x['status']for x in rec['selected']))
 out[n]=rec
(O/'summary.json').write_text(json.dumps({'fixtures':out,'qualification':'First reached diagnostics and exact literal CSV; finite actual-body contexts only; Dead successors excluded. Prior interrupted library-entry pre-state expansion remains separate.'},indent=2)+'\n');print({n:x.get('statuses')for n,x in out.items()})
