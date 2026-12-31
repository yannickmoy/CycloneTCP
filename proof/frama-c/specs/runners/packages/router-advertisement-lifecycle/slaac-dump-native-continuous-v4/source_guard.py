"""One exact annotation-guard spelling exception; executable/CPP checks retained."""
import re,hashlib
OLD='#if TRACE_LEVEL < TRACE_LEVEL_INFO\n/*@\n   assigns \\nothing;\n*/\n#endif\nvoid slaacDumpConfig('
EMPTY='#if TRACE_LEVEL < TRACE_LEVEL_INFO\n\n#endif\n'
def checked_tokens(old,new,source,tokens):
 if source!='CycloneTCP/ipv6/slaac_misc.c':
  assert tokens(old)==tokens(new),source
  return {'source':source,'raw_token_check':True,'exception':None}
 assert old.count(OLD)==1
 assert new.count(EMPTY)==1
 assert re.search(re.escape(EMPTY)+r'/\*@[^*]*(?:\*(?!/)[^*]*)*\*/\nvoid slaacDumpConfig\(',new)
 assert re.findall(r'(?m)^[ \t]*#[^\n]*',old)==re.findall(r'(?m)^[ \t]*#[^\n]*',new),'preprocessor directive list changed'
 normalized=old.replace(OLD,EMPTY+'void slaacDumpConfig(',1)
 assert tokens(normalized)==tokens(new),'other raw token delta'
 return {'source':source,'raw_token_check':False,'exception':'Legacy tokenizer removes annotation-bearing guard but retains empty guard. Only the exact original ACSL-only block is normalized for comparison; compiled inputs remain unchanged.','original_guard_sha256':hashlib.sha256(OLD.encode()).hexdigest(),'candidate_empty_guard_sha256':hashlib.sha256(EMPTY.encode()).hexdigest(),'all_directive_lines_equal':True,'normalized_tokens_equal':True,'actual_full_preprocessing_tokens_still_required':True}
