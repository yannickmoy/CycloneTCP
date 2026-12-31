"""Fresh single-chunk parser contracts; actual helper bodies and loop assertions."""
from pathlib import Path
import argparse,json,hashlib,os
p=argparse.ArgumentParser();p.add_argument('--profile',type=Path,required=True);p.add_argument('--entry',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();d=json.loads(a.profile.read_text());assert d['IPV6_SUPPORT']==1 and d['IPV6_TRACE_LEVEL']==5 and d['fragment_header']==8 and d['option']==2 and d['router_alert']==4 and d['size_t']==8 and d['chunk_length']==2;a.out.mkdir()
meta=r'''   requires count_storage: \valid_read(&buffer->chunkCount);
   requires count_initialized: \initialized(&buffer->chunkCount);
   requires single_chunk: buffer->chunkCount <= 1;
   requires first_storage: buffer->chunkCount == 1 ==> \valid_read(&buffer->chunk[0]);
   requires first_length_initialized: buffer->chunkCount == 1 ==> \initialized(&buffer->chunk[0].length);
'''
fit='buffer->chunkCount == 1 && offset < buffer->chunk[0].length && length <= buffer->chunk[0].length-offset'
contracts={'netBufferAt':meta+r'''   requires guarded_no_wrap: buffer->chunkCount == 1 && offset < buffer->chunk[0].length ==> length <= SIZE_MAX-offset;
   requires reached_address: '''+fit+r''' ==> \initialized(&buffer->chunk[0].address);
   requires reached_payload: '''+fit+r''' ==> \valid_read((uint8_t *)buffer->chunk[0].address+(0..buffer->chunk[0].length-1));
   terminates \true;
   exits \false;
   assigns \result \from buffer->chunkCount,buffer->chunk[0..buffer->chunkCount-1].length,buffer->chunk[0..buffer->chunkCount-1].address,offset,length,indirect:buffer;
   ensures single_result: \result == ('''+fit+r''' ? (uint8_t *)buffer->chunk[0].address+offset : (uint8_t *)\null);
   // Original returned_chunk_range assertion/loop retained; no initialization bridge.
''','netBufferGetLength':meta+r'''   terminates \true;
   exits \false;
   assigns \result \from buffer->chunkCount,buffer->chunk[0..buffer->chunkCount-1].length,indirect:buffer;
   ensures single_length: \result == (buffer->chunkCount == 0 ? 0 : buffer->chunk[0].length);
'''}
common=meta.replace('buffer','ipPacket')
first='ipPacket->chunkCount == 1 && ipPacketOffset < ipPacket->chunk[0].length && 40 <= ipPacket->chunk[0].length-ipPacketOffset'
contracts['ipv6SkipExtensionHeaders']=common+r'''   requires reached_address: '''+first+r''' ==> \initialized(&ipPacket->chunk[0].address);
   requires reached_payload: '''+first+r''' ==> \valid_read((uint8_t *)ipPacket->chunk[0].address+(0..ipPacket->chunk[0].length-1));
   requires reached_bytes_initialized: '''+first+r''' ==> \initialized((uint8_t *)ipPacket->chunk[0].address+(0..ipPacket->chunk[0].length-1));
   requires reached_outputs: '''+first+r''' ==> \valid(nextHeader) && \valid(offset);
   requires output_separation: '''+first+r''' ==> \separated(nextHeader,offset);
   terminates \true;
   exits \false;
   ensures return_domain: \result == NO_ERROR || \result == ERROR_INVALID_HEADER || \result == ERROR_NOT_FOUND;
   behavior unavailable:
      assumes !('''+first+r''');
      assigns \result;
      ensures invalid: \result == ERROR_INVALID_HEADER;
   behavior available:
      assumes '''+first+r''';
      assigns *nextHeader,*offset,\result;
      ensures offset_bound: \result == NO_ERROR ==> 40 <= *offset <= \old(ipPacket->chunk[0].length)-ipPacketOffset;
      ensures nonextension: \result == NO_ERROR ==> *nextHeader != IPV6_HOP_BY_HOP_OPT_HEADER && *nextHeader != IPV6_DEST_OPT_HEADER && *nextHeader != IPV6_ROUTING_HEADER && *nextHeader != IPV6_FRAGMENT_HEADER && *nextHeader != IPV6_AH_HEADER;
   complete behaviors;
   disjoint behaviors;
'''
active='ipPacket->chunkCount == 1 && optionsOffset < ipPacket->chunk[0].length && optionsLen <= ipPacket->chunk[0].length-optionsOffset'
contracts['ipv6ParseOptions']=common+r'''   requires guarded_no_wrap: ipPacket->chunkCount == 1 && optionsOffset < ipPacket->chunk[0].length ==> optionsLen <= SIZE_MAX-optionsOffset;
   requires reached_address: '''+active+r''' ==> \initialized(&ipPacket->chunk[0].address);
   requires reached_payload: '''+active+r''' ==> \valid_read((uint8_t *)ipPacket->chunk[0].address+(0..ipPacket->chunk[0].length-1));
   requires reached_bytes_initialized: '''+active+r''' && optionsLen > 0 ==> \initialized((uint8_t *)ipPacket->chunk[0].address+(0..ipPacket->chunk[0].length-1));
   requires no_icmp_actions: '''+active+r''' ==> \forall integer k; 0 <= k < optionsLen ==> ((uint8_t *)ipPacket->chunk[0].address)[optionsOffset+k] < 128;
   requires ancillary_output: '''+active+r''' && optionsLen > 0 && ancillary != \null ==> \valid(&ancillary->routerAlert);
   requires ancillary_separation: '''+active+r''' && optionsLen > 0 && ancillary != \null ==> \separated(&ancillary->routerAlert,(uint8_t *)ipPacket->chunk[0].address+(0..ipPacket->chunk[0].length-1),&ipPacket->chunkCount,&ipPacket->chunk[0]);
   terminates \true;
   exits \false;
   ensures return_domain: \result == NO_ERROR || \result == ERROR_FAILURE || \result == ERROR_INVALID_LENGTH || \result == ERROR_INVALID_OPTION;
   behavior unavailable:
      assumes !('''+active+r''');
      assigns \result;
      ensures failed: \result == ERROR_FAILURE;
   behavior empty:
      assumes '''+active+r''' && optionsLen == 0;
      assigns \result;
      ensures success: \result == NO_ERROR;
   behavior active_null:
      assumes '''+active+r''' && optionsLen > 0 && ancillary == \null;
      assigns \result;
   behavior active_output:
      assumes '''+active+r''' && optionsLen > 0 && ancillary != \null;
      assigns ancillary->routerAlert,\result;
   complete behaviors;
   disjoint behaviors;
'''
interfaces=[]
for name,body in contracts.items():
 (a.out/(name+'.acsl.in')).write_text('function '+name+':\n  contract:\n'+body);s='core/net_mem' if name.startswith('netBuffer') else 'ipv6/ipv6';interfaces.append({'function':name,'template':name+'.acsl.in','sites':{'CycloneTCP/'+s+'.c':'replace','CycloneTCP/'+s+'.h':('remove' if name=='ipv6ParseOptions' else 'replace')}})
loops=[('   //Loop through extension headers\n   while(type == IPV6_HOP_BY_HOP_OPT_HEADER',r'''   //Loop through extension headers
   /*@
      loop invariant n_lower: 40 <= n;
      loop invariant n_upper: n <= 67583;
      loop invariant start_bound: ipPacketOffset <= 65535;
      loop assigns n,type,extHeader,fragHeader;
      loop variant 67583-n;
   */
   while(type == IPV6_HOP_BY_HOP_OPT_HEADER'''),('   //Parse options\n   for(i = 0; i < optionsLen; )',r'''   //Parse options
   /*@
      loop invariant index_bound: 0 <= i <= optionsLen+257;
      loop invariant options_bound: optionsLen <= 65535;
      loop variant optionsLen+257-i;
      // Guarded ancillary loop frame remains an explicit missing specification.
   */
   for(i = 0; i < optionsLen; )''')]
edits=[{'path':'CycloneTCP/ipv6/ipv6.c','before':x,'after':y,'reason':'Fresh requested bounded-progress obligations; no helper-return or initialized-local bridge.'} for x,y in loops]
(a.out/'interfaces.json').write_text(json.dumps({'interfaces':interfaces,'annotation_edits':edits,'extra_sources':[{'source':os.path.relpath(a.entry.resolve(),a.out),'destination':'CycloneTCP/proof/frama-c/codebase/contexts/ipv6-extension-parsing-entry.c'}]},indent=2)+'\n')
(a.out/'scope.json').write_text(json.dumps({'reviewed':False,'accepted':False,'certified':False,'profile':d,'profile_sha256':hashlib.sha256(a.profile.read_bytes()).hexdigest(),'domain':'Empty or one chunk. Empty admits arbitrary offsets/lengths and NULL unused storage. One chunk requires containing descriptor readable, only length initialized unless payload is actually returned. Full payload readability, and full-byte initialization on active parsing, are stronger domains; metadata maxChunkCount/size and unused address need not initialize.','skip':'All extension chains in single uint16-length chunk, including actual fragment/AH length handling, fresh termination/progress. Active outputs must be valid and mutually separated even on later errors; output aliases with packet/descriptor admitted because writes follow all reads. No exact chain semantics, later-error unchanged-output or full segmented API theorem.','options':'Active bytes all <128 is stronger than reached option types and excludes ICMP-producing actions. Includes PAD1/PADN/RouterAlert and unknown skip/discard, real second At and length rereads. Active nonNULL ancillary requires field writable/separated even when no RouterAlert is reached. Missing guarded loop frame remains explicit.','helpers':'Fresh restricted count0/1 At/GetLength replace original broader interfaces; original helper loops and returned-range assertion unchanged and independently checked. No success/initialization bridge.','ordinary':'Actual icmpv6SendErrorMessage and IPv6 HopByHop/Dest callers separately assessed; no inherited closure.','native':'Broader segmented, ICMP-boundary, inactive bytes and aliases will be separate finite actual-body observations, not candidate satisfiability or portable alias theorem.'},indent=2)+'\n');os.sync()
