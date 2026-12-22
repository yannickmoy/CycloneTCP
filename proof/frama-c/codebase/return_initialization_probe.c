/* Minimal Frama-C 33.0 modular scalar-return initialization reproducer.
 * See CONTRACT_REFINEMENT.md. This is diagnostic C, not a production model.
 */
/*@ requires \valid(p);
    terminates \true;
    exits \false;
    assigns *p;
    ensures \initialized(p);
    ensures \result == 0;
*/
int set_output(int *p)
{
   *p = 1;
   return 0;
}

/*@ terminates \true; exits \false; assigns \nothing; */
int caller(void)
{
   int n;
   int error = set_output(&n);
   return error;
}
