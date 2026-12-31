"""Fresh malformed-capacity candidate; no logger or helper-success assumptions."""
from pathlib import Path
import argparse,json,hashlib,os
p=argparse.ArgumentParser()
p.add_argument('--profile',type=Path,required=True)
p.add_argument('--entry',type=Path,required=True)
p.add_argument('--out',type=Path,required=True)
a=p.parse_args();d=json.loads(a.profile.read_text())
assert d['IPV6_SUPPORT']==1 and d['IPV6_TRACE_LEVEL']==5 and d['size_t']==8 and d['chunk_length']==2
assert d['hop']==2 and d['dest']==2
a.out.mkdir()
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
   // Actual loop and returned_chunk_range assertion retained; no initialization bridge.
'''}
first='ipPacket->chunkCount == 1 && *headerOffset < ipPacket->chunk[0].length && 2 <= ipPacket->chunk[0].length-*headerOffset'
for name,typ in [('ipv6ParseHopByHopOptHeader','Ipv6HopByHopOptHeader'),('ipv6ParseDestOptHeader','Ipv6DestOptHeader')]:
 field='(('+typ+' *)((uint8_t *)ipPacket->chunk[0].address+*headerOffset))->hdrExtLen'
 contracts[name]=r'''   requires offset_storage: \valid_read(headerOffset);
   requires offset_initialized: \initialized(headerOffset);
'''+meta.replace('buffer','ipPacket')+r'''   requires reached_address: '''+first+r''' ==> \initialized(&ipPacket->chunk[0].address);
   requires reached_payload: '''+first+r''' ==> \valid_read((uint8_t *)ipPacket->chunk[0].address+(0..ipPacket->chunk[0].length-1));
   requires reached_length_initialized: '''+first+r''' ==> \initialized(&'''+field+r''');
   requires malformed_capacity: '''+first+r''' ==> 8 * '''+field+r''' + 8 > ipPacket->chunk[0].length-*headerOffset;
   terminates \true;
   exits \false;
   assigns \result;
   ensures capacity_failure: \result == ERROR_FAILURE;
   ensures offset_unchanged: *headerOffset == \old(*headerOffset);
'''
for helper in ['osSuspendAllTasks','osResumeAllTasks']:
 contracts[helper]=r'''   terminates \true;
   exits \false;
   assigns \nothing;
'''
interfaces=[]
for name,body in contracts.items():
 (a.out/(name+'.acsl.in')).write_text('function '+name+':\n  contract:\n'+body)
 unit='Common/os_port_none' if name.startswith('os') else ('CycloneTCP/core/net_mem' if name=='netBufferAt' else 'CycloneTCP/ipv6/ipv6')
 interfaces.append({'function':name,'template':name+'.acsl.in','sites':{unit+'.c':'replace',unit+'.h':'replace'}})
(a.out/'interfaces.json').write_text(json.dumps({'interfaces':interfaces,'annotation_edits':[],
 'extra_sources':[{'source':os.path.relpath(a.entry.resolve(),a.out),'destination':'CycloneTCP/proof/frama-c/codebase/contexts/ipv6-options-header-entry.c'}]},indent=2)+'\n')
(a.out/'scope.json').write_text(json.dumps({'reviewed':False,'accepted':False,'certified':False,
 'profile':d,'profile_sha256':hashlib.sha256(a.profile.read_bytes()).hexdigest(),
 'admitted':'Count0 or one chunk; always readable initialized headerOffset. First-header failure permits unused NULL interface/nextHeaderOffset/ancillary and uninitialized address/payload. Second-capacity failure requires actual readable whole payload for the independently attempted At helper, but initializes only reached hdrExtLen. Readonly and overlapping inputs are allowed; no blanket separation or writable outputs.',
 'excluded':'Every successful second At, logger/options/ICMP path, multichunk descriptor and general packet caller is outside primary candidate. Broad native and ordinary diagnostics remain separate.',
 'helper':'Fresh actual Suspend/Resume declaration and empty-body definition contracts (terminates true/exits false/assigns nothing), independently scheduled rather than taking model success. Fresh single-chunk At interface and actual unchanged body/loop/assertion independently scheduled. Its open local initialization/pointer/model/frame cuts condition target results; no imported certificate.',
 'ordering':'Read headerOffset before first At; cache hdrExtLen-derived8..2048 length before second At. Neither failure reaches logging. Unsigned no-wrap facts must follow actual uint16 descriptor length and reached offset, not an added assumed bridge.',
 'from':'Target assigns result only; no explicit exact result dependency theorem. Actual-body finite From and all model gaps retained.',
 'initialization':'No all-byte initialized requirement; typed packed-field initialization and pointer formation remain model-qualified.'},indent=2)+'\n');os.sync()
