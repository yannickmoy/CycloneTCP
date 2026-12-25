/* Self-contained strategies: this unit is parsed before the shared strategy units. */
/*@ \wp::strategy NbnsCompareSMT: \prover("alt-ergo", "z3", "cvc5", 1);
    \wp::strategy NbnsCompareShift:
      \tactic("Wp.shift", \ingoal(x: (_ << _)), \select(x), \children(NbnsCompareSMT)), NbnsCompareSMT;
*/
/*@ \wp::proof NbnsCompareShift: signed_overflow; */
