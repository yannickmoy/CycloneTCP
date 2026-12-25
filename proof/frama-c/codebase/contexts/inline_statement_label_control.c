/*@ requires \valid(p); terminates \true; exits \false;
    assigns *p; ensures *p == 1; ensures \result == 0; */
int setValue(int *p) { *p = 1; return 0; }
/*@ requires \valid(p); terminates \true; exits \false; assigns *p; */
int caller(int *p) { int error = setValue(p); return error; }
