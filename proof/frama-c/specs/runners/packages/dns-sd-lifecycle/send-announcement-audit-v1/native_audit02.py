"""Read-only actual native schedule, identity, delegates, and fault attribution."""
from pathlib import Path
import argparse,hashlib,json,re
DELEGATES=['mdnsCreateMessage','mdnsSendMessage','mdnsDeleteMessage','netBufferFree','netBufferSetLength','udpSendBuffer']
def h(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def main():
 p=argparse.ArgumentParser();p.add_argument('--native',type=Path,required=True);p.add_argument('--prepare',type=Path,required=True);p.add_argument('--map',type=Path,required=True);p.add_argument('--freeze',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();assert not a.out.exists();plan=json.loads((a.native/'schedule.json').read_text());expected=json.loads(a.map.read_text())['plan'];assert plan==expected and len(plan)==278;results={r['name']:r for r in json.loads((a.native/'results.json').read_text())};assert len(results)==len(plan)
 b=json.loads((a.freeze/'inputs-before.json').read_text());assert b==json.loads((a.freeze/'inputs-after.json').read_text()) and (lambda f:f.get('stable',f.get('unchanged')))(json.loads((a.freeze/'freeze.json').read_text()));headers=json.loads((a.native/'headers.json').read_text());assert headers==json.loads((a.prepare/'headers.json').read_text()) and len(headers)==80
 positive=[];controls=[];resources=[];symbols=[];runtime=[]
 for row in plan:
  path=a.native/(row['name']+'.log');status=json.loads(path.with_suffix('.status.json').read_text());assert status=={k:v for k,v in results[row['name']].items() if k!='name'};command=json.loads(path.with_suffix('.argv.json').read_text());assert command['argv']==row['argv'] and command['cwd']==row['cwd'];assert h(path)==status['log_sha256'];log=path.read_text();assert not status['timeout']
  if row['role']=='control':
   assert status['returncode'] not in (0,99,None) and 'CONTROL_RETURNED' not in log;mode=row['control'];record={'name':row['name'],'mode':mode,'status':status,'log_sha256':h(path)}
   if mode in [5,6,7,8,9]:
    token={5:'EXCLUDED_IP_DATAGRAM',6:'EXCLUDED_IP_DATAGRAM',7:'FALSE_RETURN_EQUALS_UDP_ERROR',8:'FALSE_ANSWER_COUNT',9:'FALSE_ENCODER_ZERO_ACCEPTED'}[mode];assert token in log;record['category']='reached/direct abort-only IP boundary' if mode in [5,6] else 'deliberately false functional assertion';record['token']=token
   else:
    match=re.search(r'#0 .*? in (\w+) (.+\.c):(\d+)',log);assert match;fn,file,line=match.groups();source=Path(file);line=int(line);assert source.is_file();record.update(function=fn,file=file,line=line,source_sha256=h(source),source_line=source.read_text().splitlines()[line-1]);assert fn==('dnsSdResponderFormatSrvRecord' if mode==4 else 'dnsSdResponderSendAnnouncement')
    if mode in [1,3,4]:assert 'member access within null pointer' in log;record['category']='UBSan null-member access';record['width']='not inferred'
    else:
     width=re.search(r'READ of size (\d+)',log);assert width and width[1]=='8';record['width']=8
     if mode==2:assert 'heap-buffer-overflow' in log and '7 bytes after 1-byte region' in log;record.update(category='heap-buffer-overflow',allocation_bytes=1,access_offset=8)
     if mode==10:assert 'heap-use-after-free' in log and '8 bytes inside of 56-byte region' in log;record.update(category='heap-use-after-free',allocation_bytes=56,access_offset=8)
    record['domain']='mode4 NULLinterface satisfies necessary candidate prefix requirements; allocation-success helper lifetime/validity remains open. Other controls violate required prefix readability/storage/lifetime; local observations, no network reachability claim.'
   controls.append(record)
  else:
   assert status['returncode']==0
   if row['role']=='runtime':
    assert 'not found' not in log;paths=[Path(x).resolve() for x in re.findall(r'(?:=>[ \t]+|^[ \t]*)(/[^ \t\n]+)',log,re.M)];assert paths
    for dependency in paths:assert str(dependency) in b and h(dependency)==b[str(dependency)],str(dependency)
    runtime.append({'name':row['name'],'log_sha256':h(path),'bound_before_execution':True,'resolved_dependencies':{str(x):b[str(x)] for x in paths},'scope':'Actual linked-binary ldd set; dynamically loaded unreported objects are not inferred.'})
   if row['role']=='positive':assert log=='POSITIVE=62 MATRIX=48 REJECTED=14 RECORDS=192\n';positive.append({'name':row['name'],'log_sha256':h(path),'cases':62,'valid_packets':48,'actual_error_cases':14,'records':192})
   if row['role']=='resource':
    m=re.fullmatch(r'LIMIT=33554432 RETAINED=([1-9][0-9]*) SPARSE_PREFIX_FAILURE=1\n',log);assert m and int(m[1])<32768;resources.append({'name':row['name'],'retained':int(m[1]),'limit':33554432,'log_sha256':h(path),'scope':'Actual libc resource failure with valid prefix and NULL unused interface; environment-specific, no resource theorem.'})
   if row['role']=='symbols':
    table={x[2]:x[0] for line in log.splitlines() if len(x:=line.split())==3};assert 'dnsSdResponderSendAnnouncement' in table
    for fn in DELEGATES:assert fn in table and '__wrap_'+fn in table and table[fn]!=table['__wrap_'+fn]
    assert '__wrap_ipSendDatagram' in table and 'ipSendDatagram' not in table;symbols.append({'name':row['name'],'real_delegates':DELEGATES,'abort_only':'ipSendDatagram','log_sha256':h(path),'scope':'Distinct actual project symbol binding; not general libc/runtime identity.'})
 assert len(positive)==4 and len(controls)==20 and len(resources)==2 and len(symbols)==4 and len(runtime)==4
 a.out.mkdir(parents=True);(a.out/'result.json').write_text(json.dumps({'commands':len(plan),'headers':len(headers),'input_capture_count':len(b),'positive':positive,'controls':controls,'resources':resources,'symbols':symbols,'runtime_dependencies':runtime,'reviewed':False,'accepted':False,'certified':False},indent=2)+'\n')
if __name__=='__main__':main()
