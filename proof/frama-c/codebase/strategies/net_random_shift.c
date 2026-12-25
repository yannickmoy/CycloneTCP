/* Checked split of the separately proved zero-or-one assertion; no new axiom. */
/*@ \wp::strategy RandShiftCases:
      \tactic("Wp.split", \incontext(p: ((x == 0) || (x == 1))), \select(p), \children(SMT)), SMT;
*/
