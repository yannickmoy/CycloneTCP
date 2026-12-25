#include "ipv4/ipv4_multicast.c"
#include <__fc_builtin.h>
#include <stdint.h>
void proofEvaGeneratedEntry(void) {
 uint32_t tail=Frama_C_unsigned_long_long_interval(0,0xFFFFFF);
 MacAddr output;
 error_t error;
 error=ipv4MapMulticastAddrToMac(Frama_C_unsigned_long_long_interval(0,UINT32_MAX),NULL);
 /*@ assert null_error: error == ERROR_INVALID_PARAMETER; */
 {
 Ipv4Addr value=(tail << 8) | 0u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 1u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 2u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 3u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 4u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 5u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 6u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 7u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 8u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 9u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 10u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 11u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 12u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 13u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 14u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 15u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 16u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 17u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 18u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 19u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 20u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 21u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 22u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 23u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 24u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 25u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 26u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 27u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 28u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 29u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 30u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 31u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 32u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 33u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 34u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 35u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 36u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 37u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 38u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 39u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 40u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 41u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 42u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 43u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 44u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 45u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 46u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 47u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 48u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 49u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 50u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 51u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 52u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 53u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 54u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 55u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 56u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 57u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 58u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 59u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 60u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 61u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 62u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 63u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 64u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 65u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 66u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 67u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 68u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 69u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 70u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 71u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 72u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 73u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 74u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 75u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 76u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 77u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 78u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 79u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 80u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 81u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 82u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 83u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 84u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 85u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 86u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 87u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 88u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 89u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 90u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 91u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 92u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 93u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 94u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 95u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 96u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 97u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 98u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 99u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 100u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 101u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 102u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 103u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 104u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 105u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 106u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 107u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 108u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 109u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 110u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 111u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 112u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 113u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 114u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 115u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 116u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 117u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 118u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 119u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 120u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 121u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 122u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 123u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 124u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 125u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 126u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 127u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 128u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 129u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 130u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 131u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 132u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 133u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 134u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 135u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 136u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 137u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 138u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 139u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 140u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 141u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 142u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 143u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 144u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 145u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 146u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 147u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 148u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 149u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 150u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 151u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 152u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 153u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 154u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 155u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 156u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 157u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 158u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 159u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 160u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 161u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 162u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 163u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 164u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 165u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 166u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 167u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 168u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 169u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 170u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 171u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 172u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 173u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 174u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 175u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 176u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 177u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 178u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 179u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 180u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 181u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 182u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 183u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 184u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 185u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 186u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 187u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 188u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 189u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 190u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 191u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 192u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 193u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 194u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 195u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 196u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 197u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 198u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 199u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 200u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 201u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 202u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 203u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 204u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 205u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 206u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 207u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 208u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 209u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 210u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 211u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 212u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 213u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 214u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 215u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 216u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 217u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 218u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 219u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 220u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 221u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 222u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 223u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 224u;
 error=ipv4MapMulticastAddrToMac(value,&output);
 /*@ assert mapped: error == NO_ERROR; */
 /*@ assert initialized_output: \initialized(output.b+(0 .. 5)); */
 /*@ assert prefix: output.b[0] == 1 && output.b[1] == 0 && output.b[2] == 94; */
 /*@ assert suffix: output.b[3] == (tail & 127) && output.b[4] == ((tail >> 8) & 255) && output.b[5] == (tail >> 16); */
 }
 {
 Ipv4Addr value=(tail << 8) | 225u;
 error=ipv4MapMulticastAddrToMac(value,&output);
 /*@ assert mapped: error == NO_ERROR; */
 /*@ assert initialized_output: \initialized(output.b+(0 .. 5)); */
 /*@ assert prefix: output.b[0] == 1 && output.b[1] == 0 && output.b[2] == 94; */
 /*@ assert suffix: output.b[3] == (tail & 127) && output.b[4] == ((tail >> 8) & 255) && output.b[5] == (tail >> 16); */
 }
 {
 Ipv4Addr value=(tail << 8) | 226u;
 error=ipv4MapMulticastAddrToMac(value,&output);
 /*@ assert mapped: error == NO_ERROR; */
 /*@ assert initialized_output: \initialized(output.b+(0 .. 5)); */
 /*@ assert prefix: output.b[0] == 1 && output.b[1] == 0 && output.b[2] == 94; */
 /*@ assert suffix: output.b[3] == (tail & 127) && output.b[4] == ((tail >> 8) & 255) && output.b[5] == (tail >> 16); */
 }
 {
 Ipv4Addr value=(tail << 8) | 227u;
 error=ipv4MapMulticastAddrToMac(value,&output);
 /*@ assert mapped: error == NO_ERROR; */
 /*@ assert initialized_output: \initialized(output.b+(0 .. 5)); */
 /*@ assert prefix: output.b[0] == 1 && output.b[1] == 0 && output.b[2] == 94; */
 /*@ assert suffix: output.b[3] == (tail & 127) && output.b[4] == ((tail >> 8) & 255) && output.b[5] == (tail >> 16); */
 }
 {
 Ipv4Addr value=(tail << 8) | 228u;
 error=ipv4MapMulticastAddrToMac(value,&output);
 /*@ assert mapped: error == NO_ERROR; */
 /*@ assert initialized_output: \initialized(output.b+(0 .. 5)); */
 /*@ assert prefix: output.b[0] == 1 && output.b[1] == 0 && output.b[2] == 94; */
 /*@ assert suffix: output.b[3] == (tail & 127) && output.b[4] == ((tail >> 8) & 255) && output.b[5] == (tail >> 16); */
 }
 {
 Ipv4Addr value=(tail << 8) | 229u;
 error=ipv4MapMulticastAddrToMac(value,&output);
 /*@ assert mapped: error == NO_ERROR; */
 /*@ assert initialized_output: \initialized(output.b+(0 .. 5)); */
 /*@ assert prefix: output.b[0] == 1 && output.b[1] == 0 && output.b[2] == 94; */
 /*@ assert suffix: output.b[3] == (tail & 127) && output.b[4] == ((tail >> 8) & 255) && output.b[5] == (tail >> 16); */
 }
 {
 Ipv4Addr value=(tail << 8) | 230u;
 error=ipv4MapMulticastAddrToMac(value,&output);
 /*@ assert mapped: error == NO_ERROR; */
 /*@ assert initialized_output: \initialized(output.b+(0 .. 5)); */
 /*@ assert prefix: output.b[0] == 1 && output.b[1] == 0 && output.b[2] == 94; */
 /*@ assert suffix: output.b[3] == (tail & 127) && output.b[4] == ((tail >> 8) & 255) && output.b[5] == (tail >> 16); */
 }
 {
 Ipv4Addr value=(tail << 8) | 231u;
 error=ipv4MapMulticastAddrToMac(value,&output);
 /*@ assert mapped: error == NO_ERROR; */
 /*@ assert initialized_output: \initialized(output.b+(0 .. 5)); */
 /*@ assert prefix: output.b[0] == 1 && output.b[1] == 0 && output.b[2] == 94; */
 /*@ assert suffix: output.b[3] == (tail & 127) && output.b[4] == ((tail >> 8) & 255) && output.b[5] == (tail >> 16); */
 }
 {
 Ipv4Addr value=(tail << 8) | 232u;
 error=ipv4MapMulticastAddrToMac(value,&output);
 /*@ assert mapped: error == NO_ERROR; */
 /*@ assert initialized_output: \initialized(output.b+(0 .. 5)); */
 /*@ assert prefix: output.b[0] == 1 && output.b[1] == 0 && output.b[2] == 94; */
 /*@ assert suffix: output.b[3] == (tail & 127) && output.b[4] == ((tail >> 8) & 255) && output.b[5] == (tail >> 16); */
 }
 {
 Ipv4Addr value=(tail << 8) | 233u;
 error=ipv4MapMulticastAddrToMac(value,&output);
 /*@ assert mapped: error == NO_ERROR; */
 /*@ assert initialized_output: \initialized(output.b+(0 .. 5)); */
 /*@ assert prefix: output.b[0] == 1 && output.b[1] == 0 && output.b[2] == 94; */
 /*@ assert suffix: output.b[3] == (tail & 127) && output.b[4] == ((tail >> 8) & 255) && output.b[5] == (tail >> 16); */
 }
 {
 Ipv4Addr value=(tail << 8) | 234u;
 error=ipv4MapMulticastAddrToMac(value,&output);
 /*@ assert mapped: error == NO_ERROR; */
 /*@ assert initialized_output: \initialized(output.b+(0 .. 5)); */
 /*@ assert prefix: output.b[0] == 1 && output.b[1] == 0 && output.b[2] == 94; */
 /*@ assert suffix: output.b[3] == (tail & 127) && output.b[4] == ((tail >> 8) & 255) && output.b[5] == (tail >> 16); */
 }
 {
 Ipv4Addr value=(tail << 8) | 235u;
 error=ipv4MapMulticastAddrToMac(value,&output);
 /*@ assert mapped: error == NO_ERROR; */
 /*@ assert initialized_output: \initialized(output.b+(0 .. 5)); */
 /*@ assert prefix: output.b[0] == 1 && output.b[1] == 0 && output.b[2] == 94; */
 /*@ assert suffix: output.b[3] == (tail & 127) && output.b[4] == ((tail >> 8) & 255) && output.b[5] == (tail >> 16); */
 }
 {
 Ipv4Addr value=(tail << 8) | 236u;
 error=ipv4MapMulticastAddrToMac(value,&output);
 /*@ assert mapped: error == NO_ERROR; */
 /*@ assert initialized_output: \initialized(output.b+(0 .. 5)); */
 /*@ assert prefix: output.b[0] == 1 && output.b[1] == 0 && output.b[2] == 94; */
 /*@ assert suffix: output.b[3] == (tail & 127) && output.b[4] == ((tail >> 8) & 255) && output.b[5] == (tail >> 16); */
 }
 {
 Ipv4Addr value=(tail << 8) | 237u;
 error=ipv4MapMulticastAddrToMac(value,&output);
 /*@ assert mapped: error == NO_ERROR; */
 /*@ assert initialized_output: \initialized(output.b+(0 .. 5)); */
 /*@ assert prefix: output.b[0] == 1 && output.b[1] == 0 && output.b[2] == 94; */
 /*@ assert suffix: output.b[3] == (tail & 127) && output.b[4] == ((tail >> 8) & 255) && output.b[5] == (tail >> 16); */
 }
 {
 Ipv4Addr value=(tail << 8) | 238u;
 error=ipv4MapMulticastAddrToMac(value,&output);
 /*@ assert mapped: error == NO_ERROR; */
 /*@ assert initialized_output: \initialized(output.b+(0 .. 5)); */
 /*@ assert prefix: output.b[0] == 1 && output.b[1] == 0 && output.b[2] == 94; */
 /*@ assert suffix: output.b[3] == (tail & 127) && output.b[4] == ((tail >> 8) & 255) && output.b[5] == (tail >> 16); */
 }
 {
 Ipv4Addr value=(tail << 8) | 239u;
 error=ipv4MapMulticastAddrToMac(value,&output);
 /*@ assert mapped: error == NO_ERROR; */
 /*@ assert initialized_output: \initialized(output.b+(0 .. 5)); */
 /*@ assert prefix: output.b[0] == 1 && output.b[1] == 0 && output.b[2] == 94; */
 /*@ assert suffix: output.b[3] == (tail & 127) && output.b[4] == ((tail >> 8) & 255) && output.b[5] == (tail >> 16); */
 }
 {
 Ipv4Addr value=(tail << 8) | 240u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 241u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 242u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 243u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 244u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 245u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 246u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 247u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 248u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 249u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 250u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 251u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 252u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 253u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 254u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
 {
 Ipv4Addr value=(tail << 8) | 255u;
 error=ipv4MapMulticastAddrToMac(value,&output+1);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 }
}
