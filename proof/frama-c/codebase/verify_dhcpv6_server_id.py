"""Investigate DHCPv6 server identifier comparison with guarded byte requirements and the actual byte-swap helper."""
import argparse,pathlib,json,sys,shlex,re,subprocess,hashlib,csv,collections
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);p.add_argument('--baseline',action='store_true');p.add_argument('--lengths-only',action='store_true');p.add_argument('--char-view',action='store_true');p.add_argument('--mismatch-only',action='store_true');args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();target=run/'core__net.c/netSetMacAddr';profile=target.parent;fn='dhcpv6ClientCheckServerId';view=w/'view';view.mkdir();config=w/'config';config.mkdir();h=config/'net_config.h';h.write_text((profile/'config/net_config.h').read_text()+'\n#undef DHCPV6_CLIENT_SUPPORT\n#define DHCPV6_CLIENT_SUPPORT ENABLED\n')
spec=r'''/*@
 requires \valid_read(&context->serverIdLen);
 requires \initialized(&context->serverIdLen);
 requires \valid_read(&serverIdOption->length);
 requires \initialized(&serverIdOption->length);
 requires ((uint16_t)NTOHS(serverIdOption->length))==context->serverIdLen ==> \valid_read(context->serverId+(0 .. context->serverIdLen-1));
 requires ((uint16_t)NTOHS(serverIdOption->length))==context->serverIdLen ==> \initialized(context->serverId+(0 .. context->serverIdLen-1));
 requires ((uint16_t)NTOHS(serverIdOption->length))==context->serverIdLen ==> \valid_read(serverIdOption->value+(0 .. context->serverIdLen-1));
 requires ((uint16_t)NTOHS(serverIdOption->length))==context->serverIdLen ==> \initialized(serverIdOption->value+(0 .. context->serverIdLen-1));
 requires ((uint16_t)NTOHS(serverIdOption->length))==context->serverIdLen && context->serverIdLen==0 ==> \object_pointer(&context->serverId[0]);
 terminates \true;
 exits \false;
 assigns \result \from context->serverIdLen,serverIdOption->length,
  context->serverId[0 .. (((uint16_t)NTOHS(serverIdOption->length))==context->serverIdLen ? context->serverIdLen : 0)-1],
  serverIdOption->value[0 .. (((uint16_t)NTOHS(serverIdOption->length))==context->serverIdLen ? context->serverIdLen : 0)-1],indirect:context,indirect:serverIdOption;
 ensures \result==((((uint16_t)NTOHS(serverIdOption->length))==context->serverIdLen && (\forall integer k;0<=k<context->serverIdLen ==> serverIdOption->value[k]==context->serverId[k])) ? TRUE : FALSE);
*/'''
if args.char_view:
 assert not args.baseline
 guard='((uint16_t)NTOHS(serverIdOption->length))==context->serverIdLen'
 clauses=''
 for pointer in ['((char*)&context->serverId[0])','((char*)serverIdOption->value)']:
  clauses+=' requires '+guard+' ==> \\valid_read('+pointer+'+(0 .. context->serverIdLen-1));\n'
  clauses+=' requires '+guard+' ==> \\initialized('+pointer+'+(0 .. context->serverIdLen-1));\n'
  clauses+=' requires '+guard+' && context->serverIdLen==0 ==> \\object_pointer('+pointer+');\n'
 spec=spec.replace(' terminates',clauses+' terminates')
 spec=spec.replace('serverIdOption->value[k]==context->serverId[k]','((char*)serverIdOption->value)[k]==((char*)&context->serverId[0])[k]')
 spec=spec.replace('context->serverId[0 ..','((char*)&context->serverId[0])[0 ..').replace('serverIdOption->value[0 ..','((char*)serverIdOption->value)[0 ..')
if args.lengths_only:
 assert not args.baseline;spec=spec.replace(' terminates',r' requires ((uint16_t)NTOHS(serverIdOption->length))!=context->serverIdLen || context->serverIdLen==0;'+'\n terminates')
if args.mismatch_only:
 assert not args.baseline and not args.lengths_only and not args.char_view
 spec=r'''/*@
 requires \valid_read(&context->serverIdLen);
 requires \initialized(&context->serverIdLen);
 requires \valid_read(&serverIdOption->length);
 requires \initialized(&serverIdOption->length);
 requires ((uint16_t)NTOHS(serverIdOption->length))!=context->serverIdLen;
 terminates \true;
 exits \false;
 assigns \result \from context->serverIdLen,serverIdOption->length,indirect:context,indirect:serverIdOption;
 ensures \result==FALSE;
*/'''
for file in ['dhcpv6/dhcpv6_client_misc.c','dhcpv6/dhcpv6_client_misc.h']:
 old=(r/file).read_text();s=old
 if not args.baseline:
  i=s.index('bool_t '+fn+'(');start=s.rfind('/*@',0,i);end=s.index('*/',start)+2;assert not s[end:i].strip();s=s[:start]+spec+'\n'+s[i:]
 assert v.verify.tokens(old)==v.verify.tokens(s)
 if file.endswith('.c'):s=s.replace('#include "dhcpv6/dhcpv6_client_misc.h"',f'#include "{view/"dhcpv6_client_misc.h"}"')
 (view/pathlib.Path(file).name).write_text(s)
native=shlex.split((profile/'native-command.txt').read_text());native=[x.replace(str(profile/'config'),str(config)) for x in native];native.remove('-fsyntax-only');native[1:1]=['-E','-P'];native[-1]='dhcpv6/dhcpv6_client_misc.c';old=subprocess.check_output(native,cwd=r);native[-1]=str(view/'dhcpv6_client_misc.c');new=subprocess.check_output(native,cwd=r);assert old==new
import inventory
assert any(x['name']==fn for x in inventory.definitions(new.decode()));v.write_json(w/'native.json',{'preprocessing_identical':True,'enabled_body_present':True,'sha256':hashlib.sha256(new).hexdigest()});a=list(native);a.remove('-P');a.insert(1,'-dM');macros=subprocess.check_output(a,cwd=r).decode();(w/'native-macros.txt').write_text(macros);assert '#define DHCPV6_CLIENT_SUPPORT ENABLED' in macros and '#define IPV6_SUPPORT ENABLED' in macros
entry=w/'entry.c';entry.write_text(f'''#include "{view/'dhcpv6_client_misc.c'}"
#include <__fc_builtin.h>
#include <stdint.h>
#include <stdlib.h>
void proofEvaGeneratedEntry(void) {{
 Dhcpv6ClientContext ctx;bool_t result;Dhcpv6Option *option=malloc(sizeof(Dhcpv6Option)+3);
 if(option==NULL)return;
 option->length=(uint16_t)Frama_C_interval(0,65535);ctx.serverIdLen=SIZE_MAX;
 result={fn}(&ctx,option);
 /*@ assert mismatch: result==FALSE && !\\initialized(&ctx.serverId[0]) && !\\initialized(&option->value[0]); */
 option->length=0;ctx.serverIdLen=0;result={fn}(&ctx,option);
 /*@ assert zero: result==TRUE && !\\initialized(&ctx.serverId[0]); */
 option->length=HTONS(3);ctx.serverIdLen=3;
 option->value[0]=(uint8_t)Frama_C_interval(0,255);option->value[1]=(uint8_t)Frama_C_interval(0,255);option->value[2]=(uint8_t)Frama_C_interval(0,255);
 ctx.serverId[0]=option->value[0];ctx.serverId[1]=option->value[1];ctx.serverId[2]=option->value[2];
 result={fn}(&ctx,option);
 /*@ assert equal: result==TRUE; */
 ctx.serverId[1]=(uint8_t)(option->value[1]^1);result={fn}(&ctx,option);
 /*@ assert different: result==FALSE; */
 static const Dhcpv6ClientContext readonly_context={{.serverIdLen=0}};const Dhcpv6Option readonly_option={{.length=0}};
 result={fn}((Dhcpv6ClientContext *)&readonly_context,(Dhcpv6Option *)&readonly_option);
 /*@ assert readonly_zero: result==TRUE; */
 free(option);
 /*@ assert deliberately_false: result==17; */
}}
''')
if args.lengths_only:
 s=entry.read_text();i=s.index(' option->length=HTONS(3);');j=s.index(' static const Dhcpv6ClientContext readonly_context',i);entry.write_text(s[:i]+s[j:])
if args.mismatch_only:
 entry.write_text(f'''#include "{view/'dhcpv6_client_misc.c'}"
#include <__fc_builtin.h>
#include <stdint.h>
void proofEvaGeneratedEntry(void) {{
 Dhcpv6ClientContext ctx;Dhcpv6Option option;bool_t result;
 option.length=(uint16_t)Frama_C_interval(0,65535);ctx.serverIdLen=SIZE_MAX;
 result={fn}(&ctx,&option);
 /*@ assert mismatch: result==FALSE && !\\initialized(&ctx.serverId[0]); */
 static const Dhcpv6ClientContext readonly_context={{.serverIdLen=SIZE_MAX}};
 const Dhcpv6Option readonly_option={{.length=0}};
 result={fn}((Dhcpv6ClientContext *)&readonly_context,(Dhcpv6Option *)&readonly_option);
 /*@ assert readonly_mismatch: result==FALSE; */
 /*@ assert deliberately_false: result==17; */
}}
''')
src=target/'command.txt';a=shlex.split(src.read_text());a[a.index('core/net.c')]=str(view/'dhcpv6_client_misc.c');a=[x.replace(str(profile/'config'),str(config)) if x.startswith('-cpp-extra-args=') else x for x in a];a=[x for x in a if not x.endswith('/interfaces/callee-contracts.c')];a[a.index('-then'):a.index('-then')]=['../Common/cpu_endian.c']
for flag in ['-wp-fct','-rte-initialized']:a[a.index(flag)+1]=fn
a[a.index('-wp-prover')+1]='alt-ergo,z3,cvc5';i=a.index('-wp-strategy');del a[i:i+2];a[a.index('-wp-script')+1]='init';a[a.index('-wp-report-json')+1]=str(w/'independent/report.json');a[a.index('-wp-session')+1]=str(w/'independent/session');a+=['-wp-print']
eva_src=target/'eva/netSetMacAddr/command.txt';ev=shlex.split(eva_src.read_text());ev=[str(entry) if x.endswith('/entry.c') else x.replace(str(profile/'config'),str(config)) if x.startswith('-cpp-extra-args=') else x for x in ev];ev=[x for x in ev if not x.endswith('/interfaces/callee-contracts.c') and x!='core/ethernet.c'];ev[ev.index('-main'):ev.index('-main')]=['../Common/cpu_endian.c']
for flag in ['-rte-select','-rte-initialized']:ev[ev.index(flag)+1]=fn+',swapInt16'
ev[ev.index('-report-csv')+1]=str(w/'eva/properties.csv');ev[ev.index('-save')+1]=str(w/'eva/eva.sav');i=ev.index('-eva');ev[i:i]=['-deps','-show-indirect-deps','-from-verify-assigns']
extra={src,eva_src,entry,h,pathlib.Path(__file__),run/'run-inputs.json',run/'why3.conf',profile/'config/net_config.h',profile/'native-command.txt'}|set(view.glob('*.[ch]'));before=v.inputs(extra);v.write_json(w/'inputs-before.json',before);status={}
try:
 jobs=[('eva',ev),('independent',a)]
 if not args.baseline:
  he=list(a);he[he.index('-wp-fct')+1]='swapInt16';he[he.index('-rte-initialized')+1]='swapInt16';he[he.index('-wp-report-json')+1]=str(w/'helper/report.json');he[he.index('-wp-session')+1]=str(w/'helper/session');jobs.append(('helper',he))
  c=['-no-eva']+a[a.index('-wp'):];c.remove('-wp-rte');c.remove('-wp-print');c[c.index('-wp-fct')+1]=fn+',swapInt16,proofEvaGeneratedEntry';c[c.index('-wp-report-json')+1]=str(w/'combined/report.json');c[c.index('-wp-session')+1]=str(w/'combined/session');c+=['-then','-report','-report-csv',str(w/'combined/properties.csv')];jobs.append(('combined',ev+['-then']+c))
 for mode,cmd in jobs:
  try:v.command_run(cmd,w/mode)
  except (RuntimeError,subprocess.TimeoutExpired) as e:status[mode]=str(e)
  if mode in ['eva','combined'] and (w/mode/'properties.csv').exists():
   rs=[x for x in csv.DictReader((w/mode/'properties.csv').open(),delimiter='\t') if x['function'] in [fn,'swapInt16','proofEvaGeneratedEntry']];v.write_json(w/mode/'result.json',{'checks':rs});print(mode,collections.Counter(x['status'] for x in rs),flush=True)
  if mode!='eva' and (w/mode/'report.json').exists():
   g=json.load((w/mode/'report.json').open());assert g;assert len({(x['goal'],x.get('behavior')) for x in g})==len(g);assert re.findall(r'\[wp\] (\d+) goals? scheduled',(w/mode/'command.log').read_text())==[str(len(g))];print(mode,sum(x['passed'] for x in g),len(g),flush=True)
   for x in g:
    if not x['passed']:print(x['goal'],flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);status['inputs_unchanged']=before==after;v.write_json(w/'status.json',status);assert before==after
