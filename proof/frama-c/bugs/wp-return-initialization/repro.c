/* SPDX-License-Identifier: GPL-2.0-or-later */
/* Minimal modular call-result initialization example. */
/*@ terminates \true;
    exits \false;
    assigns \nothing;
    ensures \result == 7;
*/
unsigned draw(void)
{
   return 7;
}

/*@ terminates \true;
    exits \false;
    assigns \nothing;
    ensures \result == 7;
*/
unsigned caller(void)
{
   unsigned value = draw();
   return value;
}
