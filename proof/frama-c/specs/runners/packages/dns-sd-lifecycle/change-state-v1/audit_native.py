"""Read-only actual argv/header/symbol/control attribution; no proof promotion."""
from pathlib import Path
import argparse,hashlib,json,re

def h(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def main():
 p=argparse.ArgumentParser();p.add_argument('--run',type=Path,required=True);p.add_argument('--plan',type=Path,required=True);p.add_argument('--fixture',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();assert not a.out.exists();rows=json.loads(a.plan.read_text());assert rows==json.loads((a.run/'schedule.json').read_text());assert len(rows)==98
 result={'commands':len(rows),'positive':[],'controls':[],'headers':{},'symbols':{},'fixture_sha256':h(a.fixture),'reviewed':False,'accepted':False,'certified':False}
 for row in rows:
  path=a.run/(row['name']+'.log');record=json.loads(path.with_suffix('.argv.json').read_text());status=json.loads(path.with_suffix('.status.json').read_text());assert record['argv']==row['argv'] and record['cwd']==row['cwd'] and status['log_sha256']==h(path) and not status['timeout'];text=path.read_text();role=row['role']
  if role=='control':
   assert status['returncode'] not in (0,99,None) and 'CONTROL_RETURNED' not in text;n=row['control'];item={'name':row['name'],'mode':n,'returncode':status['returncode'],'raw_sha256':h(path)}
   if n in [7,8,9,10,11]:
    marker={7:'EXCLUDED_PROBE',8:'EXCLUDED_PROBE',9:'EXCLUDED_ANNOUNCEMENT',10:'EXCLUDED_CHANGE_NAME',11:'EXCLUDED_RANDOM_CALL'}[n];assert text==marker+'\n';item.update(category='abort-only exclusion',marker=marker,reached_by_actual_tick=n==8)
   elif n==6:
    assert 'Assertion `service.state == MDNS_STATE_PROBING\' failed.' in text
    item.update(category='deliberate false output assertion after valid mutating callback',source=str(a.fixture),source_sha256=h(a.fixture),line=next(i+1 for i,line in enumerate(a.fixture.read_text().splitlines()) if 'if(mode == 6)' in line))
   else:
    frame=re.search(r'#0\s+0x[0-9a-f]+ in (\w+) ([^\n]+?):(\d+)(?:\n|\s)',text);assert frame,(row['name'],text[:500]);fn,path0,line=frame.groups();source=Path(path0);line=int(line);assert source.is_file();source_line=source.read_text().splitlines()[line-1];item.update(first_frame=fn,source=str(source),source_sha256=h(source),line=line,source_line=source_line)
    expected={1:('dnsSdResponderChangeState','context = service->context;'),2:('dnsSdResponderChangeState','context = service->context;'),3:('dnsSdResponderChangeState','service->timestamp = osGetSystemTime();'),4:('dnsSdResponderChangeState','if(context->stateChangeEvent != NULL)'),5:('dnsSdResponderChangeState','netLock(context->netContext);'),12:('netUnlock','osReleaseMutex(&context->mutex);'),13:('netLock','osAcquireMutex(&context->mutex);')}[n];assert fn==expected[0] and source_line.strip()==expected[1]
    if n in [1,4,12,13]:assert 'runtime error: member access within null pointer' in text;item['category']='UBSan null-member access'
    elif n==3:assert 'AddressSanitizer: SEGV' in text and 'caused by a WRITE memory access' in text;item.update(category='ASan write SEGV',reported_width=None)
    else:
     kind='heap-buffer-overflow' if n==2 else 'heap-use-after-free';assert 'AddressSanitizer: '+kind in text;read=re.search(r'READ of size (\d+) at (0x[0-9a-f]+)',text);region=re.search(r'(\d+)-byte region \[(0x[0-9a-f]+),(0x[0-9a-f]+)\)',text);assert read and region
     width=int(read[1]);address=int(read[2],16);extent=int(region[1]);start=int(region[2],16);end=int(region[3],16);assert extent==end-start and width==8 and (address-start,extent)==((8,1) if n==2 else (0,56));item.update(category='ASan '+kind,width=width,address=read[2],allocation_extent=extent,allocation_start=region[2],allocation_end=region[3],offset=address-start,qualification='off-lifetime callback domain' if n==5 else 'undersized service storage')
   result['controls'].append(item)
  else:
   assert status['returncode']==0
   if role in ['compile','link']:assert not text,('unexpected compiler/link diagnostic',row['name'])
   if role=='positive':
    assert text=='POSITIVE 35; MATRIX 32; READONLY 1; SERVICE_FREE 1; TICK_TIE_BREAK 1\n';result['positive'].append({'name':row['name'],'stdout':text,'sha256':h(path),'cases':4*2*4+3,'scope':'finite actual bodies/callbacks, not universal or all caller paths'})
   if role=='symbols':
    names={m.group(2):m.group(1) for m in re.finditer(r'^\S+\s+([A-Za-z])\s+(\S+)$',text,re.M)}
    actual=['dnsSdResponderChangeState','dnsSdResponderTick','netLock','netUnlock','osGetSystemTime','osAcquireMutex','osReleaseMutex'];wrapped=['netLock','netUnlock','osGetSystemTime','dnsSdResponderChangeInstanceName','dnsSdResponderSendProbe','dnsSdResponderSendAnnouncement','netGenerateRandRange'];assert all(names.get(x)=='T' for x in actual+[f'__wrap_{x}' for x in wrapped]);assert all(x not in names for x in wrapped[3:]);assert 'gettimeofday' not in text
    result['symbols'][row['name']]={'sha256':h(path),'actual_defined':actual,'wrapper_defined':wrapped,'qualification':'Static linkage and compile-time exact types; no general libc/runtime identity claim.'}
 headers=json.loads((a.run/'headers.json').read_text());assert len(headers)==20
 for key,files in headers.items():
  assert all(Path(path).is_file() and h(path)==digest for path,digest in files.items());result['headers'][key]=files
 assert len(result['positive'])==4 and len(result['controls'])==26 and len(result['symbols'])==4
 a.out.mkdir(parents=True);(a.out/'result.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps({'commands':98,'positive_programs':4,'cases_each':35,'controls':26,'header_sets':20,'unique_header_paths':len({p for d in headers.values() for p in d})}))
if __name__=='__main__':main()
