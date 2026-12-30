"""Source-bound direct loop-scope declaration check; nested scopes remain unchanged."""
import re
DECL=re.compile(r'(?:^|[;{}])\s*(?!goto\b|return\b|else\b)(?:[A-Za-z_]\w*\s+)+(?:\*+\s*)?[A-Za-z_]\w*\s*(?=[=;,\[])')
def check(raw_body,tokens,loop_pattern=r'while\s*\(i < context->numServices\)\s*\{',increment='i ++;'):
 loop=re.search(loop_pattern,raw_body);assert loop
 assert raw_body.count(increment)==1
 segment=raw_body[loop.end():raw_body.rfind(increment)]
 depth=0;masked=list(segment);nested=[]
 for token in tokens.finditer(segment):
  word=token[0]
  if word=='{':
   if depth==0:nested.append(token.start())
   depth+=1
  if depth>0 or word.startswith(('"',"'",'/*','//')):
   for pos in range(token.start(),token.end()):
    if masked[pos]!='\n':masked[pos]=' '
  if word=='}':
   depth-=1;assert depth>=0
 assert depth == 0,depth
 top=''.join(masked)
 assert not re.search(r'\b(?:typedef|typeof|__typeof__|__auto_type|_Atomic)\b',top)
 declaration=DECL.search(top);assert declaration is None,('Unsupported direct loop declaration',declaration[0]if declaration else None)
 return {'nested_scope_entries':nested,'direct_scope_declarations':False,'scope':'Added surrounding compound only; existing nested declarations/scopes are unchanged by exact remaining-token comparison. Not a general C parser.'}
