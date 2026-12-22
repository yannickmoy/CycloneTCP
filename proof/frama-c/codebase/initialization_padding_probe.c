/* SPDX-License-Identifier: GPL-2.0-or-later */
/* Diagnostic only: compare whole-object and field initialization at Eva entry.
 * Run with -main paddingProbeEntry -lib-entry -eva -machdep x86_64,
 * with and without -cpp-extra-args=-DPROBE_WHOLE_OBJECT.
 */
typedef struct
{
   char tag;
   unsigned interval;
} PaddingProbe;

PaddingProbe *context;
extern void Frama_C_show_each_context(PaddingProbe *);

/*@
#ifdef PROBE_WHOLE_OBJECT
   requires context == \null || (\valid_read(context) && \initialized(context));
#else
   requires context == \null ||
      (\valid_read(context) && \initialized(&context->interval));
#endif
*/
void paddingProbeEntry(void)
{
   Frama_C_show_each_context(context);
}
