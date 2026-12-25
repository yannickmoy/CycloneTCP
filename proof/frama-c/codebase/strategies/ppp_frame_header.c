/*@ \wp::strategy PppByteSMT: \prover("alt-ergo","z3","cvc5",1);
 \wp::strategy PppByteRange:
   \tactic("Wp.range", \ingoal((x << 8)), \select(x), \param("inf",0), \param("sup",255), \children(PppByteSMT)), PppByteSMT;
 \wp::proof PppByteRange: ppp_shift;
*/
