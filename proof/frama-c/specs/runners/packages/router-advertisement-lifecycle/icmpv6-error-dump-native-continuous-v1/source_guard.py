"""Exact annotation-only DEBUG guard normalization for the legacy tokenizer."""
import re,hashlib
def checked_tokens(old,new,source,tokens):
 if old==new:
  return {'source':source,'raw_token_check':True,'exception':None,'exact_bytes_equal':True}
 if source!='CycloneTCP/ipv6/icmpv6.c':
  assert tokens(old)==tokens(new),source
  return {'source':source,'raw_token_check':True,'exception':None}
 normalized=old;guards=[]
 for name in ['icmpv6DumpDestUnreachableMessage','icmpv6DumpPacketTooBigMessage']:
  before='#if TRACE_LEVEL < TRACE_LEVEL_DEBUG\n/*@\n   assigns \\nothing;\n*/\n#endif\nvoid '+name+'('
  empty='#if TRACE_LEVEL < TRACE_LEVEL_DEBUG\n\n#endif\n'
  assert normalized.count(before)==1,name
  assert re.search(re.escape(empty)+r'/\*@[^*]*(?:\*(?!/)[^*]*)*\*/\nvoid '+name+r'\(',new),name
  normalized=normalized.replace(before,empty+'void '+name+'(',1)
  guards.append({'function':name,'original_guard_sha256':hashlib.sha256(before.encode()).hexdigest()})
 assert re.findall(r'(?m)^[ \t]*#[^\n]*',old)==re.findall(r'(?m)^[ \t]*#[^\n]*',new)
 assert tokens(normalized)==tokens(new),'other raw token delta'
 return {'source':source,'raw_token_check':False,'exception':'Legacy tokenizer omits annotation-bearing guards; only exact two original ACSL guards normalized. Actual compiled inputs unchanged.','guards':guards,'all_directive_lines_equal':True,'normalized_tokens_equal':True,'actual_full_preprocessing_tokens_still_required':True}
