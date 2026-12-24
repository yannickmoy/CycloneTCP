/* SPDX-License-Identifier: Apache-2.0 */
/*@ assigns \nothing; */
unsigned identity(unsigned x)
{
   //@ assert entry_value: x == \at(x, Pre);
   return x;
}
void main(void) { unsigned result = identity(5); }
