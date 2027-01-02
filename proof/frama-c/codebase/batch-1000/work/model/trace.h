/* WP only: traces go to a function that evaluates its arguments and changes nothing. Eva analyses the real fprintf calls. */
#include <stdio.h>
#ifdef PROOF_WP
/*@ terminates \true; exits \false; assigns \nothing; */ void proofTrace0(void);
/*@ terminates \true; exits \false; assigns \nothing; */ void proofTrace1(size_t a0);
/*@ terminates \true; exits \false; assigns \nothing; */ void proofTrace2(size_t a0, size_t a1);
/*@ terminates \true; exits \false; assigns \nothing; */ void proofTrace3(size_t a0, size_t a1, size_t a2);
/*@ terminates \true; exits \false; assigns \nothing; */ void proofTrace4(size_t a0, size_t a1, size_t a2, size_t a3);
/*@ terminates \true; exits \false; assigns \nothing; */ void proofTrace5(size_t a0, size_t a1, size_t a2, size_t a3, size_t a4);
/*@ terminates \true; exits \false; assigns \nothing; */ void proofTrace6(size_t a0, size_t a1, size_t a2, size_t a3, size_t a4, size_t a5);
/*@ requires length > 0 ==> \valid_read((unsigned char *)data + (0 .. length - 1)) && \initialized((unsigned char *)data + (0 .. length - 1));
    terminates \true; exits \false; assigns \nothing; */ void proofTraceArray(const char *prepend, const void *data, size_t length);
#define PT_0(f) proofTrace0()
#define PT_1(f, a0) proofTrace1((size_t) (a0))
#define PT_2(f, a0, a1) proofTrace2((size_t) (a0), (size_t) (a1))
#define PT_3(f, a0, a1, a2) proofTrace3((size_t) (a0), (size_t) (a1), (size_t) (a2))
#define PT_4(f, a0, a1, a2, a3) proofTrace4((size_t) (a0), (size_t) (a1), (size_t) (a2), (size_t) (a3))
#define PT_5(f, a0, a1, a2, a3, a4) proofTrace5((size_t) (a0), (size_t) (a1), (size_t) (a2), (size_t) (a3), (size_t) (a4))
#define PT_6(f, a0, a1, a2, a3, a4, a5) proofTrace6((size_t) (a0), (size_t) (a1), (size_t) (a2), (size_t) (a3), (size_t) (a4), (size_t) (a5))
#define PT_PICK(f, a0, a1, a2, a3, a4, a5, name, ...) name
#define TRACE_PRINTF(...) PT_PICK(__VA_ARGS__, PT_6, PT_5, PT_4, PT_3, PT_2, PT_1, PT_0, 0)(__VA_ARGS__)
#define TRACE_ARRAY(p, a, n) proofTraceArray(p, a, n)
#else
/* Common/debug.c and task suspension, assumed: reads the bytes, changes nothing of the program. */
/*@ requires length > 0 ==> \valid_read((unsigned char *)data + (0 .. length - 1)) && \initialized((unsigned char *)data + (0 .. length - 1));
    terminates \true; exits \false; assigns \nothing; */ void debugDisplayArray(FILE *stream, const char *prepend, const void *data, size_t length);
/*@ terminates \true; exits \false; assigns \nothing; */ void osSuspendAllTasks(void);
/*@ terminates \true; exits \false; assigns \nothing; */ void osResumeAllTasks(void);
#endif
