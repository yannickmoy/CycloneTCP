/* Checked case splits cover the complete uint8 domain, plus out-of-range branches. */
/*@ \wp::strategy HexEncodeSMT: \prover("alt-ergo", "z3", "cvc5", 3);
    \wp::strategy HexEncode:
      \tactic("Wp.range", \ingoal((x >> 4)), \select(x),
         \param("inf",0), \param("sup",255), \children(HexEncodeSMT)),
      \tactic("Wp.range", \ingoal((x & 15)), \select(x),
         \param("inf",0), \param("sup",255), \children(HexEncodeSMT)),
      Memory;
*/

/*@ \wp::proof HexEncode: upper_arithmetic, lower_arithmetic; */
