"""Read-only actual native status, symbols, counts, first-site and exclusion audit."""
import pathlib,re,json
from source_span import function_span

def validate_native(P,S,rt,D,cs,H,J):
 by={x['name']:x for x in cs};out={'scope':'Finite unchanged-body observations only. Actual empty UDP receive queue/no-RTOS helpers. No send/backend progress or arbitrary callback theorem.','views':{},'controls':{}}
 required=['tftpClientFlushFile','tftpClientProcessEvents','tftpClientWriteFile','tftpClientReadFile','socketReceiveFrom','udpReceiveDatagram','netLock','netUnlock','osResetEvent','osWaitForEvent','osGetSystemTime']
 expected={'checks':923666,'flush':459007,'events':257,'empty':1024,'ordinary':2}
 for view in ['original','candidate']:
  for suffix in ['build','nm','ldd','positive']:
   x=by[view+'-'+suffix];assert x['exit']==0 and not x['timeout'],(view,suffix)
  text=(P/(view+'-positive')/'command.log').read_text();pairs=dict((a,int(b))for a,b in re.findall(r'(checks|flush|events|empty|ordinary)=(\d+)',text));assert pairs==expected,(view,pairs,expected)
  nm=(P/(view+'-nm')/'command.log').read_text();symbols={n:re.findall(r'^.*\b[Tt]\s+'+re.escape(n)+r'$',nm,re.M)for n in required};assert all(len(x)==1 for x in symbols.values())
  ldd=(P/(view+'-ldd')/'command.log').read_text();assert 'libc.so.6'in ldd and 'not found'not in ldd
  out['views'][view]={'counts':pairs,'positive_sha256':H(P/(view+'-positive')/'command.log'),'nm_sha256':H(P/(view+'-nm')/'command.log'),'symbols':symbols,'ldd_sha256':H(P/(view+'-ldd')/'command.log'),'binary_sha256':H(P/(view+'-native'))}
 siteplan={
 'events-null':('tftp/tftp_client_misc-unit.c',['error = socketReceiveFrom(context->socket, &srcIpAddr, &srcPort,','context->inPacket, TFTP_CLIENT_MAX_PACKET_SIZE, &context->inPacketLen, 0);'],'tftpClientProcessEvents','excluded: socket field validity'),
 'events-readonly':('core/socket-unit.c','*received = 0;','socketReceiveFrom','excluded: writable count field'),
 'flush-invalid':('tftp/tftp_client-unit.c','if(context->state == TFTP_CLIENT_STATE_DATA)','tftpClientFlushFile','excluded: valid initialized state'),
 'flush-ack-readonly':('tftp/tftp_client-unit.c','context->block++;','tftpClientFlushFile','admitted unsafe domain: only readable state required'),
 'events-socket':('core/socket-unit.c','netLock(socket->netContext);','socketReceiveFrom','admitted unsafe domain: pointed socket not required valid')}
 for mode,(rel,literal,fn,scope)in siteplan.items():
  row=by[mode];assert row['exit']!=0 and not row['timeout'];log=(P/mode/'command.log').read_text();source=D/'candidate'/rel;text=source.read_text();allowed=literal if isinstance(literal,list)else[literal];lines=[i+1 for i,l in enumerate(text.splitlines())if l.strip()in allowed];assert lines,(mode,literal)
  # The first diagnostic source location, not arbitrary stack presence, binds the site.
  locations=re.findall(re.escape(str(source))+r':(\d+)(?::\d+)?',log);assert locations,(mode,'missing source location');first=int(locations[0]);lo,hi=function_span(text,fn);assert first in lines and lo<=first<=hi,(mode,first,lines,lo,hi)
  assert 'runtime error:'in log or 'AddressSanitizer'in log
  out['controls'][mode]={'scope':scope,'exit':row['exit'],'log_sha256':H(P/mode/'command.log'),'source':str(source),'source_sha256':H(source),'first_diagnostic_line':first,'literal':text.splitlines()[first-1],'expected_function':fn,'function_stack_present':fn in log,'argument_evaluation_qualification':'For NULL Events, either exact call-argument line may be reported first; C does not order argument evaluation. The actual first reported line/literal is retained.' if mode=='events-null' else None,'reported_access_widths':re.findall(r'(READ|WRITE) of size (\d+)',log),'qualification':'NULL/misalignment/read-only/address-one controls have no heap allocation geometry; do not invent access widths not reported by the sanitizer.'}
 for mode in ['false-flush-error','false-events-frame']:
  row=by[mode];text=(P/mode/'command.log').read_text();assert row['exit']!=0 and not row['timeout']and re.search(r'check \d+ line \d+',text);assert 'ERROR: AddressSanitizer'not in text and 'runtime error:'not in text
  out['controls'][mode]={'scope':'Deliberately false finite native oracle; not an API postcondition theorem.','exit':row['exit'],'log_sha256':H(P/mode/'command.log')}
 for mode in ['excluded-retry-send','excluded-flush-send']:
  row=by[mode];text=(P/mode/'command.log').read_text();assert row['exit']!=0 and not row['timeout']and text.count('EXCLUDED_UDP_SEND')==1;assert 'ERROR: AddressSanitizer'not in text and 'runtime error:'not in text
  out['controls'][mode]={'scope':'Reached named abort-only UDP send boundary; no normal return, later timestamp/retry update or network progress evidence.','exit':row['exit'],'log_sha256':H(P/mode/'command.log')}
 return out
