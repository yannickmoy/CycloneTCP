from pathlib import Path
import sys,argparse,json,re
sys.dont_write_bytecode=True
R=Path.cwd();sys.path.insert(0,str(R/'proof/frama-c/specs/tools'));import import_contracts as ic
p=argparse.ArgumentParser();p.add_argument('--phase',required=True,type=Path);p.add_argument('--out',required=True,type=Path);z=p.parse_args();O=z.phase.resolve();out=z.out.resolve();out.mkdir();names={'tftpClientSendDataPacket','tftpClientSendAckPacket','socketSendTo','swapInt16','osAcquireMutex','osReleaseMutex','osGetSystemTime'};selected=[e for e in ic.extract((O/'resolved.c').read_text())if e['function']in names];actual=[e for e in ic.extract((O/'imported-parsed.c').read_text())if e['function']in names];assert len(selected)==len(actual)==7
# Literal normalized interface equality, apart from whitespace outside literals.
compact=lambda text:''.join(t[0] for t in ic.TOKENS.finditer(text) if not t[0].isspace())
before_text=(O/'resolved.c').read_text();after_text=(O/'imported-parsed.c').read_text()
# Only sizeof aliases witnessed by identical typedefs AND complete definitions
# in both effective parse outputs may be normalized for comparison.
typedef_a=dict((alias,tag) for tag,alias in re.findall(r'typedef struct (\w+) (\w+);',before_text))
typedef_b=dict((alias,tag) for tag,alias in re.findall(r'typedef struct (\w+) (\w+);',after_text))
alias_audit={}
def definition(text,tag):
 match=re.search(r'struct '+re.escape(tag)+r'\s*\{',text);assert match,tag
 start=text.index('{',match.start());level=1;end=start+1
 while level:level+=(text[end]=='{')-(text[end]=='}');end+=1
 return text[match.start():end]
# Importer expands the scalar typedef in casts. Compare only after both
# actual parsed translation units independently witness the exact same typedef.
scalar_cast_audit={};pointer_cast_audit={}
def scalar_casts(text):
 for alias,underlying in [('size_t','unsigned long'),('uint16_t','unsigned short')]:
  if re.search(r'\(\s*'+alias+r'\s*\)',text):
   witness='typedef '+underlying+' '+alias+';'
   assert re.search(r'(?m)^'+re.escape(witness)+'$',before_text) and re.search(r'(?m)^'+re.escape(witness)+'$',after_text)
   scalar_cast_audit[alias]={'before':witness,'after':witness,'scope':'Cast type spelling only; same measured frontend type, no width/equality assumption or source rewrite.'}
   text=re.sub(r'\(\s*'+alias+r'\s*\)','('+underlying+')',text)
 return text
def expand(text):
 text=scalar_casts(text)
 def witness(alias):
  tag=typedef_a[alias];assert typedef_b.get(alias)==tag,(alias,'typedef differs')
  left=definition(before_text,tag);right=definition(after_text,tag);assert compact(left)==compact(right),(alias,'definition differs')
  alias_audit[alias]={'tag':tag,'before_definition':left,'after_definition':right,'equal':True,'scope':'sizeof/pointer-cast typedef spelling only; no source or clause rewrite'}
  return tag
 def replace(match):
  alias=match[1]
  return 'sizeof(struct '+witness(alias)+')' if alias in typedef_a else match[0]
 text=re.sub(r'sizeof\(\s*(\w+)\s*\)',replace,text)
 def pointer(match):
  alias=match[1]
  if alias not in typedef_a:return match[0]
  tag=witness(alias);pointer_cast_audit[alias]={'tag':tag,'scope':'Equivalent pointer cast through identical typedef/struct definition'}
  return '(struct '+tag+' *)'
 text=re.sub(r'\(\s*(\w+)\s*\*\s*\)',pointer,text)
 # The importer drops grouping around this exact address operand. No arithmetic
 # parentheses or string contents are normalized. Both spell the same lvalue.
 text=re.sub(r'\(\s*&\s*\(\s*(\\old\(context\)->outPacket\[0\])\s*\)\s*\)',r'(&\1)',text)
 return text
comparisons=[]
for e in selected:
 a=next(x for x in actual if x['function']==e['function']);raw_same=compact(e['body'])==compact(a['body']);same=compact(expand(e['body']))==compact(expand(a['body']));comparisons.append({'function':e['function'],'before':e['body'],'after':a['body'],'normalized_interface_equal':same,'literal_normalized_interface_equal':raw_same});assert same,e['function']
(out/'comparison.json').write_text(json.dumps({'comparisons':comparisons,'typedefs':alias_audit,'scalar_casts':scalar_cast_audit,'pointer_casts':pointer_cast_audit,'qualification':'Read-only comparison of both existing parse outputs; not a new proof or retroactive success of import-01.'},indent=2)+'\n')
print('all7 equivalent under witnessed spelling rules')
