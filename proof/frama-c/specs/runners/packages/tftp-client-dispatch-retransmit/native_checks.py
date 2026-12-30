"""Read-only actual native status, symbols, counts, first-site and exclusion audit."""
import pathlib,re,json
from source_span import function_span

def validate_native(P,S,rt,D,cs,H,J):
 by={x['name']:x for x in cs};out={'scope':'Finite unchanged-body observations only. Actual address/packet/state/NULL-socket and invalid-socket bodies/no-RTOS helpers. No send/backend progress theorem; ordinary EventsRetry ends at a named exclusion.','views':{},'controls':{}}
 required=['tftpClientProcessPacket','tftpClientRetransmitPacket','ipCompAddr','tftpClientProcessDataPacket','tftpClientProcessAckPacket','tftpClientProcessErrorPacket','tftpClientProcessEvents','socketSendTo','socketReceiveFrom','udpReceiveDatagram','netLock','netUnlock','osGetSystemTime','swapInt16']
 expected={'checks':74619,'ip':4439,'packet':65546,'retransmit':2308,'ordinary':4}
 for view in ['original','candidate']:
  for suffix in ['build','nm','ldd','positive']:
   x=by[view+'-'+suffix];assert x['exit']==0 and not x['timeout'],(view,suffix)
  text=(P/(view+'-positive')/'command.log').read_text();pairs=dict((a,int(b))for a,b in re.findall(r'(checks|ip|packet|retransmit|ordinary)=(\d+)',text));assert pairs==expected,(view,pairs,expected)
  nm=(P/(view+'-nm')/'command.log').read_text();symbols={n:re.findall(r'^.*\b[Tt]\s+'+re.escape(n)+r'$',nm,re.M)for n in required};assert all(len(x)==1 for x in symbols.values())
  ldd=(P/(view+'-ldd')/'command.log').read_text();assert 'libc.so.6'in ldd and 'not found'not in ldd
  out['views'][view]={'counts':pairs,'positive_sha256':H(P/(view+'-positive')/'command.log'),'nm_sha256':H(P/(view+'-nm')/'command.log'),'symbols':symbols,'ldd_sha256':H(P/(view+'-ldd')/'command.log'),'binary_sha256':H(P/(view+'-native'))}
 siteplan={
 'packet-null-source':('core/ip-unit.c','if(ipAddr1->length == sizeof(Ipv4Addr) && ipAddr2->length == sizeof(Ipv4Addr))','ipCompAddr','excluded: readable initialized first length'),
 'packet-invalid-context':('tftp/tftp_client_misc-unit.c','if(!ipCompAddr(srcIpAddr, &context->serverIpAddr))','tftpClientProcessPacket','excluded: valid context member storage'),
 'ip-null-second':('core/ip-unit.c','if(ipAddr1->length == 0 && ipAddr2->length == 0)','ipCompAddr','excluded: second length reached for first length zero'),
 'packet-readonly':('tftp/tftp_client_misc-unit.c','context->serverTid = srcPort;','tftpClientProcessDataPacket','admitted unsafe dispatcher domain: reached handler needs writable context'),
 'retransmit-null':('tftp/tftp_client_misc-unit.c','if(context->state == TFTP_CLIENT_STATE_RRQ ||','tftpClientRetransmitPacket','excluded: valid initialized state'),
 'retransmit-socket':('core/socket-unit.c','netLock(socket->netContext);','socketSendTo','admitted unsafe domain: pointed socket not required valid')}
 for mode,(rel,literal,fn,scope)in siteplan.items():
  row=by[mode];assert row['exit']!=0 and not row['timeout'];log=(P/mode/'command.log').read_text();source=D/'candidate'/rel;text=source.read_text();allowed=literal if isinstance(literal,list)else[literal];lines=[i+1 for i,l in enumerate(text.splitlines())if l.strip()in allowed];assert lines,(mode,literal)
  # The first diagnostic source location, not arbitrary stack presence, binds the site.
  locations=re.findall(re.escape(str(source))+r':(\d+)(?::\d+)?',log);assert locations,(mode,'missing source location');first=int(locations[0]);lo,hi=function_span(text,fn);assert first in lines and lo<=first<=hi,(mode,first,lines,lo,hi)
  assert 'runtime error:'in log or 'AddressSanitizer'in log
  out['controls'][mode]={'scope':scope,'exit':row['exit'],'log_sha256':H(P/mode/'command.log'),'source':str(source),'source_sha256':H(source),'first_diagnostic_line':first,'literal':text.splitlines()[first-1],'expected_function':fn,'function_stack_present':fn in log,'argument_evaluation_qualification':'Context member address formation is part of the actual call expression; no NULL/invalid-context exemption is inferred from an early address mismatch.' if mode=='packet-invalid-context' else None,'reported_access_widths':re.findall(r'(READ|WRITE) of size (\d+)',log),'qualification':'NULL/misalignment/read-only/address-one controls have no heap allocation geometry; do not invent access widths not reported by the sanitizer.'}
 for mode in ['false-ip-zero','false-packet-frame','false-retransmit-error']:
  row=by[mode];text=(P/mode/'command.log').read_text();assert row['exit']!=0 and not row['timeout']and re.search(r'check \d+ line \d+',text);assert 'ERROR: AddressSanitizer'not in text and 'runtime error:'not in text
  out['controls'][mode]={'scope':'Deliberately false finite native oracle; not an API postcondition theorem.','exit':row['exit'],'log_sha256':H(P/mode/'command.log')}
 for mode in ['excluded-retransmit-send','excluded-events-retry']:
  row=by[mode];text=(P/mode/'command.log').read_text();assert row['exit']!=0 and not row['timeout']and text.count('EXCLUDED_UDP_SEND')==1;assert 'ERROR: AddressSanitizer'not in text and 'runtime error:'not in text
  out['controls'][mode]={'scope':'Reached named abort-only UDP send boundary; no normal return, later timestamp/retry update or network progress evidence.','exit':row['exit'],'log_sha256':H(P/mode/'command.log')}
 return out
