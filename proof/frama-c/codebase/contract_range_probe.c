/* SPDX-License-Identifier: GPL-2.0-or-later */
/* WP frame-translation reproducer; external contracts are assumptions. */
/*@ terminates \true; exits \false; assigns ((char *)p)[..]; */
void open_frame(int *p);
/*@ terminates \true; exits \false;
    assigns ((char *)\base_addr(p))[0 .. \block_length(p)-1]; */
void finite_frame(int *p);
/*@ assigns \nothing; */
int call_open(void) { int n = 0; open_frame(&n); return n; }
/*@ assigns \nothing; */
int call_finite(void) { int n = 0; finite_frame(&n); return n; }
