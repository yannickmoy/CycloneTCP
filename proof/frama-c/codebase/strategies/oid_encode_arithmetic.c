/*@ \wp::strategy OidArithmeticSMT: \prover("alt-ergo","z3","cvc5",2);
 \wp::strategy OidArithmeticShift:
  \tactic("Wp.shift",\ingoal(x:(_ >> _)),\select(x),\children(OidArithmeticSMT)),OidArithmeticSMT;
 \wp::proof OidArithmeticShift: oid_shift_7,oid_shift_14,oid_shift_21,oid_shift_28,oid_shift_step;
*/
