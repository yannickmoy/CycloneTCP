"""Independent WP with the pinned installed strlen C model body and checked loop invariants, not a native-libc proof."""
import argparse,pathlib,json,sys,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v;import inventory
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--candidate',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();parent=args.candidate.resolve();d=args.out.resolve();d.mkdir();view=d/'view';cmd=json.loads((parent/'independent/command.json').read_text());original=r/'proof/frama-c/models/string-no-non-escaping/string.h';installed=pathlib.Path('/opt/frama-c/share/frama-c/share/libc/string.c')
for src in (parent/'view').rglob('*.[ch]'):
 dst=view/src.relative_to(parent/'view');dst.parent.mkdir(parents=True,exist_ok=True);dst.write_text(src.read_text().replace(str(parent/'view'),str(view)))
header=view/'string.h';s=original.read_text();i=s.index('extern size_t strlen (');a=s.rfind('/*@',0,i);z=s.index('*/',a)+2;assert not s[z:i].strip();s=s[:a]+s[i:];assert v.verify.tokens(original.read_text())==v.verify.tokens(s);header.write_text(s);(view/'__fc_string_axiomatic.h').write_bytes(original.with_name('__fc_string_axiomatic.h').read_bytes())
s=installed.read_text();f=next(x for x in inventory.definitions(s) if x['name']=='strlen');body=s[f['body_start']:f['end']];oldbody=body;mark='  for (i = 0; s[i] != 0; i++);';assert body.count(mark)==1
body=body.replace(mark,r'''  /*@
    loop invariant 0<=i<=strlen(s);
    loop invariant \initialized(&i) && \initialized(&s);
    loop assigns i;
    loop variant strlen(s)-i;
  */
'''+mark);assert v.verify.tokens(body)==v.verify.tokens(oldbody);model=view/'strlen-body.c';model.write_text('#include "'+str(header)+'"\nsize_t strlen(const char *s)\n{'+body+'\n')
cmd=[x.replace(str(parent/'view'),str(view)).replace(str(original),str(header)) for x in cmd];cmd[cmd.index('-inline-calls')+1]+=',strlen';cmd.insert(cmd.index('-then'),str(model));cmd[cmd.index('-wp-prover')+1]='tip,alt-ergo,z3,cvc5';cmd[cmd.index('-wp-report-json')+1]=str(d/'report.json');cmd[cmd.index('-wp-session')+1]=str(d/'session');cmd+=['-wp-strategy','CoreShift'];extra={pathlib.Path(k) for k in json.loads((parent/'inputs-before.json').read_text())}|{installed,original,original.with_name('__fc_string_axiomatic.h'),pathlib.Path(__file__),parent/'independent/command.json'}|set(view.rglob('*.[ch]'));before=v.inputs(extra);v.write_json(d/'inputs-before.json',before)
try:
 v.command_run(cmd,d,timeout=240);g=json.loads((d/'report.json').read_text());assert g and len({(x['goal'],x.get('behavior')) for x in g})==len(g);assert re.findall(r'\[wp\] (\d+) goals? scheduled',(d/'command.log').read_text())==[str(len(g))];print(sum(x['passed'] for x in g),len(g),flush=True)
 for x in g:
  if not x['passed']:print(x['goal'],flush=True)
finally:
 after=v.inputs(extra);v.write_json(d/'inputs-after.json',after);assert before==after
