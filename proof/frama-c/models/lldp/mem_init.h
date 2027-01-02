/* Library fact missing from the string model: copying fully initialized bytes
   yields initialized bytes (C11 7.24.2.1/7.24.2.2). Explicit assumption on libc,
   not on project code. */
#include <stddef.h>
/*@ terminates \true; exits \false; //mem_term
    ensures copied_initialized:
      (\forall integer i; 0<=i<n ==> \initialized{Pre}((unsigned char *)src+i)) ==>
      \forall unsigned char *q; \base_addr(q)==\base_addr((unsigned char *)dest) ==>
         0<=q-(unsigned char *)dest<n ==> \initialized(q); */
extern void *memmove(void *dest, const void *src, size_t n);
/*@ terminates \true; exits \false; //mem_term
    ensures copied_initialized:
      (\forall integer i; 0<=i<n ==> \initialized{Pre}((unsigned char *)src+i)) ==>
      \forall unsigned char *q; \base_addr(q)==\base_addr((unsigned char *)dest) ==>
         0<=q-(unsigned char *)dest<n ==> \initialized(q); */
extern void *memcpy(void *restrict dest, const void *restrict src, size_t n);
/* No-RTOS mutex primitives: the real bodies in Common/os_port_none.c are empty. */
struct lldp_model_anchor;
/*@ terminates \true; exits \false; assigns \nothing; */
extern void osAcquireMutex(unsigned int *mutex);
/*@ terminates \true; exits \false; assigns \nothing; */
extern void osReleaseMutex(unsigned int *mutex);
/* Explicit termination for the remaining libc calls; their other clauses come from the string model. */
/*@ terminates \true; exits \false; */
extern size_t strlen(const char *s);
/*@ terminates \true; exits \false; */
extern int memcmp(const void *s1, const void *s2, size_t n);
/* No-RTOS clock: the real body returns the tick counter and changes nothing. */
/*@ terminates \true; exits \false; assigns \result \from \nothing; */
extern unsigned int osGetSystemTime(void);
/* ASSUMED: everything the socket layer may change, kept apart from LLDP memory. */
extern int lldpNetworkState;

#ifdef LLDP_VERBOSE_MODEL
/* No-RTOS scheduler lock: the real bodies are empty. */
/*@ terminates \true; exits \false; assigns \nothing; */
extern void osSuspendAllTasks(void);
/*@ terminates \true; exits \false; assigns \nothing; */
extern void osResumeAllTasks(void);
#include <stdio.h>
/* The real body (Common/debug.c) prints the bytes; Eva runs it, WP uses this contract. */
/*@ requires length>0 ==> \valid_read((const unsigned char *)data+(0..length-1)) && \initialized((const unsigned char *)data+(0..length-1));
    terminates \true; exits \false; assigns *stream \from indirect:stream, *stream, indirect:length; */
extern void debugDisplayArray(FILE *stream, const char *prepend, const void *data, size_t length);
#endif
