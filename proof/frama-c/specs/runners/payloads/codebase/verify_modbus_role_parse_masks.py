"""Role parsing with a modular ASN.1 descriptor contract; low-number short-length form and short inputs."""
import argparse,pathlib,json,sys,shlex,re,subprocess,csv,collections
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v;import inventory
import asn1_read_tag_contract as asn1_contract
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);p.add_argument('--short',action='store_true');p.add_argument('--wp-timeout',type=int,default=5);p.add_argument('--wall-timeout',type=int,default=180);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();view=w/'view';(view/'modbus').mkdir(parents=True);fn='modbusServerParseRoleOid';source='modbus/modbus_server_security.c';profile=run/'modbus__modbus_server_security.c';template=fn;target=profile/fn;helpers=['asn1ReadTag','asn1CheckTag'];inline_helpers=['asn1CheckTag'];asn=r.parent/'CycloneCRYPTO/encoding/asn1.c'
copy='length>=2 && (data[0]&32)==0 && (data[0]&192)==0 && (data[0]&31)==12 && data[1]<=length-2 && data[1]<=MODBUS_SERVER_MAX_ROLE_LEN'
result='(length<2?ERROR_INVALID_TAG:data[1]>length-2?ERROR_INVALID_TAG:(data[0]&32)!=0?ERROR_WRONG_ENCODING:(data[0]&192)!=0?ERROR_INVALID_CLASS:(data[0]&31)!=12?ERROR_INVALID_TYPE:NO_ERROR)'
spec=r"""/*@
 requires data==\null || \object_pointer(data);
 requires length>0 ==> \valid_read(data+(0 .. length-1)) && \initialized(data+(0 .. length-1));
 requires length>=2 ==> (data[0]&31)<31 && (data[1]&128)==0;
"""
spec+=' requires ('+copy+r') ==> \valid(connection->role+(0 .. data[1])) && \separated(connection->role+(0 .. data[1]),data+(0 .. length-1));'+'\n'
spec+=r' terminates \true; exits \false;'+'\n'+r' assigns \result \from indirect:data,indirect:length,indirect:data[0 .. length-1];'+'\n ensures \\result=='+result+';\n behavior unchanged:\n assumes !('+copy+');\n'+r' assigns \nothing;'+'\n behavior copied:\n assumes '+copy+';\n'+r' assigns connection->role[0 .. data[1]] \from data[2 .. data[1]+1],indirect:connection,indirect:data,indirect:length,indirect:data[0 .. 1];'+'\n'+r' ensures connection->role[\old(data[1])]==0;'+'\n'+r' ensures \initialized(connection->role+(0 .. \old(data[1])));'+'\n'+r' ensures memcmp{Post,Pre}((char *)connection->role, (char *)(data + 2), \old(data[1])) == 0;'+'\n complete behaviors; disjoint behaviors;\n*/\n'
if args.short:spec='/*@\n requires length<=1;\n requires data==\\null || \\object_pointer(data);\n requires length>0 ==> \\valid_read(data) && \\initialized(data);\n terminates \\true; exits \\false;\n assigns \\result \\from indirect:length,indirect:data,indirect:data[0 .. length-1];\n ensures \\result==ERROR_INVALID_TAG;\n*/\n'
if not args.short:
 line=r' assigns \result \from indirect:data,indirect:length,indirect:data[0 .. length-1];'+'\n'
 spec=spec.replace(line,'').replace(r' assigns \nothing;',line.rstrip()).replace(r' assigns connection->role',line+r' assigns connection->role')
for rel in [source,source[:-1]+'h']:
 old=(r/rel).read_text();i=old.index('error_t '+fn+'(');aa=old.rfind('/*@',0,i);z=old.index('*/',aa)+2;s=old[:aa]+spec+old[i:] if not old[z:i].strip() else old[:i]+spec+old[i:]
 if rel == source:
  f=next(x for x in inventory.definitions(s) if x['name']==fn)
  body=s[f['start']:f['end']]
  call='      osMemcpy(connection->role, tag.value, tag.length);'
  assert body.count(call)==1
  body=body.replace(call,'      /*@ assert role_payload_pointer: tag.value == data + 2; */\n      /*@ assert role_payload_length: tag.length == data[1]; */\n'+call)
  body=body.replace(call,call+'\n'+r'      /*@ assert role_copy_contents: memcmp{Here,Here}((char *)connection->role, (char *)tag.value, tag.length) == 0; */')
  s=s[:f['start']]+body+s[f['end']:]
 assert v.verify.tokens(old)==v.verify.tokens(s);s=s.replace('#include "modbus/modbus_server_security.h"','#include "'+str(view/'modbus/modbus_server_security.h')+'"');(view/rel).write_text(s)
asn1_header=view/'encoding/asn1.h';asn1_contract.write_header(asn.with_suffix('.h'),asn1_header)
profileh=view/'profile.h';profileh.write_text('#include "'+str(asn1_header)+'"\n'+'#include "core/net.h"\n#include "modbus/modbus_server.h"\n#include "'+str(view/'modbus/modbus_server_security.h')+'"\n#if MODBUS_SERVER_TLS_SUPPORT != ENABLED || MODBUS_SERVER_MAX_ROLE_LEN != 32\n#error Recorded TLS enabled role capacity 32 profile required\n#endif\n')
s=asn.read_text();parts=[]
for name in helpers:
 f=next(x for x in inventory.definitions(s) if x['name']==name);body=s[f['start']:f['end']]
 if name=='asn1ReadTag':
  body=asn1_contract.annotate(body)
 parts.append(body)
helper=view/'helpers.c';helper.write_text('#include "'+str(profileh)+'"\n#include "encoding/asn1.h"\n'+'\n'.join(parts)+'\n');unit=w/'unit.c';unit.write_text('#include "'+str(helper)+'"\n#include "'+str(view/source)+'"\n')
an=shlex.split((profile/'native-command.txt').read_text());an.remove('-fsyntax-only');an[1:1]=['-E','-P'];old=subprocess.check_output(an);an[-1]=str(view/source);new=subprocess.check_output(an);assert old==new;an[-1]=str(unit);joined=subprocess.check_output(an,text=True);audit=[]
for name in helpers+[fn]:
 an[-1]=str(asn) if name in helpers else source;separate=subprocess.check_output(an,text=True);f1=next(x for x in inventory.definitions(joined) if x['name']==name);f2=next(x for x in inventory.definitions(separate) if x['name']==name);assert v.verify.tokens(joined[f1['start']:f1['end']])==v.verify.tokens(separate[f2['start']:f2['end']]);audit.append(name)
v.write_json(w/'source-audit.json',{'native_amalgamation_body_identity':audit,'tls_enabled':True,'role_capacity':32})
def ass(tag,terms):return ''.join('/*@ assert '+tag+'_'+str(i)+': '+term+'; */\n' for i,term in enumerate(terms))
body='{error_t e='+fn+'(NULL,NULL,0);'+ass('empty',['e==ERROR_INVALID_TAG'])+'}\n'
body+='{uint8_t data[1];data[0]=(uint8_t)Frama_C_unsigned_int_interval(0,255);error_t e='+fn+'(NULL,data,1);'+ass('short',['e==ERROR_INVALID_TAG'])+'}\n'
if not args.short:
 for typ,ln,size,error in [(12,0,2,'NO_ERROR'),(12,1,3,'NO_ERROR'),(12,32,34,'NO_ERROR'),(12,33,35,'NO_ERROR'),(12,127,129,'NO_ERROR'),(12,127,2,'ERROR_INVALID_TAG'),(44,0,2,'ERROR_WRONG_ENCODING'),(76,0,2,'ERROR_INVALID_CLASS'),(13,0,2,'ERROR_INVALID_TYPE')]:
  name='case_'+str(typ)+'_'+str(ln)+'_'+str(size);body+='{ModbusClientConnection c;uint8_t data['+str(size)+']={0};data[0]='+str(typ)+';data[1]='+str(ln)+';'
  if size>2:
   for i in range(2,size):body+='data['+str(i)+']=(uint8_t)Frama_C_unsigned_int_interval(0,255);'
  body+='error_t e='+fn+'('+('&c' if typ==12 and ln<=32 else 'NULL')+',data,sizeof data);'+ass(name,['e=='+error]+([r'\initialized(c.role+(0 .. '+str(ln)+'))','c.role['+str(ln)+']==0'] if typ==12 and ln<=32 else [])+[r'!\initialized(&c.state)'])+'}\n'
body+=r'/*@ assert deliberately_false: \false; */'+'\n';entry=w/'entry.c';entry.write_text('#include "'+str(unit)+'"\n#include <__fc_builtin.h>\nvoid proofEvaGeneratedEntry(void){\n'+body+'}\n')
wp_src=target/'command.txt';a=shlex.split(wp_src.read_text());a[a.index(source)]=str(unit);a=[x for x in a if not x.endswith('/interfaces/callee-contracts.c') and x!='-wp-split'];a[a.index('-wp-prover')+1]='alt-ergo,z3,cvc5';i=a.index('-wp-strategy');del a[i:i+2];a[a.index('-wp-script')+1]='init';a[a.index('-wp-report-json')+1]=str(w/'independent/report.json');a[a.index('-wp-session')+1]=str(w/'independent/session')
if '-wp-no-pruning' in a:a[a.index('-wp-no-pruning')]='-wp-pruning'
a[a.index('-wp-no-init-const')]='-wp-init-const';a[a.index('-wp-fct')+1]=fn;a[a.index('-rte-initialized')+1]=fn
if '-wp-model' in a:i=a.index('-wp-model');del a[i:i+2]
a[a.index('-wp-timeout')+1]=str(args.wp_timeout)
a+=['-wp-no-filter-init','-wp-print','-wp-model','Bytes']
eva_src=target/('eva/'+template+'/command.txt');ev=shlex.split(eva_src.read_text());ev=[str(entry) if x.endswith('/entry.c') else x for x in ev];ev=[x for x in ev if not x.endswith('/interfaces/callee-contracts.c')];ev[ev.index('-rte-select')+1]=fn;ev[ev.index('-rte-initialized')+1]=fn;ev[ev.index('-report-csv')+1]=str(w/'eva/properties.csv');ev[ev.index('-save')+1]=str(w/'eva/eva.sav');i=ev.index('-eva');ev[i:i]=['-eva-split-return-function','asn1ReadTag:0','-deps','-show-indirect-deps','-from-verify-assigns']
if inline_helpers:
 a[a.index('-then'):a.index('-then')]=['-inline-calls',','.join(inline_helpers),'-generated-spec-mode','safe'];ev[ev.index('-main'):ev.index('-main')]=['-inline-calls',','.join(inline_helpers),'-generated-spec-mode','safe']
a=[x+' -include '+str(profileh) if x.startswith('-cpp-extra-args=') else x for x in a];ev=[x+' -include '+str(profileh) if x.startswith('-cpp-extra-args=') else x for x in ev]
extra={pathlib.Path(asn1_contract.__file__),b/'asn1-read-tag.acsl',unit,wp_src,eva_src,entry,pathlib.Path(__file__),run/'run-inputs.json',run/'why3.conf',profile/'config/net_config.h',profile/'native-command.txt'}|set(view.rglob('*.[ch]'))|set(pathlib.Path('/opt/frama-c/share/frama-c/share/libc').rglob('*.h'));before=v.inputs(extra);v.write_json(w/'inputs-before.json',before);status={}
try:
 c=['-no-eva','-lib-entry','-wp-why3-config',str(run/'why3.conf')]+a[a.index('-wp'):];c.remove('-wp-rte');c.remove('-wp-print');c[c.index('-wp-fct')+1]=fn+',proofEvaGeneratedEntry';c[c.index('-wp-report-json')+1]=str(w/'combined/report.json');c[c.index('-wp-session')+1]=str(w/'combined/session');c+=['-then','-report','-report-csv',str(w/'combined/properties.csv')]
 for mode,cmd in [('eva',ev),('independent',a),('combined',ev+['-then']+c)]:
  try:v.command_run(cmd,w/mode,timeout=args.wall_timeout)
  except (RuntimeError,subprocess.TimeoutExpired) as e:status[mode]=str(e)
  if (w/mode/'properties.csv').exists():
   rows=[x for x in csv.DictReader((w/mode/'properties.csv').open(),delimiter='\t') if x['function'] in [fn,'proofEvaGeneratedEntry']];v.write_json(w/mode/'properties.json',rows);print(mode,collections.Counter(x['status'] for x in rows),flush=True)
  if (w/mode/'report.json').exists():
   g=json.load((w/mode/'report.json').open());assert g;assert len({(x['goal'],x.get('behavior')) for x in g})==len(g);assert re.findall(r'\[wp\] (\d+) goals? scheduled',(w/mode/'command.log').read_text())==[str(len(g))];print(mode,sum(x['passed'] for x in g),len(g),flush=True)
   for x in g:
    if not x['passed']:print(x['goal'],flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);status['inputs_unchanged']=before==after;v.write_json(w/'status.json',status);assert before==after
