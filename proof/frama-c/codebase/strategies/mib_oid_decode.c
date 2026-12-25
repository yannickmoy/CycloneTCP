/*@ \wp::strategy DecodeByteSMT: \prover("alt-ergo","z3","cvc5",1);
 \wp::strategy DecodeByteRange:
   \tactic("Wp.range", \ingoal((x <= 127)), \select(x), \param("inf",0), \param("sup",255), \children(DecodeByteSMT)), DecodeByteSMT;
 \wp::proof DecodeByteRange: continuation_bit;
*/
