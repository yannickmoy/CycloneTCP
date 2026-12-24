#include <stdint.h>
typedef uint8_t (*Transfer)(uint8_t);
/*@ terminates \true; exits \false; assigns \nothing; */
uint8_t exchange(uint8_t v) { return v; }
/*@ requires callback == exchange;
    terminates \true; exits \false; assigns \nothing; */
uint8_t direct(Transfer callback) {
 uint8_t out;
 /*@ calls exchange; */
 out = callback(255);
 return out;
}
/*@ requires callback == exchange;
    terminates \true; exits \false; assigns \nothing; */
uint16_t shifted(Transfer callback) {
 uint16_t out;
 /*@ calls exchange; */
 out = callback(255) << 8;
 return out;
}
/*@ requires callback == exchange;
    terminates \true; exits \false; assigns \nothing; */
uint16_t compound(Transfer callback) {
 uint16_t out = 0;
 /*@ calls exchange; */
 out |= callback(255);
 return out;
}

/*@ requires callback == exchange;
    terminates \true; exits \false; assigns \nothing; */
uint16_t explicit_temporary(Transfer callback) {
 uint8_t byte;
 /*@ calls exchange; */
 byte = callback(255);
 return (uint16_t)(byte << 8);
}
