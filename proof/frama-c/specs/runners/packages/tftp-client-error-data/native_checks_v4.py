"""Read-only native validation; first diagnostic sites stay distinct from stack presence."""
from pathlib import Path
import re

def validate_native(P,S,rt,D,cs,H,J):
    by={x['name']:x for x in cs}
    modes=['error-null','error-string-null','error-string-short','error-readonly','error-overlap','error-socket','data-null','data-packet-null','data-readonly','data-short-block','data-socket','false-error','false-data-length','false-data-tid','false-error-alias-length']
    assert [x['name']for x in cs]==[v+'-'+n for v in ['original','candidate']for n in ['build','nm','ldd','positive']]+modes
    result={}
    expected={'checks':393266,'error_cases':65536,'rejected_cases':6,'unsupported_cases':4,'alias_cases':3,'data_cases':262152,'edge_cases':8,'sparse_cases':8,'public_cases':3,'helper_cases':2}
    required=['tftpClientSendErrorPacket','tftpClientProcessDataPacket','tftpClientProcessPacket','tftpClientProcessAckPacket','tftpClientProcessErrorPacket','tftpClientRetransmitPacket','socketSendTo','ipCompAddr','osGetSystemTime','swapInt16','netLock','netUnlock','IP_ADDR_ANY','IP_ADDR_UNSPECIFIED']
    for view in ['original','candidate']:
        assert all(by[view+'-'+x]['exit']==0 and not by[view+'-'+x]['timeout']for x in ['build','nm','ldd','positive'])
        symbols=(P/(view+'-nm')/'command.log').read_text();ldd=(P/(view+'-ldd')/'command.log').read_text();assert 'libc.so'in ldd
        assert all(re.search(r'\b'+fn+r'$',symbols,re.M)for fn in required)
        captured={**J(S/'inputs-before.json'),**rt};linked={}
        for dep in re.findall(r'(/[^\s()]+)',ldd):
            f=Path(dep);assert f.is_file();key=next((k for k in [str(f),str(f.resolve())]if k in captured),None);assert key is not None and H(f)==captured[key];linked[dep]={'resolved':str(f.resolve()),'captured_as':key,'sha256':H(f)}
        assert linked and any('libasan'in k for k in linked)and any('libubsan'in k for k in linked)
        output=(P/(view+'-positive')/'command.log').read_text();observed={k:int(v)for k,v in re.findall(r'(\w+)=(\d+)',output)};assert observed==expected,(observed,expected)
        result[view]={**observed,'linked_libraries':linked,'required_symbols':required,'nm_sha256':H(P/(view+'-nm')/'command.log'),'ldd_sha256':H(P/(view+'-ldd')/'command.log'),'qualification':'Finite unchanged bodies, coupled exhaustive16-bit error/block loops, real NULL/UNUSED socket errors, guarded sparse/readonly entries and actual DATA dispatcher. Neither all-input Cartesian coverage nor a general active-backend/alias/provenance theorem.'}
    specs={
      'error-null':('tftpClientSendErrorPacket','errorPacket = (TftpErrorPacket *) context->outPacket;','member access within null pointer'),
      'error-string-null':('tftpClientSendErrorPacket','if(osStrlen(errorMsg) >= TFTP_CLIENT_BLOCK_SIZE)','null pointer'),
      'error-string-short':('tftpClientSendErrorPacket','if(osStrlen(errorMsg) >= TFTP_CLIENT_BLOCK_SIZE)','heap-buffer-overflow'),
      'error-readonly':('tftpClientSendErrorPacket','errorPacket->opcode = HTONS(TFTP_OPCODE_ERROR);','WRITE memory access'),
      'error-overlap':('tftpClientSendErrorPacket','osStrcpy(errorPacket->errorMsg, errorMsg);','strcpy-param-overlap'),
      'error-socket':('socketSendTo','netLock(socket->netContext);','misaligned address 0x000000000001'),
      'data-null':('tftpClientProcessDataPacket','if(context->state == TFTP_CLIENT_STATE_RRQ)','member access within null pointer'),
      'data-packet-null':('tftpClientProcessDataPacket','if(ntohs(dataPacket->block) == context->block)','member access within null pointer'),
      'data-readonly':('tftpClientProcessDataPacket','context->serverTid = srcPort;','WRITE memory access'),
      'data-short-block':('tftpClientProcessDataPacket','if(ntohs(dataPacket->block) == context->block)','heap-buffer-overflow'),
      'data-socket':('socketSendTo','netLock(socket->netContext);','misaligned address 0x000000000001')}
    controls={};result['controls']=controls
    for n in modes:
        text=(P/n/'command.log').read_text();assert by[n]['exit']!=0 and not by[n]['timeout'];rec={'exit':by[n]['exit'],'log_sha256':H(P/n/'command.log'),'raw_log':text};controls[n]=rec
        if n.startswith('false-'):
            m=re.search(r'check \d+ line (\d+)',text);assert m;line=int(m[1]);literal=(D/'native.c').read_text().splitlines()[line-1];assert n in literal and 'CHECK('in literal
            rec.update(classification='deliberately false return/length/TID/entry-length oracle',line=line,literal=literal,source_sha256=H(D/'native.c'));continue
        rec['classification']='admitted unsafe candidate-domain witness'if n in ['error-overlap','error-socket','data-socket']else'excluded storage/string-access control'
        assert re.search(r'AddressSanitizer|runtime error:',text)
        frames=[]
        for line in text.splitlines():
            m=re.search(r'('+re.escape(str(D))+r'/[^ :]+):(\d+)(?::(\d+))?',line)
            if m:
                path=Path(m[1]);number=int(m[2]);literal=path.read_text().splitlines()[number-1];frames.append({'diagnostic':line,'source':str(path),'sha256':H(path),'line':number,'literal':literal})
        assert frames,(n,'missing exact project fault site');fn,literal,diag=specs[n];first=frames[0];assert first['literal'].strip()==literal and diag in text,(n,first,diag)
        top=next(x.strip()for x in text.splitlines()if re.match(r'\s*#0 ',x));project=next(x.strip()for x in text.splitlines()if re.match(r'\s*#\d+ ',x)and first['source']+':'+str(first['line'])in x);assert fn in project
        if n not in ['error-string-short','error-overlap']:assert fn in top
        rec['first_fault_source_binding']={'expected_function':fn,'expected_literal':literal,'actual_first_project_frame':first,'top_frame':top,'first_project_stack_frame':project,'libc_boundary':n in ['error-string-short','error-overlap'],'matched':True}
        rec['reported_project_frames']=frames;rec['reported_accesses']=re.findall(r'(?:READ|WRITE) of size \d+[^\n]*',text);rec['reported_regions']=[x for x in text.splitlines()if 'region ['in x or 'located 'in x or 'memory ranges'in x]
        # Detailed numerical geometry is checked against the actual first report below.
        if n=='data-short-block':
            access=re.search(r'READ of size (\d+) at (0x[0-9a-f]+)',text);region=re.search(r'(0x[0-9a-f]+) is located (\d+) bytes after (\d+)-byte region \[(0x[0-9a-f]+),(0x[0-9a-f]+)\)',text);assert access and region
            width,start=int(access[1]),int(access[2],16);invalid,offset,size,base,end=int(region[1],16),int(region[2]),int(region[3]),int(region[4],16),int(region[5],16)
            assert width==2 and size==3 and end-base==3 and offset==0 and invalid==end and start==base+2
            rec['geometry']={'width':width,'reported_access_start':start,'separate_reported_invalid_address':invalid,'base':base,'end':end,'size':size,'source_derived_start':base+2}
        if n=='error-string-short':
            access=re.search(r'READ of size (\d+) at (0x[0-9a-f]+)',text);region=re.search(r'(0x[0-9a-f]+) is located (\d+) bytes after (\d+)-byte region \[(0x[0-9a-f]+),(0x[0-9a-f]+)\)',text);assert access and region
            width,reported=int(access[1]),int(access[2],16);invalid,offset,size,base,end=int(region[1],16),int(region[2]),int(region[3]),int(region[4],16),int(region[5],16)
            assert width==2 and size==1 and end-base==1 and offset==0 and invalid==reported==end
            rec['geometry']={'reported_width':width,'reported_address':reported,'separate_region_invalid_address':invalid,'base':base,'end':end,'size':size,'source_string_start':base,'qualification':'The actual strlen interceptor reports READ2 at the first invalid address=end. Source argument starts at base; do not identify the reported address with an inferred machine load start.'}
        if n=='error-overlap':
            m=re.search(r'memory ranges \[(0x[0-9a-f]+),\s*(0x[0-9a-f]+)\) and \[(0x[0-9a-f]+),\s*(0x[0-9a-f]+)\) overlap',text);assert m
            dst,de,src,se=[int(x,16)for x in m.groups()];assert de-dst==se-src==11 and src==dst+1
            addresses=[(int(a,16),int(b))for a,b in re.findall(r'Address (0x[0-9a-f]+) is located in stack of thread T0 at offset (\d+) in frame',text)];assert len(addresses)==2 and addresses[0][0]==dst and addresses[1][0]==src and addresses[1][1]==addresses[0][1]+1
            objects=re.findall(r"\[(\d+), (\d+)\) 'c' \(line (\d+)\) <== Memory access at offset (\d+) is inside this variable",text);assert len(objects)==2;objs=[tuple(map(int,x))for x in objects];assert objs[0][:3]==objs[1][:3]and objs[0][2]==21 and objs[0][1]-objs[0][0]==1152;assert [x[3]for x in objs]==[a[1]for a in addresses]and objs[0][3]-objs[0][0]==620 and objs[1][3]-objs[1][0]==621
            literal=(D/'native.c').read_text().splitlines()[20];assert 'TftpClientContext c={0}'in literal
            rec['geometry']={'destination':[dst,de],'source':[src,se],'copy_bytes':11,'stack_object_size':1152,'destination_object_offset':620,'source_object_offset':621,'fixture_declaration_line':21,'fixture_declaration':literal,'fixture_sha256':H(D/'native.c'),'qualification':'Actual strcpy overlap interceptor ranges within the same captured context object; no READ/WRITE width or portable-layout theorem inferred.'}
    fixture=(D/'native.c').read_text();old='((unsigned char*)&c.block-2)'in fixture;new='((unsigned char*)&c+offsetof(TftpClientContext,block)-offsetof(TftpDataPacket,block))'in fixture;assert old!=new
    result['fixture_alias']={'original_subobject_arithmetic':old,'corrected_enclosing_object_arithmetic':new,'fixture_sha256':H(D/'native.c'),'qualification':'Historical positive alias-packet case steps outside its block subobject; retain raw machine observations, not portable C validation.'if old else'Enclosing-object pointer arithmetic with compile-time nonnegative offset check. Packed member projection and measured layout remain finite fixture assumptions, not a universal alias theorem.'}
    return result
