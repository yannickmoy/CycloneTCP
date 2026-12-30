"""Regenerate every native target/helper definition from the selected checkout.
Historical unit templates supply include/global layout and explicit entry hooks
only; no historical function body is used as an implementation provider.
"""
from pathlib import Path
import argparse, json, hashlib, re, shutil
from source_span import function_span
HERE=Path(__file__).resolve().parent
LEX=re.compile(r'"(?:\\.|[^"\\])*"|\'(?:\\.|[^\'\\])*\'|/\*.*?\*/|//[^\n]*|\s+|.',re.S)
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def tokens(s):return ''.join(m[0] for m in LEX.finditer(s) if not m[0].isspace() and not m[0].startswith(('/*','//')))
def masked(s):return re.sub(r'/\*.*?\*/|//[^\n]*|"(?:\\.|[^"\\])*"|\'(?:\\.|[^\'\\])*\'',lambda m:''.join('\n' if c=='\n' else ' ' for c in m[0]),s,flags=re.S)
def spans(s):
 mask=masked(s);chars=list(mask)
 for match in re.finditer(r'__attribute__\s*\(',mask):
  a=mask.index('(',match.start());depth=1;b=a+1
  while depth and b<len(mask):depth+=(mask[b]=='(')-(mask[b]==')');b+=1
  for i in range(match.start(),b):
   if chars[i]!='\n':chars[i]=' '
 mask=''.join(chars)
 matches=re.finditer(r'(?m)^[ \t]*[A-Za-z_][\w \t*]*?\b([A-Za-z_]\w*)\s*\([^;{}]*?\)\s*\{',mask)
 names=[]
 for match in matches:
  if mask[:match.start()].count('{')!=mask[:match.start()].count('}'):continue
  if match[1] not in ('if','for','while','switch','__attribute__'):names.append(match[1])
 result=[];ls=s.splitlines(keepends=True)
 for name in dict.fromkeys(names):
  lo,hi=function_span(s,name);a=sum(map(len,ls[:lo-1]));b=sum(map(len,ls[:hi]));result.append((a,b,name))
 return result
HOOKS={
 ('messages','dhcpv6ClientParseAdvertise'):'   proofObserveAdvertise(context, message, length);\n',
 ('messages','dhcpv6ClientParseReply'):'   proofObserveReply(context, message, length);\n',
 ('ia','dhcpv6ClientParseIaNaOption'):'   proofObserveNa(option);\n',
 ('ia','dhcpv6ClientParseIaAddrOption'):'   proofObserveAddr(option);\n',
}
def main():
 p=argparse.ArgumentParser();p.add_argument('--root',type=Path,required=True);p.add_argument('--out',type=Path,required=True);z=p.parse_args();root=z.root.resolve();out=z.out.resolve()
 assert not out.exists();assert HERE not in out.parents;out.mkdir(parents=True)
 expected=json.loads((HERE/'expected-source-hashes.json').read_text())['after']
 for rel,h in expected.items():assert sha(root/rel)==h,('Combined current-main hash differs',rel)
 sources=[*root.glob('core/*.c'),*root.glob('ipv4/*.c'),*root.glob('ipv6/*.c'),*root.glob('dhcpv6/*.c'),root.parent/'Common/os_port_none.c',root.parent/'Common/cpu_endian.c']
 texts={p:p.read_text() for p in sources};index={}
 for source,text in texts.items():
  for a,b,name in spans(text):index.setdefault(name,[]).append((source,a,b))
 audit=[]
 for group in ('relay','ia','messages','duid','status'):
  src=HERE/'fixtures'/group;dst=out/group;dst.mkdir()
  for f in src.iterdir():
   name=f.name
   if name=='net_config.h.in':
    text=f.read_text();text=re.sub(r'^#include [^\n]+', '#include "'+str(root/'proof/frama-c/codebase/config/net_config.h')+'"',text,count=1)
    (dst/'net_config.h').write_text(text);continue
   if not name.endswith('.c.in'):shutil.copyfile(f,dst/name);continue
   text=f.read_text();original=text
   for a,b,fn in sorted(spans(text),reverse=True):
    found=index.get(fn,[]);assert len(found)==1,(fn,found)
    source,start,end=found[0];body=texts[source][start:end];hook=HOOKS.get((group,fn),'')
    if hook:
     brace=body.index('{');body=body[:brace+1]+'\n'+hook+body[brace+1:]
    plain=body.replace('\n'+hook,'',1) if hook else body
    assert tokens(plain)==tokens(texts[source][start:end]),fn
    audit.append({'group':group,'unit':name[:-3],'function':fn,'source':str(source),'source_sha256':sha(source),'source_start':start,'source_end':end,'definition_sha256':hashlib.sha256(texts[source][start:end].encode()).hexdigest(),'entry_hook':hook,'body_tokens_match_after_hook_removal':True,'historical_body_tokens_changed':tokens(text[a:b])!=tokens(body)})
    text=text[:a]+body+text[b:]
   (dst/name[:-3]).write_text(text)
  if group=='duid':
   for mode,tail in [('ethernet','\n#undef ETH_SUPPORT\n#define ETH_SUPPORT ENABLED\n'),('nonethernet','\n#undef ETH_SUPPORT\n#define ETH_SUPPORT DISABLED\n'),('nonethernet-vlan-off','\n#undef ETH_SUPPORT\n#define ETH_SUPPORT DISABLED\n#undef ETH_VLAN_SUPPORT\n#define ETH_VLAN_SUPPORT DISABLED\n')]:
    d=dst/mode;d.mkdir();(d/'net_config.h').write_text('#include "'+str(dst/'net_config.h')+'"'+tail)
 # Joint two-level witness: real IA_NA itself contains a skipped unknown option.
 f=out/'messages/witness.c';text=f.read_text();old='putIa(p+140,0x20,1,2,5,4);length=184;'
 new='half(p+140,3);half(p+142,140);word(p+144,7);word(p+148,1);word(p+152,2);half(p+156,65000);half(p+158,96);half(p+184,5);half(p+186,24);p[188]=0x30;word(p+204,6);word(p+208,7);half(p+256,5);half(p+258,24);p[260]=0x20;word(p+276,4);word(p+280,5);length=284;'
 assert text.count(old)==1;(out/'messages/joint-witness.c').write_text(text.replace(old,new))
 (out/'materialization.json').write_text(json.dumps({'root':str(root),'expected_after':expected,'definitions':audit,'source_files':{str(p):sha(p) for p in {Path(e['source']) for e in audit}},'inputs':{str(p):sha(p) for p in HERE.rglob('*') if p.is_file()},'qualification':'Every function freshly extracted; only recorded entry observers added. Historical global/include layout retained. Native finite evidence only; abort backends supply no success.'},indent=2)+'\n')
 print(json.dumps({'definitions':len(audit),'functions':len(set(x['function'] for x in audit)),'out':str(out)}))
if __name__=='__main__':main()
