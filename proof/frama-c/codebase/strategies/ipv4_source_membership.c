/* Built-in universal instantiation only; no axioms or admitted goals.
   Syntax validated with installed Frama-C 33.0.
   Reference: https://www.frama-c.com/download/frama-c-wp-manual.pdf (strategy syntax).
*/
/*@ \wp::strategy SourceMembershipSMT: \prover("alt-ergo", "z3", "cvc5", 3);
    \wp::strategy SourceMembership:
      \tactic("Wp.instance",
         \when(h: (\forall integer k; _)),
         \ingoal(shift_uint32(_, x)),
         \select(h), \param("P1", x), \children(SourceMembershipSMT)),
      SourceMembershipSMT;
*/
/*@ \wp::proof SourceMembership: ipv4CompareSrcAddrLists; */
