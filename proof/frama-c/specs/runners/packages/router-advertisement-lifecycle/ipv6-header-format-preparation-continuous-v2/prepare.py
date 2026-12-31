"""Fresh first-chunk contracts; unchanged real bodies and original At loop/assertion."""
from pathlib import Path
import argparse,json,hashlib,os
p=argparse.ArgumentParser();p.add_argument('--profile',type=Path,required=True);p.add_argument('--entry',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();d=json.loads(a.profile.read_text());assert d['IPV6_SUPPORT']==1 and d['IPV6_TRACE_LEVEL']==5 and d['hop_header']+d['router_alert']+d['option']==8 and d['fragment_header']==8 and d['size_t']==8 and d['little_endian'] and not d['cpu_big_endian_macro'];a.out.mkdir()
helper=r'''   requires count_storage: \valid_read(&buffer->chunkCount);
   requires count_initialized: \initialized(&buffer->chunkCount);
   requires nonempty: buffer->chunkCount > 0;
   requires first_storage: \valid_read(&buffer->chunk[0].address) && \valid_read(&buffer->chunk[0].length);
   requires first_initialized: \initialized(&buffer->chunk[0].address) && \initialized(&buffer->chunk[0].length);
   requires first_offset: offset < buffer->chunk[0].length;
   requires first_extent: length <= buffer->chunk[0].length-offset;
   requires first_payload: \valid_read((uint8_t *)buffer->chunk[0].address + (0..buffer->chunk[0].length-1));
   terminates \true;
   exits \false;
   assigns \result \from buffer->chunkCount,buffer->chunk[0].address,buffer->chunk[0].length,offset,length,indirect:buffer;
   ensures exact_first: \result == (uint8_t *)buffer->chunk[0].address+offset;
   // No returned-local initialization bridge. Original loop and range assertion retained.
'''
common=r'''   requires offset_storage: \valid_read(offset);
   requires offset_initialized: \initialized(offset);
   requires active_outputs: *offset >= 8 ==> \valid(offset) && \valid(nextHeader);
   requires active_next_initialized: *offset >= 8 ==> \initialized(nextHeader);
   requires active_count_storage: *offset >= 8 ==> \valid_read(&buffer->chunkCount);
   requires active_count_initialized: *offset >= 8 ==> \initialized(&buffer->chunkCount);
   requires active_nonempty: *offset >= 8 ==> buffer->chunkCount > 0;
   requires active_first_storage: *offset >= 8 ==> \valid_read(&buffer->chunk[0].address) && \valid_read(&buffer->chunk[0].length);
   requires active_first_initialized: *offset >= 8 ==> \initialized(&buffer->chunk[0].address) && \initialized(&buffer->chunk[0].length);
   requires active_first_extent: *offset >= 8 ==> *offset <= buffer->chunk[0].length;
   requires active_payload: *offset >= 8 ==> \valid((uint8_t *)buffer->chunk[0].address + (0..buffer->chunk[0].length-1));
   requires active_separation: *offset >= 8 ==> \separated(offset,nextHeader,
      (uint8_t *)buffer->chunk[0].address + (0..buffer->chunk[0].length-1),
      &buffer->chunkCount,&buffer->chunk[0].address,&buffer->chunk[0].length);
   terminates \true;
   exits \false;
   behavior insufficient:
      assumes *offset < 8;
      assigns \result \from *offset,indirect:offset;
      ensures invalid: \result == ERROR_INVALID_PARAMETER;
   behavior first_chunk:
      assumes *offset >= 8;
      assigns *offset,*nextHeader,
         ((uint8_t *)buffer->chunk[0].address)[*offset-8 .. *offset-1],\result;
      ensures success: \result == NO_ERROR;
      ensures offset_reduced: *offset == \old(*offset)-8;
      ensures previous_next: ((uint8_t *)\old(buffer->chunk[0].address))[\old(*offset)-8] == \old(*nextHeader);
      ensures second_zero: ((uint8_t *)\old(buffer->chunk[0].address))[\old(*offset)-7] == 0;
'''
contracts={'netBufferAt':helper}
for name,kind in [('ipv6FormatHopByHopOptHeader','hop'),('ipv6FormatFragmentHeader','fragment')]:
 body=common
 if kind=='hop':
  body+=r'''      ensures next_kind: *nextHeader == IPV6_HOP_BY_HOP_OPT_HEADER;
      ensures router_alert_type: ((uint8_t *)\old(buffer->chunk[0].address))[\old(*offset)-6] == IPV6_OPTION_TYPE_ROUTER_ALERT;
      ensures router_alert_length: ((uint8_t *)\old(buffer->chunk[0].address))[\old(*offset)-5] == 2;
      ensures router_alert_zero: ((uint8_t *)\old(buffer->chunk[0].address))[\old(*offset)-4] == 0 && ((uint8_t *)\old(buffer->chunk[0].address))[\old(*offset)-3] == 0;
      ensures padding: ((uint8_t *)\old(buffer->chunk[0].address))[\old(*offset)-2] == IPV6_OPTION_TYPE_PADN && ((uint8_t *)\old(buffer->chunk[0].address))[\old(*offset)-1] == 0;
'''
 else:
  body+=r'''      ensures next_kind: *nextHeader == IPV6_FRAGMENT_HEADER;
      ensures fragment_high: ((uint8_t *)\old(buffer->chunk[0].address))[\old(*offset)-6] == ((fragOffset & 65535) >> 8);
      ensures fragment_low: ((uint8_t *)\old(buffer->chunk[0].address))[\old(*offset)-5] == (fragOffset & 255);
'''
  for i in range(4):body+=f'      ensures identifier_{i}: ((uint8_t *)\\old(buffer->chunk[0].address))[\\old(*offset)-{4-i}] == ((fragId >> {24-i*8}) & 255);\n'
 body+='   complete behaviors;\n   disjoint behaviors;\n';contracts[name]=body
interfaces=[]
for name,body in contracts.items():
 (a.out/(name+'.acsl.in')).write_text('function '+name+':\n  contract:\n'+body)
 source='core/net_mem' if name=='netBufferAt' else 'ipv6/ipv6'
 interfaces.append({'function':name,'template':name+'.acsl.in','sites':{'CycloneTCP/'+source+'.c':'replace','CycloneTCP/'+source+'.h':'replace'}})
(a.out/'interfaces.json').write_text(json.dumps({'interfaces':interfaces,'extra_sources':[{'source':os.path.relpath(a.entry.resolve(),a.out),'destination':'CycloneTCP/proof/frama-c/codebase/contexts/ipv6-header-format-entry.c'}]},indent=2)+'\n')
(a.out/'scope.json').write_text(json.dumps({'reviewed':False,'accepted':False,'certified':False,'profile':d,'profile_sha256':hashlib.sha256(a.profile.read_bytes()).hexdigest(),'primary_domain':'Union of full insufficient-offset path and explicitly restricted first-chunk active path. Early paths permit readonly offset, NULL unused nextHeader/buffer and no separation. Active outputs/descriptor first fields valid; only count/address/length/nextHeader/offset initialized. maxChunkCount,size,suffix descriptors and payload contents need not be initialized.','active_separation':'Explicit pairwise separation of offset,nextHeader,whole first payload and three reached descriptor fields. Excludes legitimate active overlaps; not a general alias theorem. Assigns locations are evaluated in prestate; field posts use old address/offset/nextHeader.','helper_domain':'Fresh narrow first-chunk nonempty At, with only reached metadata initialized, offset inside first chunk and request fitting. Original broader helper preconditions/posts replaced in C/H; its actual loop and returned-range assertion unchanged and independently checked. No success/result-init bridge.','excluded':'General later-chunk successful calls, active aliases, active headers whose eight writable bytes exceed logical first chunk, and malformed descriptors. Broader native and actual SendDatagram diagnostics separate.','frame':'Early result-only From; active bounded output locations attempted, without specific From dependency bound. No whole API or caller closure.'},indent=2)+'\n');os.sync()
