/* Built-in checked finite case split on the proved shift bound; no new axioms. */
/*@ \wp::strategy TcpScaleSMT: \prover("alt-ergo", "z3", "cvc5", 3);
    \wp::strategy TcpScale:
      \tactic("Wp.range", \incontext((x >> n)), \select(n),
         \param("inf",0), \param("sup",16), \children(TcpScaleSMT)),
      Memory;
*/
