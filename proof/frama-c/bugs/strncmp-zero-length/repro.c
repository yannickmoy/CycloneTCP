/* SPDX-License-Identifier: Apache-2.0 */
#include <string.h>

/*@ requires valid_read_string(s);
    requires valid_read_string(prefix);
    requires 0 <= n <= strlen(prefix);
    assigns \nothing;
*/
void prefix_length(const char *s, const char *prefix, size_t n)
{
   if(strncmp(s, prefix, n) == 0)
   {
      //@ assert matched_prefix_length: strlen(s) >= n;
   }
}

/* Separate control for exporting string-literal contents to WP. */
/*@ requires valid_read_string(s);
    assigns \nothing;
*/
void literal_prefix_length(const char *s)
{
   if(strncmp(s, "::", 2) == 0)
   {
      //@ assert matched_prefix_length: strlen(s) >= 2;
   }
}
