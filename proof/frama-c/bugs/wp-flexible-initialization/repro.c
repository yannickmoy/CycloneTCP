/* SPDX-License-Identifier: Apache-2.0 */
struct Packet { unsigned short port; unsigned char data[]; };

/*@ requires \valid_read(&p->port);
#ifdef FIELD_INIT
    requires \initialized(&p->port);
#else
    requires \initialized(p);
#endif
    assigns \nothing;
*/
unsigned short port(const struct Packet *p)
{
   return p->port;
}
