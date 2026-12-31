"""Source-bound candidates; all new clauses are obligations, never providers."""
from pathlib import Path
import argparse,hashlib,importlib.util,json,os,sys
p=argparse.ArgumentParser();p.add_argument('--root',type=Path,required=True);p.add_argument('--profile',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();a.out.mkdir();rp=Path(__file__).resolve().parent.parent
spec=importlib.util.spec_from_file_location('adapter',rp/'original-body-adapter-continuous-v3/lane_importer.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);u=m.upstream()
profile=json.loads(a.profile.read_text());assert profile['SLAAC_TRACE_LEVEL']==4 and profile['sizeof_size_t']==8 and profile['little_endian'] and profile['linux_clock'];N=profile['measured_sizes']['IPV6_ADDR_LIST_SIZE'];assert N>=1
sha=lambda x:hashlib.sha256(Path(x).read_bytes()).hexdigest()
def original(path,name):
 rows=[r for r in u.extract((a.root.parent/path).read_text()) if r['function']==name];assert len(rows)==1;return rows[0]['body']
# Native profile explicitly binds the little-endian decoder used in this guard.
def decoded(f):return f'(({f} & 255)*16777216 + (({f} >> 8) & 255)*65536 + (({f} >> 16) & 255)*256 + (({f} >> 24) & 255))'
link='(option->prefix.b[0] == 254 && (option->prefix.b[1] & 192) == 128)'
accepted=f'option != \\null && option->length == 4 && option->a != 0 && !{link} && option->validLifetime != 0 && {decoded("option->preferredLifetime")} <= {decoded("option->validLifetime")} && option->prefixLength == 64'
prefix=r'''   requires option_storage: option != \null ==> \valid_read(option);
   requires length_read: option != \null ==> \initialized(&option->length);
   requires full_option_after_length: option != \null && option->length == 4 ==> \initialized(option);
   requires reached_context: @A@ ==> \valid(context) && \initialized(&context->interface);
   requires reached_interface: @A@ ==> \valid(context->interface);
   requires reached_eui: @A@ ==> \initialized(context->interface->eui64.w + (0 .. 3));
   requires reached_rows: @A@ ==> (\forall integer k; 1 <= k < @N@ ==>
      \initialized(context->interface->ipv6Context.addrList[k].addr.b + (0 .. 15)) &&
      \initialized(&context->interface->ipv6Context.addrList[k].permanent) &&
      \initialized(&context->interface->ipv6Context.addrList[k].state) &&
      \initialized(&context->interface->ipv6Context.addrList[k].preferredLifetime) &&
      \initialized(&context->interface->ipv6Context.addrList[k].validLifetime) &&
      \initialized(&context->interface->ipv6Context.addrList[k].timestamp));
   terminates \true;
   exits \false;
   // General accepted effects/callbacks remain unbounded and callee cuts remain.
   behavior ignored:
      assumes !(@A@);
      assigns \nothing;
'''.replace('@A@',accepted).replace('@N@',str(N))
active='context->running != 0 && context->interface != \\null && context->interface->ipv6Context.addrList[0].state == IPV6_ADDR_STATE_PREFERRED'
router=r'''   requires context_storage: \valid_read(context);
   requires context_fields: \initialized(&context->interface) && \initialized(&context->running);
   requires state_storage: context->running != 0 && context->interface != \null ==> \valid_read(context->interface) && \initialized(&context->interface->ipv6Context.addrList[0].state);
   requires active_context: @A@ ==> \valid(context) && \valid(context->interface);
   requires active_context_fields: @A@ ==> \initialized(&context->manualDnsConfig) && \initialized(&context->parseRouterAdvCallback);
   requires active_length: @A@ ==> sizeof(NdpRouterAdvMessage) <= length <= 4294967295;
   requires active_message: @A@ ==> \valid_read(message) && \valid_read((uint8_t *)message + (0 .. length-1));
   requires active_options: @A@ ==> \initialized((uint8_t *)message + (sizeof(NdpRouterAdvMessage) .. length-1));
   terminates \true;
   exits \false;
   // No general bounded frame, callback-preservation or post-helper progress claim.
   behavior stopped:
      assumes context->running == 0;
      assigns \nothing;
   behavior no_preferred_address:
      assumes context->running != 0;
      assumes context->interface == \null || context->interface->ipv6Context.addrList[0].state != IPV6_ADDR_STATE_PREFERRED;
      assigns \nothing;
'''.replace('@A@',active)
getter=r'''   requires state_storage: interface != \null ==> \valid_read(interface);
   requires state_initialized: interface != \null ==> \initialized(&interface->ipv6Context.addrList[0].state);
   terminates \true;
   exits \false;
   assigns \result \from indirect:interface, (&interface->ipv6Context.addrList[0].state)[0 .. (interface != \null ? 0 : -1)];
   ensures null_result: interface == \null ==> \result == IPV6_ADDR_STATE_INVALID;
   ensures stored_result: interface != \null ==> \result == interface->ipv6Context.addrList[0].state;
'''
comp=original('CycloneTCP/ipv6/ipv6_misc.c','ipv6CompPrefix')+r'''
   ensures ten_bit_result: length == 10 ==> (\result != FALSE <==>
      ipAddr1->b[0] == ipAddr2->b[0] && (ipAddr1->b[1] & 192) == (ipAddr2->b[1] & 192));
'''
clock='   terminates \\true;\n   exits \\false;\n   // Actual Linux gettimeofday and arithmetic; no initialized-result bridge.\n'
specs={'slaacParsePrefixInfoOption':(prefix,'CycloneTCP/ipv6/slaac_misc'), 'slaacParseRouterAdv':(router,'CycloneTCP/ipv6/slaac_misc'),'ipv6GetLinkLocalAddrState':(getter,'CycloneTCP/ipv6/ipv6'),'ipv6CompPrefix':(comp,'CycloneTCP/ipv6/ipv6_misc'),'osGetSystemTime':(clock,'Common/os_port_none')}
interfaces=[]
for name,(body,path) in specs.items():
 (a.out/(name+'.acsl.in')).write_text('function '+name+':\n  contract:\n'+body+'\n');interfaces.append({'function':name,'template':name+'.acsl.in','sites':{path+'.c':'replace',path+'.h':'remove'}})
entry=Path(__file__).parent/'entry.c';(a.out/'interfaces.json').write_text(json.dumps({'interfaces':interfaces,'extra_sources':[{'source':os.path.relpath(entry,a.out),'destination':'CycloneTCP/proof/frama-c/codebase/contexts/slaac-router-prefix-entry.c'}]},indent=2)+'\n')
prior={}
for path,names in [('CycloneTCP/ipv6/slaac_misc.c',['slaacParsePrefixInfoOption','slaacParseRouterAdv']),('CycloneTCP/ipv6/ipv6.c',['ipv6GetLinkLocalAddrState']),('CycloneTCP/ipv6/ipv6_misc.c',['ipv6CompPrefix','ipv6SetAddr','ipv6ChangeAddrState']),('CycloneTCP/ipv6/ndp_misc.c',['ndpGetOption']),('CycloneTCP/core/nic.c',['nicGetLogicalInterface'])]:
 prior[path]={'sha256':sha(a.root.parent/path),'contracts':{name:original(path,name) for name in names}}
(a.out/'canonical-discovery.json').write_text(json.dumps(prior,indent=2)+'\n')
(a.out/'scope.json').write_text(json.dumps({'reviewed':False,'accepted':False,'certified':False,'profile':profile,'profile_sha256':sha(a.profile),'primary_targets':['slaacParsePrefixInfoOption','slaacParseRouterAdv'],'accepted_guard':accepted,'stronger_domains':['Prefix length4 requires initialized whole typed option including unused/reserved fields, not just reached bitfield bytes.','Accepted Prefix requires mutable containing context/interface and all reached row fields, including fields unused for permanent/tentative rows.','Router accepted length is capped at UINT32_MAX and all option bytes initialized; callback validity/preservation, typed option extents and post-helper offset progress remain unresolved.'],'aliases':'No blanket separation. Cached pointers and subsequent rereads remain actual source behavior; unbounded general effects retain alias/callback cuts.','clock':'Linux gettimeofday actual body; prior systemTicks scope is not reused.','helpers':'Getter/new10bit relation/clock are fresh obligations. Original NDP finder/logical interface/SetAddr/ChangeAddrState and libc interfaces remain independent cuts.','frames':'Only ignored/stopped/nonpreferred behaviors request assigns-nothing; accepted effects are unbounded.','termination':'Requested true; callbacks, progress and helper closure remain obligations.','caller_impact':'No all-public-domain theorem claimed. Guarded field/bitfield/union/init semantics remain Typed-qualified.'},indent=2)+'\n');os.sync()
