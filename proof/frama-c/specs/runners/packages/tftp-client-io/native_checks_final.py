"""Finite actual-body native result validator, without upgrading sanitizer scope."""
from pathlib import Path
import re

def validate_native(P,S,rt,D,cs,H,J):
 by={x['name']:x for x in cs};modes=['write-count-readonly','read-count-readonly','write-short','read-short','write-overlap','read-overlap','write-socket','read-socket','false-read-bound','false-write-error','false-read-null-zero']
 assert [x['name']for x in cs]==[v+'-'+n for v in ['original','candidate']for n in ['build','nm','ldd','positive']]+modes
 expected={'checks':1050917,'write_cases':131359,'read_cases':131359,'alias_cases':33,'error_cases':5,'sparse_cases':10,'helper_cases':4};required=['tftpClientWriteFile','tftpClientReadFile','tftpClientProcessEvents','tftpClientSendDataPacket','tftpClientSendAckPacket','tftpClientProcessPacket','tftpClientRetransmitPacket','socketSendTo','socketReceiveFrom','osGetSystemTime','swapInt16','netLock','netUnlock'];result={}
 for view in ['original','candidate']:
  assert all(by[view+'-'+x]['exit']==0 and not by[view+'-'+x]['timeout']for x in ['build','nm','ldd','positive'])
  symbols=(P/(view+'-nm')/'command.log').read_text();ldd=(P/(view+'-ldd')/'command.log').read_text();assert 'libc.so'in ldd and all(re.search(r'\b'+f+r'$',symbols,re.M)for f in required)
  capture={**J(S/'inputs-before.json'),**rt};linked={}
  for dep in re.findall(r'(/[^\s()]+)',ldd):
   f=Path(dep);assert f.is_file();key=next((k for k in [str(f),str(f.resolve())]if k in capture),None);assert key is not None and H(f)==capture[key];linked[dep]={'resolved':str(f.resolve()),'captured_as':key,'sha256':H(f)}
  assert any('libasan'in k for k in linked)and any('libubsan'in k for k in linked)
  observed={k:int(v)for k,v in re.findall(r'(\w+)=(\d+)',(P/(view+'-positive')/'command.log').read_text())};assert observed==expected,(observed,expected)
  result[view]={**observed,'linked_libraries':linked,'required_symbols':required,'nm_sha256':H(P/(view+'-nm')/'command.log'),'ldd_sha256':H(P/(view+'-ldd')/'command.log'),'qualification':'Finite initialized-object frame/copy/error checks and sparse/readonly zero contexts. Symbol presence is not runtime reachability; active transport, arbitrary aliases and global API closure remain unproved.'}
 specs={
 'write-count-readonly':('tftpClientWriteFile','*written = totalLength;','WRITE memory access'),
 'read-count-readonly':('tftpClientReadFile','*received = 0;','WRITE memory access'),
 'write-short':('tftpClientWriteFile','osMemcpy(context->outPacket + sizeof(TftpDataPacket) +','heap-buffer-overflow'),
 'read-short':('tftpClientReadFile','osMemcpy(data, context->inPacket + sizeof(TftpDataPacket) +','heap-buffer-overflow'),
 'write-overlap':('tftpClientWriteFile','osMemcpy(context->outPacket + sizeof(TftpDataPacket) +','memcpy-param-overlap'),
 'read-overlap':('tftpClientReadFile','osMemcpy(data, context->inPacket + sizeof(TftpDataPacket) +','memcpy-param-overlap'),
 'write-socket':('socketReceiveFrom','netLock(socket->netContext);','misaligned address 0x000000000001'),
 'read-socket':('socketReceiveFrom','netLock(socket->netContext);','misaligned address 0x000000000001')}
 controls={};result['controls']=controls
 for n in modes:
  text=(P/n/'command.log').read_text();assert by[n]['exit']!=0 and not by[n]['timeout'];rec={'exit':by[n]['exit'],'log_sha256':H(P/n/'command.log'),'raw_log':text};controls[n]=rec
  if n.startswith('false-'):
   m=re.search(r'check \d+ line (\d+)',text);assert m;line=int(m[1]);literal=(D/'native.c').read_text().splitlines()[line-1];assert n in literal and 'CHECK('in literal;rec.update(classification='deliberately false scalar-count/error oracle',line=line,literal=literal,source_sha256=H(D/'native.c'));continue
  rec['classification']='excluded writable-count requirement control' if n.endswith('count-readonly') else 'admitted unsafe active candidate-domain witness'
  frames=[]
  for line in text.splitlines():
   m=re.search(r'('+re.escape(str(D))+r'/[^ :]+):(\d+)(?::(\d+))?',line)
   if m:
    f=Path(m[1]);number=int(m[2]);frames.append({'diagnostic':line,'source':str(f),'sha256':H(f),'line':number,'literal':f.read_text().splitlines()[number-1]})
  assert frames;fn,literal,diagnostic=specs[n];first=frames[0];assert diagnostic in text,(n,diagnostic)
  statement=None
  if n.endswith(('-short','-overlap')):
   lines=Path(first['source']).read_text().splitlines();starts=[i for i,l in enumerate(lines)if l.strip()==literal];assert len(starts)==1
   start=starts[0];end=start
   while ';'not in lines[end]:end+=1
   assert start+1<=first['line']<=end+1,(n,first,literal)
   statement={'first_line':start+1,'last_line':end+1,'literal':'\n'.join(lines[start:end+1]),'qualification':'Actual first fault/call frame falls inside this single exact source memcpy statement; continuation line locations retained.'}
  else:assert first['literal'].strip()==literal,(n,first,literal)
  top=next(x.strip()for x in text.splitlines()if re.match(r'\s*#0 ',x));project=next(x.strip()for x in text.splitlines()if re.match(r'\s*#\d+ ',x)and first['source']+':'+str(first['line'])in x);assert fn in project
  libc=n.endswith(('-short','-overlap'))
  if not libc:assert fn in top
  rec.update(first_fault_source_binding={'expected_function':fn,'expected_literal':literal,'actual_first_project_frame':first,'top_frame':top,'first_project_stack_frame':project,'libc_boundary':libc,'statement':statement,'matched':True},reported_project_frames=frames,reported_accesses=re.findall(r'(?:READ|WRITE) of size \d+[^\n]*',text),reported_regions=[l for l in text.splitlines()if 'region ['in l or 'located 'in l or 'memory ranges'in l])
  if n.endswith('-short'):
   access=re.search(r'(READ|WRITE) of size (\d+) at (0x[0-9a-f]+)',text);region=re.search(r'(0x[0-9a-f]+) is located (\d+) bytes after (\d+)-byte region \[(0x[0-9a-f]+),(0x[0-9a-f]+)\)',text);assert access and region
   kind,width,reported=access[1],int(access[2]),int(access[3],16);invalid,offset,size,base,end=int(region[1],16),int(region[2]),int(region[3]),int(region[4],16),int(region[5],16)
   assert kind==('READ'if n=='write-short'else'WRITE')and width==2 and size==1 and end-base==1 and offset==0 and invalid==end
   assert reported in [base,end]
   rec['geometry']={'kind':kind,'reported_width':width,'reported_address':reported,'first_invalid_address':invalid,'base':base,'end':end,'size':size,'buffer_argument_start':base,'buffer_argument_role':'source' if n=='write-short' else 'destination','qualification':'Memcpy interceptor geometry; reported invalid address is distinct from the source-derived argument start. No invented machine-load start.'}
  if n.endswith('-overlap'):
   m=re.search(r'memory ranges \[(0x[0-9a-f]+),\s*(0x[0-9a-f]+)\) and \[(0x[0-9a-f]+),\s*(0x[0-9a-f]+)\) overlap',text);assert m;dst,de,src,se=[int(x,16)for x in m.groups()];assert de-dst==se-src==10 and src-dst==(1 if n=='write-overlap'else -1)
   rec['geometry']={'destination':[dst,de],'source':[src,se],'copy_bytes':10,'source_minus_destination':src-dst,'qualification':'Actual libc memcpy overlap ranges, bound to the first target call site and the captured context fixture. No READ/WRITE scalar-width claim.'}
 return result
