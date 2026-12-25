/* SPDX-License-Identifier: GPL-2.0-or-later */
/* Checked decomposition of the 32-bit mask equality; no added axioms. */
/*@ \wp::strategy HttpCharsetBits:
 \tactic("Wp.bitwised", \incontext(p: ((x & y)==0)), \select(p),
  \param("Wp.bitwised.range",32), \children(Memory)), Memory;
*/
