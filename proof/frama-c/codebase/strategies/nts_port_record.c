/* Checked arithmetic identities, without additional assumptions. */
/*@ \wp::strategy NtsPortSMT: \prover("alt-ergo","z3","cvc5",3);
    \wp::strategy NtsPortShift:
      \tactic("Wp.range", \ingoal((x << 8)), \select(x), \param("inf",0), \param("sup",255), \children(NtsPortSMT)),
      \tactic("Wp.range", \ingoal((256*x)), \select(x), \param("inf",0), \param("sup",255), \children(NtsPortSMT)), Memory;
    \wp::strategy NtsPortMask:
      \tactic("Wp.modmask", \ingoal(x: (_ & 255)), \select(x), \children(Memory)), Memory;
    \wp::proof NtsPortShift: port_high_shift, port_high_mask;
    \wp::proof NtsPortMask: port_low_mask;
*/
