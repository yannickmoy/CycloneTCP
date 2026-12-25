/* Self-contained strategies: this unit is parsed before the shared strategy units. */
/*@ \wp::strategy NbnsParserSMT: \prover("alt-ergo", "z3", "cvc5", 3);
    \wp::strategy NbnsParserShift:
      \tactic("Wp.shift", \ingoal(x: (_ << _)), \select(x), \children(NbnsParserSMT)), NbnsParserSMT;
*/
/*@ \wp::proof NbnsParserShift: signed_overflow; */
