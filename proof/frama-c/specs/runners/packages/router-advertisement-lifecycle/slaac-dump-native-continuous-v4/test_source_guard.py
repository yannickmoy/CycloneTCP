"""Source-comparison controls; no compiled program or proof invocation."""
import unittest,sys
from pathlib import Path
from source_guard import checked_tokens
root=Path.cwd();sys.path.insert(0,str(root/'proof/frama-c'));import verify
original=(root/'ipv6/slaac_misc.c').read_text();candidate=(Path(sys.argv.pop(1))/'project/CycloneTCP/ipv6/slaac_misc.c').read_text()
class Guard(unittest.TestCase):
 def test_actual_exact_guard(self):self.assertTrue(checked_tokens(original,candidate,'CycloneTCP/ipv6/slaac_misc.c',verify.tokens)['normalized_tokens_equal'])
 def test_reject_changed_directive(self):
  with self.assertRaises(AssertionError):checked_tokens(original,candidate.replace('#if (SLAAC_TRACE_LEVEL >= TRACE_LEVEL_INFO)','#if (SLAAC_TRACE_LEVEL >= TRACE_LEVEL_DEBUG)'),'CycloneTCP/ipv6/slaac_misc.c',verify.tokens)
 def test_reject_body_token(self):
  with self.assertRaises(AssertionError):checked_tokens(original,candidate.replace('ipv6Context = &context->interface->ipv6Context;','ipv6Context = NULL;'),'CycloneTCP/ipv6/slaac_misc.c',verify.tokens)
 def test_other_file_has_no_exception(self):
  with self.assertRaises(AssertionError):checked_tokens(original,candidate,'unrelated.c',verify.tokens)
if __name__=='__main__':unittest.main()
