"""Bind a diagnostic line to a complete actual function span, ignoring comments/literals."""
import re

def function_span(text,name):
 pattern=r'/\*[\s\S]*?\*/|//[^\n]*|"(?:\\.|[^"\\])*"|\'(?:\\.|[^\'\\])*\''
 masked=re.sub(pattern,lambda m:''.join('\n'if x=='\n'else' 'for x in m[0]),text)
 # Mask balanced GCC attributes without shifting source positions.
 chars=list(masked)
 for a in list(re.finditer(r'__attribute__\s*\(',masked)):
  start=masked.index('(',a.start());depth=1;end=start+1
  while depth and end<len(masked):
   depth+=(masked[end]=='(')-(masked[end]==')');end+=1
  for k in range(a.start(),end):
   if chars[k]!='\n':chars[k]=' '
 masked=''.join(chars)
 m=re.search(r'(?m)^[ \t]*(?:[A-Za-z_]\w*[ \t]+)+\*?[ \t]*'+re.escape(name)+r'\s*\([^;]*?\)\s*\{',masked)
 assert m,name
 start=masked.index('{',m.start());n=1;end=start+1
 while n:
  n+=(masked[end]=='{')-(masked[end]=='}');end+=1
 return [text[:m.start()].count('\n')+1,text[:end].count('\n')+1]

