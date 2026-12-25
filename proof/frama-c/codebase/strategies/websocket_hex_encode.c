/* Checked case splits cover the complete uint8 domain, plus out-of-range branches. */
/*@ \wp::strategy WebSocketHexEncodeSMT: \prover("alt-ergo", "z3", "cvc5", 3);
    \wp::strategy WebSocketHexEncode:
      \tactic("Wp.range", \ingoal((x >> 4)), \select(x),
         \param("inf",0), \param("sup",255), \children(WebSocketHexEncodeSMT)),
      \tactic("Wp.range", \ingoal((x & 15)), \select(x),
         \param("inf",0), \param("sup",255), \children(WebSocketHexEncodeSMT)),
      Memory;
*/

/*@ \wp::proof WebSocketHexEncode: upper_arithmetic, lower_arithmetic; */
