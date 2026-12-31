"""Read-only finite native oracles and command/runtime checks; no executions."""
from pathlib import Path
import argparse,json,hashlib,ipaddress,re,os
sha=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
def validate(e):
 n=e/'native3';identity=json.loads((n/'native-identity.json').read_text());stages=json.loads((n/'combined-stages.json').read_text());original=json.loads((e/'native1/stages.json').read_text());current=json.loads((n/'stages.json').read_text());assert len(original)==34 and len(current)==34
 assert stages==[dict(x,origin='native1/original-reused') for x in original]+[dict(x,origin='native3/candidate-executed') for x in current]
 lineage=json.loads((n/'recovery-lineage.json').read_text());assert lineage['original_not_reexecuted'] is True and lineage['original_executions_reused']==34 and lineage['candidate_executions_new']==34
 for link,target in lineage['links'].items():assert Path(link).is_symlink() and os.readlink(link)==target and Path(link).resolve()==Path(target).resolve()
 assert json.loads((e/'native3-source-checks/0-status.json').read_text())=={'exit':0};assert 'Ran 4 tests' in (e/'native3-source-checks/0.log').read_text()
 assert len(stages)==68 and len({s['name'] for s in stages})==68
 assert len(identity['definitions'])==10 and sum(map(len,identity['selection'].values()))==5
 profile=json.loads((e/'generation1/profile.json').read_text());sizes=profile['measured_sizes'];assert [sizes[k] for k in ['IPV6_ADDR_LIST_SIZE','IPV6_PREFIX_LIST_SIZE','IPV6_ROUTER_LIST_SIZE','IPV6_DNS_SERVER_LIST_SIZE']]==[3,2,2,2]
 capture=json.loads((e/'native3-full/inputs-before.json').read_text());assert capture==json.loads((e/'native3-full/inputs-after.json').read_text())
 raw=[];whole=[]
 for s in stages:
  d=n/s['name'];rc=json.loads((d/'status.json').read_text())['exit'];assert rc==s['exit'];argv=json.loads((d/'argv.json').read_text());assert isinstance(argv,list) and argv and all(isinstance(x,str) for x in argv)
  if '-whole-strict-' in s['name']:whole.append({'name':s['name'],'exit':rc,'stderr_sha256':sha(d/'stderr.log'),'diagnostic':(d/'stderr.log').read_text()})
  else:assert rc==(-6 if s['name'].endswith(('-format-false','-false')) else 0),s
  raw.append({'name':s['name'],'exit':rc,'argv_sha256':sha(d/'argv.json'),'stdout_sha256':sha(d/'stdout.log'),'stderr_sha256':sha(d/'stderr.log')})
 def address(seed):
  w=[0 if seed==0 else (0 if j%3==1 else (seed*257+j*33)&65535) for j in range(8)]
  return str(ipaddress.IPv6Address(b''.join(x.to_bytes(2,'big') for x in w)))
 def output(seed,readonly=False):
  addr=lambda v:'::' if readonly else address(v)
  lines=['','SLAAC configuration:','  Link-local Address = '+addr(seed)]
  lines += ['  Global Address %d = %s'%(i,addr(seed+i)) for i in range(1,3)]
  lines += ['  Prefix %d = %s/%d'%(i+1,addr(seed+i+3),0 if readonly else (seed+i)&255) for i in range(2)]
  lines += ['  Default Router %d = %s'%(i+1,addr(seed+i+6)) for i in range(2)]
  lines += ['  DNS Server %d = %s'%(i+1,addr(seed+i+9)) for i in range(2)]
  lines += ['  MTU = %d'%(1280 if readonly else 1280+seed),'']
  return ('\r\n'.join(lines)+'\r\n').encode()
 formats=[[0]*8,list(range(1,9)),[0,0,1,2,3,4,5,6],[1,2,3,4,5,6,0,0],[1,0,0,2,0,0,3,4],[1,0,2,3,4,5,6,7],[0x1234,0xabcd,0,0,0,0xface,0x102,0x304],[0xffff]*8,[0,0,0,0,0,0xffff,0xc000,0x201],[0,1,0,2,0,3,0,4]]
 expected_format=''.join('FORMAT %d %s\n'%(i,ipaddress.IPv6Address(b''.join(x.to_bytes(2,'big') for x in words))) for i,words in enumerate(formats))+'FORMAT helpers=20\n'
 positives=[]
 for view in ['original','candidate']:
  def check(suffix,stdout,stderr):
   d=n/(view+'-'+suffix);assert json.loads((d/'status.json').read_text())=={'exit':0};assert (d/'stdout.log').read_bytes()==stdout,(view,suffix,'stdout');assert (d/'stderr.log').read_bytes()==stderr,(view,suffix,'stderr');positives.append(view+'-'+suffix)
  for seed in [0,1,7,127,255]:check('dump-'+str(seed),b'DUMP primary=1\n',output(seed))
  check('repeat',b'REPEAT primary=2\n',output(9)*2)
  check('error',b'ERROR primary=1 observed_stdio_error=1\n',b'')
  check('readonly',b'READONLY primary=1\n',output(0,True))
  check('format',expected_format.encode(),b'')
  for suffix,marker in [('false',b'FALSE_DUMP'),('format-false',b'FALSE_FORMATTER')]:
   d=n/(view+'-'+suffix);assert json.loads((d/'status.json').read_text())=={'exit':-6};assert marker in (d/'stderr.log').read_bytes()
  ldd=(n/(view+'-binary-ldd')/'stdout.log').read_text();assert 'not found' not in ldd
  observed={str(Path(x).resolve()) for x in re.findall(r'(?:=>[ \t]+|^[ \t]*)(/[^ \t\n]+)',ldd,re.M)}
  receipt=json.loads((n/(view+'-native-runtime.json')).read_text());assert receipt['binary_sha256']==sha(n/(view+'-native'))
  assert observed=={x['path'] for x in receipt['dependencies']}
  for row in receipt['dependencies']:assert capture[row['path']]==row['sha256']==sha(row['path'])
 return {'reviewed':False,'accepted':False,'certified':False,'raw_commands':raw,'recovery_lineage':lineage,'actual_new_executions':34,'historical_original_executions':34,'positive_modes':positives,'primary_calls_per_view':9,'direct_formatter_calls_per_view':20,'false_aborts_per_view':2,'selected_definitions_per_view':5,'whole_TU_strict':whole,'native_profile':profile,'qualification':'Finite Linux/GCC/UBSan observations with actual libc and noRTOS; eight mutable field-initialized primary calls plus one fully statically initialized readonly call. No universal frame/alias/init theorem or ordinary caller execution. Definition and full preprocessing identity independently reconstructed in source audit.'}
def main():
 p=argparse.ArgumentParser();p.add_argument('--evidence',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();r=validate(a.evidence.resolve());a.out.mkdir();(a.out/'native.json').write_text(json.dumps(r,indent=2)+'\n');os.sync();print('Native 68 commands; 9 primary + 20 direct helper calls/view; 2 aborts/view')
if __name__=='__main__':main()
