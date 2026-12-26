/*@ \wp::strategy DecodeArithSMT: \prover("alt-ergo","z3","cvc5",1);
 \wp::strategy DecodeArithBits:
  \tactic("Wp.bitwised",\ingoal(p:((_ | _) == _)),\select(p),\param("Wp.bitwised.range",33),\children(DecodeArithSMT)),DecodeArithSMT;
 \wp::strategy DecodeArithShift:
  \tactic("Wp.shift",\ingoal(x:(_ << _)),\select(x),\children(DecodeArithBits)),DecodeArithBits;
 \wp::strategy DecodeDisjoint:
  \tactic("Wp.bitwised",\ingoal(p:((_ & _) == _)),\select(p),\param("Wp.bitwised.range",8),\children(DecodeArithSMT)),DecodeArithSMT;
 \wp::proof DecodeDisjoint: decode_disjoint;
 \wp::proof DecodeArithShift: decode_binary,decode_shift;
*/
/*@ \wp::strategy DigitSMT: \prover("alt-ergo","z3","cvc5",1);
 \wp::strategy DigitMask:
  \tactic("Wp.modmask",\ingoal(x:(_ & 127)),\select(x),\children(DigitSMT)),DigitSMT;
 \wp::proof DigitMask: decode_first_digit,decode_digit;
*/
/*@ \wp::proof DecodeArithShift: decode_shift_rule;
 \wp::strategy DecodeRuleChild:
 \tactic("Wp.filter",\children(DecodeArithSMT)),DecodeArithSMT;
 \wp::strategy DecodeRule:
 \tactic("Wp.bitwised",\ingoal(p:((_ & _) == _)),\select(p),\param("Wp.bitwised.range",8),\children(DecodeRuleChild)),DecodeArithSMT;
 \wp::proof DecodeRule: decode_disjoint_rule;
*/
