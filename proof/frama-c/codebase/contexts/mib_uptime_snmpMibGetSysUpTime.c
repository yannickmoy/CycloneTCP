#include "proof/frama-c/models/snmp_boot_clock.h"
#include "mibs/snmp_mib_impl.c"
#include <__fc_builtin.h>
#include <stdint.h>
#include <limits.h>
#if !defined(FRAMAC_SNMP_BOOT_CLOCK)
#error Requires pinned no-RTOS clock body
#endif
_Static_assert(sizeof(systime_t)==4 && sizeof(MibVariant)==8 && sizeof(((MibVariant *)0)->timeTicks)==4,"Reviewed clock/union profile");
void proofEvaGeneratedEntry(void) {
 MibVariant value; size_t unwritten;
 systemTicks=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 error_t error=snmpMibGetSysUpTime(NULL,NULL,SIZE_MAX,&value,&unwritten);
 /*@ assert success: error==NO_ERROR; */
 /*@ assert initialized: \initialized(&value.timeTicks); */
 /*@ assert bounded: value.timeTicks<=429496729; */
 /*@ assert length_unwritten: !\initialized(&unwritten); */
 /*@ assert suffix_unwritten: !\initialized((char *)&value+4); */
 static const size_t readonlyLength=SIZE_MAX;
 osMemset(&value,-128,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_0: error==NO_ERROR; */
 /*@ assert initialized_0: \initialized(&value.timeTicks); */
 /*@ assert bound_0: value.timeTicks<=429496729; */
 /*@ assert suffix_0: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==-128; */
 /*@ assert readonly_0: readonlyLength==SIZE_MAX; */
 osMemset(&value,-127,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_1: error==NO_ERROR; */
 /*@ assert initialized_1: \initialized(&value.timeTicks); */
 /*@ assert bound_1: value.timeTicks<=429496729; */
 /*@ assert suffix_1: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==-127; */
 /*@ assert readonly_1: readonlyLength==SIZE_MAX; */
 osMemset(&value,-126,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_2: error==NO_ERROR; */
 /*@ assert initialized_2: \initialized(&value.timeTicks); */
 /*@ assert bound_2: value.timeTicks<=429496729; */
 /*@ assert suffix_2: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==-126; */
 /*@ assert readonly_2: readonlyLength==SIZE_MAX; */
 osMemset(&value,-125,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_3: error==NO_ERROR; */
 /*@ assert initialized_3: \initialized(&value.timeTicks); */
 /*@ assert bound_3: value.timeTicks<=429496729; */
 /*@ assert suffix_3: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==-125; */
 /*@ assert readonly_3: readonlyLength==SIZE_MAX; */
 osMemset(&value,-124,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_4: error==NO_ERROR; */
 /*@ assert initialized_4: \initialized(&value.timeTicks); */
 /*@ assert bound_4: value.timeTicks<=429496729; */
 /*@ assert suffix_4: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==-124; */
 /*@ assert readonly_4: readonlyLength==SIZE_MAX; */
 osMemset(&value,-123,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_5: error==NO_ERROR; */
 /*@ assert initialized_5: \initialized(&value.timeTicks); */
 /*@ assert bound_5: value.timeTicks<=429496729; */
 /*@ assert suffix_5: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==-123; */
 /*@ assert readonly_5: readonlyLength==SIZE_MAX; */
 osMemset(&value,-122,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_6: error==NO_ERROR; */
 /*@ assert initialized_6: \initialized(&value.timeTicks); */
 /*@ assert bound_6: value.timeTicks<=429496729; */
 /*@ assert suffix_6: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==-122; */
 /*@ assert readonly_6: readonlyLength==SIZE_MAX; */
 osMemset(&value,-121,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_7: error==NO_ERROR; */
 /*@ assert initialized_7: \initialized(&value.timeTicks); */
 /*@ assert bound_7: value.timeTicks<=429496729; */
 /*@ assert suffix_7: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==-121; */
 /*@ assert readonly_7: readonlyLength==SIZE_MAX; */
 osMemset(&value,-120,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_8: error==NO_ERROR; */
 /*@ assert initialized_8: \initialized(&value.timeTicks); */
 /*@ assert bound_8: value.timeTicks<=429496729; */
 /*@ assert suffix_8: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==-120; */
 /*@ assert readonly_8: readonlyLength==SIZE_MAX; */
 osMemset(&value,-119,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_9: error==NO_ERROR; */
 /*@ assert initialized_9: \initialized(&value.timeTicks); */
 /*@ assert bound_9: value.timeTicks<=429496729; */
 /*@ assert suffix_9: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==-119; */
 /*@ assert readonly_9: readonlyLength==SIZE_MAX; */
 osMemset(&value,-118,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_10: error==NO_ERROR; */
 /*@ assert initialized_10: \initialized(&value.timeTicks); */
 /*@ assert bound_10: value.timeTicks<=429496729; */
 /*@ assert suffix_10: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==-118; */
 /*@ assert readonly_10: readonlyLength==SIZE_MAX; */
 osMemset(&value,-117,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_11: error==NO_ERROR; */
 /*@ assert initialized_11: \initialized(&value.timeTicks); */
 /*@ assert bound_11: value.timeTicks<=429496729; */
 /*@ assert suffix_11: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==-117; */
 /*@ assert readonly_11: readonlyLength==SIZE_MAX; */
 osMemset(&value,-116,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_12: error==NO_ERROR; */
 /*@ assert initialized_12: \initialized(&value.timeTicks); */
 /*@ assert bound_12: value.timeTicks<=429496729; */
 /*@ assert suffix_12: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==-116; */
 /*@ assert readonly_12: readonlyLength==SIZE_MAX; */
 osMemset(&value,-115,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_13: error==NO_ERROR; */
 /*@ assert initialized_13: \initialized(&value.timeTicks); */
 /*@ assert bound_13: value.timeTicks<=429496729; */
 /*@ assert suffix_13: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==-115; */
 /*@ assert readonly_13: readonlyLength==SIZE_MAX; */
 osMemset(&value,-114,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_14: error==NO_ERROR; */
 /*@ assert initialized_14: \initialized(&value.timeTicks); */
 /*@ assert bound_14: value.timeTicks<=429496729; */
 /*@ assert suffix_14: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==-114; */
 /*@ assert readonly_14: readonlyLength==SIZE_MAX; */
 osMemset(&value,-113,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_15: error==NO_ERROR; */
 /*@ assert initialized_15: \initialized(&value.timeTicks); */
 /*@ assert bound_15: value.timeTicks<=429496729; */
 /*@ assert suffix_15: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==-113; */
 /*@ assert readonly_15: readonlyLength==SIZE_MAX; */
 osMemset(&value,-112,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_16: error==NO_ERROR; */
 /*@ assert initialized_16: \initialized(&value.timeTicks); */
 /*@ assert bound_16: value.timeTicks<=429496729; */
 /*@ assert suffix_16: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==-112; */
 /*@ assert readonly_16: readonlyLength==SIZE_MAX; */
 osMemset(&value,-111,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_17: error==NO_ERROR; */
 /*@ assert initialized_17: \initialized(&value.timeTicks); */
 /*@ assert bound_17: value.timeTicks<=429496729; */
 /*@ assert suffix_17: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==-111; */
 /*@ assert readonly_17: readonlyLength==SIZE_MAX; */
 osMemset(&value,-110,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_18: error==NO_ERROR; */
 /*@ assert initialized_18: \initialized(&value.timeTicks); */
 /*@ assert bound_18: value.timeTicks<=429496729; */
 /*@ assert suffix_18: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==-110; */
 /*@ assert readonly_18: readonlyLength==SIZE_MAX; */
 osMemset(&value,-109,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_19: error==NO_ERROR; */
 /*@ assert initialized_19: \initialized(&value.timeTicks); */
 /*@ assert bound_19: value.timeTicks<=429496729; */
 /*@ assert suffix_19: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==-109; */
 /*@ assert readonly_19: readonlyLength==SIZE_MAX; */
 osMemset(&value,-108,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_20: error==NO_ERROR; */
 /*@ assert initialized_20: \initialized(&value.timeTicks); */
 /*@ assert bound_20: value.timeTicks<=429496729; */
 /*@ assert suffix_20: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==-108; */
 /*@ assert readonly_20: readonlyLength==SIZE_MAX; */
 osMemset(&value,-107,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_21: error==NO_ERROR; */
 /*@ assert initialized_21: \initialized(&value.timeTicks); */
 /*@ assert bound_21: value.timeTicks<=429496729; */
 /*@ assert suffix_21: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==-107; */
 /*@ assert readonly_21: readonlyLength==SIZE_MAX; */
 osMemset(&value,-106,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_22: error==NO_ERROR; */
 /*@ assert initialized_22: \initialized(&value.timeTicks); */
 /*@ assert bound_22: value.timeTicks<=429496729; */
 /*@ assert suffix_22: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==-106; */
 /*@ assert readonly_22: readonlyLength==SIZE_MAX; */
 osMemset(&value,-105,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_23: error==NO_ERROR; */
 /*@ assert initialized_23: \initialized(&value.timeTicks); */
 /*@ assert bound_23: value.timeTicks<=429496729; */
 /*@ assert suffix_23: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==-105; */
 /*@ assert readonly_23: readonlyLength==SIZE_MAX; */
 osMemset(&value,-104,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_24: error==NO_ERROR; */
 /*@ assert initialized_24: \initialized(&value.timeTicks); */
 /*@ assert bound_24: value.timeTicks<=429496729; */
 /*@ assert suffix_24: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==-104; */
 /*@ assert readonly_24: readonlyLength==SIZE_MAX; */
 osMemset(&value,-103,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_25: error==NO_ERROR; */
 /*@ assert initialized_25: \initialized(&value.timeTicks); */
 /*@ assert bound_25: value.timeTicks<=429496729; */
 /*@ assert suffix_25: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==-103; */
 /*@ assert readonly_25: readonlyLength==SIZE_MAX; */
 osMemset(&value,-102,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_26: error==NO_ERROR; */
 /*@ assert initialized_26: \initialized(&value.timeTicks); */
 /*@ assert bound_26: value.timeTicks<=429496729; */
 /*@ assert suffix_26: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==-102; */
 /*@ assert readonly_26: readonlyLength==SIZE_MAX; */
 osMemset(&value,-101,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_27: error==NO_ERROR; */
 /*@ assert initialized_27: \initialized(&value.timeTicks); */
 /*@ assert bound_27: value.timeTicks<=429496729; */
 /*@ assert suffix_27: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==-101; */
 /*@ assert readonly_27: readonlyLength==SIZE_MAX; */
 osMemset(&value,-100,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_28: error==NO_ERROR; */
 /*@ assert initialized_28: \initialized(&value.timeTicks); */
 /*@ assert bound_28: value.timeTicks<=429496729; */
 /*@ assert suffix_28: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==-100; */
 /*@ assert readonly_28: readonlyLength==SIZE_MAX; */
 osMemset(&value,-99,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_29: error==NO_ERROR; */
 /*@ assert initialized_29: \initialized(&value.timeTicks); */
 /*@ assert bound_29: value.timeTicks<=429496729; */
 /*@ assert suffix_29: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==-99; */
 /*@ assert readonly_29: readonlyLength==SIZE_MAX; */
 osMemset(&value,-98,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_30: error==NO_ERROR; */
 /*@ assert initialized_30: \initialized(&value.timeTicks); */
 /*@ assert bound_30: value.timeTicks<=429496729; */
 /*@ assert suffix_30: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==-98; */
 /*@ assert readonly_30: readonlyLength==SIZE_MAX; */
 osMemset(&value,-97,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_31: error==NO_ERROR; */
 /*@ assert initialized_31: \initialized(&value.timeTicks); */
 /*@ assert bound_31: value.timeTicks<=429496729; */
 /*@ assert suffix_31: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==-97; */
 /*@ assert readonly_31: readonlyLength==SIZE_MAX; */
 osMemset(&value,-96,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_32: error==NO_ERROR; */
 /*@ assert initialized_32: \initialized(&value.timeTicks); */
 /*@ assert bound_32: value.timeTicks<=429496729; */
 /*@ assert suffix_32: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==-96; */
 /*@ assert readonly_32: readonlyLength==SIZE_MAX; */
 osMemset(&value,-95,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_33: error==NO_ERROR; */
 /*@ assert initialized_33: \initialized(&value.timeTicks); */
 /*@ assert bound_33: value.timeTicks<=429496729; */
 /*@ assert suffix_33: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==-95; */
 /*@ assert readonly_33: readonlyLength==SIZE_MAX; */
 osMemset(&value,-94,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_34: error==NO_ERROR; */
 /*@ assert initialized_34: \initialized(&value.timeTicks); */
 /*@ assert bound_34: value.timeTicks<=429496729; */
 /*@ assert suffix_34: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==-94; */
 /*@ assert readonly_34: readonlyLength==SIZE_MAX; */
 osMemset(&value,-93,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_35: error==NO_ERROR; */
 /*@ assert initialized_35: \initialized(&value.timeTicks); */
 /*@ assert bound_35: value.timeTicks<=429496729; */
 /*@ assert suffix_35: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==-93; */
 /*@ assert readonly_35: readonlyLength==SIZE_MAX; */
 osMemset(&value,-92,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_36: error==NO_ERROR; */
 /*@ assert initialized_36: \initialized(&value.timeTicks); */
 /*@ assert bound_36: value.timeTicks<=429496729; */
 /*@ assert suffix_36: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==-92; */
 /*@ assert readonly_36: readonlyLength==SIZE_MAX; */
 osMemset(&value,-91,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_37: error==NO_ERROR; */
 /*@ assert initialized_37: \initialized(&value.timeTicks); */
 /*@ assert bound_37: value.timeTicks<=429496729; */
 /*@ assert suffix_37: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==-91; */
 /*@ assert readonly_37: readonlyLength==SIZE_MAX; */
 osMemset(&value,-90,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_38: error==NO_ERROR; */
 /*@ assert initialized_38: \initialized(&value.timeTicks); */
 /*@ assert bound_38: value.timeTicks<=429496729; */
 /*@ assert suffix_38: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==-90; */
 /*@ assert readonly_38: readonlyLength==SIZE_MAX; */
 osMemset(&value,-89,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_39: error==NO_ERROR; */
 /*@ assert initialized_39: \initialized(&value.timeTicks); */
 /*@ assert bound_39: value.timeTicks<=429496729; */
 /*@ assert suffix_39: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==-89; */
 /*@ assert readonly_39: readonlyLength==SIZE_MAX; */
 osMemset(&value,-88,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_40: error==NO_ERROR; */
 /*@ assert initialized_40: \initialized(&value.timeTicks); */
 /*@ assert bound_40: value.timeTicks<=429496729; */
 /*@ assert suffix_40: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==-88; */
 /*@ assert readonly_40: readonlyLength==SIZE_MAX; */
 osMemset(&value,-87,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_41: error==NO_ERROR; */
 /*@ assert initialized_41: \initialized(&value.timeTicks); */
 /*@ assert bound_41: value.timeTicks<=429496729; */
 /*@ assert suffix_41: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==-87; */
 /*@ assert readonly_41: readonlyLength==SIZE_MAX; */
 osMemset(&value,-86,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_42: error==NO_ERROR; */
 /*@ assert initialized_42: \initialized(&value.timeTicks); */
 /*@ assert bound_42: value.timeTicks<=429496729; */
 /*@ assert suffix_42: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==-86; */
 /*@ assert readonly_42: readonlyLength==SIZE_MAX; */
 osMemset(&value,-85,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_43: error==NO_ERROR; */
 /*@ assert initialized_43: \initialized(&value.timeTicks); */
 /*@ assert bound_43: value.timeTicks<=429496729; */
 /*@ assert suffix_43: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==-85; */
 /*@ assert readonly_43: readonlyLength==SIZE_MAX; */
 osMemset(&value,-84,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_44: error==NO_ERROR; */
 /*@ assert initialized_44: \initialized(&value.timeTicks); */
 /*@ assert bound_44: value.timeTicks<=429496729; */
 /*@ assert suffix_44: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==-84; */
 /*@ assert readonly_44: readonlyLength==SIZE_MAX; */
 osMemset(&value,-83,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_45: error==NO_ERROR; */
 /*@ assert initialized_45: \initialized(&value.timeTicks); */
 /*@ assert bound_45: value.timeTicks<=429496729; */
 /*@ assert suffix_45: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==-83; */
 /*@ assert readonly_45: readonlyLength==SIZE_MAX; */
 osMemset(&value,-82,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_46: error==NO_ERROR; */
 /*@ assert initialized_46: \initialized(&value.timeTicks); */
 /*@ assert bound_46: value.timeTicks<=429496729; */
 /*@ assert suffix_46: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==-82; */
 /*@ assert readonly_46: readonlyLength==SIZE_MAX; */
 osMemset(&value,-81,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_47: error==NO_ERROR; */
 /*@ assert initialized_47: \initialized(&value.timeTicks); */
 /*@ assert bound_47: value.timeTicks<=429496729; */
 /*@ assert suffix_47: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==-81; */
 /*@ assert readonly_47: readonlyLength==SIZE_MAX; */
 osMemset(&value,-80,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_48: error==NO_ERROR; */
 /*@ assert initialized_48: \initialized(&value.timeTicks); */
 /*@ assert bound_48: value.timeTicks<=429496729; */
 /*@ assert suffix_48: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==-80; */
 /*@ assert readonly_48: readonlyLength==SIZE_MAX; */
 osMemset(&value,-79,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_49: error==NO_ERROR; */
 /*@ assert initialized_49: \initialized(&value.timeTicks); */
 /*@ assert bound_49: value.timeTicks<=429496729; */
 /*@ assert suffix_49: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==-79; */
 /*@ assert readonly_49: readonlyLength==SIZE_MAX; */
 osMemset(&value,-78,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_50: error==NO_ERROR; */
 /*@ assert initialized_50: \initialized(&value.timeTicks); */
 /*@ assert bound_50: value.timeTicks<=429496729; */
 /*@ assert suffix_50: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==-78; */
 /*@ assert readonly_50: readonlyLength==SIZE_MAX; */
 osMemset(&value,-77,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_51: error==NO_ERROR; */
 /*@ assert initialized_51: \initialized(&value.timeTicks); */
 /*@ assert bound_51: value.timeTicks<=429496729; */
 /*@ assert suffix_51: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==-77; */
 /*@ assert readonly_51: readonlyLength==SIZE_MAX; */
 osMemset(&value,-76,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_52: error==NO_ERROR; */
 /*@ assert initialized_52: \initialized(&value.timeTicks); */
 /*@ assert bound_52: value.timeTicks<=429496729; */
 /*@ assert suffix_52: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==-76; */
 /*@ assert readonly_52: readonlyLength==SIZE_MAX; */
 osMemset(&value,-75,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_53: error==NO_ERROR; */
 /*@ assert initialized_53: \initialized(&value.timeTicks); */
 /*@ assert bound_53: value.timeTicks<=429496729; */
 /*@ assert suffix_53: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==-75; */
 /*@ assert readonly_53: readonlyLength==SIZE_MAX; */
 osMemset(&value,-74,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_54: error==NO_ERROR; */
 /*@ assert initialized_54: \initialized(&value.timeTicks); */
 /*@ assert bound_54: value.timeTicks<=429496729; */
 /*@ assert suffix_54: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==-74; */
 /*@ assert readonly_54: readonlyLength==SIZE_MAX; */
 osMemset(&value,-73,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_55: error==NO_ERROR; */
 /*@ assert initialized_55: \initialized(&value.timeTicks); */
 /*@ assert bound_55: value.timeTicks<=429496729; */
 /*@ assert suffix_55: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==-73; */
 /*@ assert readonly_55: readonlyLength==SIZE_MAX; */
 osMemset(&value,-72,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_56: error==NO_ERROR; */
 /*@ assert initialized_56: \initialized(&value.timeTicks); */
 /*@ assert bound_56: value.timeTicks<=429496729; */
 /*@ assert suffix_56: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==-72; */
 /*@ assert readonly_56: readonlyLength==SIZE_MAX; */
 osMemset(&value,-71,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_57: error==NO_ERROR; */
 /*@ assert initialized_57: \initialized(&value.timeTicks); */
 /*@ assert bound_57: value.timeTicks<=429496729; */
 /*@ assert suffix_57: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==-71; */
 /*@ assert readonly_57: readonlyLength==SIZE_MAX; */
 osMemset(&value,-70,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_58: error==NO_ERROR; */
 /*@ assert initialized_58: \initialized(&value.timeTicks); */
 /*@ assert bound_58: value.timeTicks<=429496729; */
 /*@ assert suffix_58: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==-70; */
 /*@ assert readonly_58: readonlyLength==SIZE_MAX; */
 osMemset(&value,-69,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_59: error==NO_ERROR; */
 /*@ assert initialized_59: \initialized(&value.timeTicks); */
 /*@ assert bound_59: value.timeTicks<=429496729; */
 /*@ assert suffix_59: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==-69; */
 /*@ assert readonly_59: readonlyLength==SIZE_MAX; */
 osMemset(&value,-68,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_60: error==NO_ERROR; */
 /*@ assert initialized_60: \initialized(&value.timeTicks); */
 /*@ assert bound_60: value.timeTicks<=429496729; */
 /*@ assert suffix_60: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==-68; */
 /*@ assert readonly_60: readonlyLength==SIZE_MAX; */
 osMemset(&value,-67,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_61: error==NO_ERROR; */
 /*@ assert initialized_61: \initialized(&value.timeTicks); */
 /*@ assert bound_61: value.timeTicks<=429496729; */
 /*@ assert suffix_61: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==-67; */
 /*@ assert readonly_61: readonlyLength==SIZE_MAX; */
 osMemset(&value,-66,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_62: error==NO_ERROR; */
 /*@ assert initialized_62: \initialized(&value.timeTicks); */
 /*@ assert bound_62: value.timeTicks<=429496729; */
 /*@ assert suffix_62: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==-66; */
 /*@ assert readonly_62: readonlyLength==SIZE_MAX; */
 osMemset(&value,-65,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_63: error==NO_ERROR; */
 /*@ assert initialized_63: \initialized(&value.timeTicks); */
 /*@ assert bound_63: value.timeTicks<=429496729; */
 /*@ assert suffix_63: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==-65; */
 /*@ assert readonly_63: readonlyLength==SIZE_MAX; */
 osMemset(&value,-64,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_64: error==NO_ERROR; */
 /*@ assert initialized_64: \initialized(&value.timeTicks); */
 /*@ assert bound_64: value.timeTicks<=429496729; */
 /*@ assert suffix_64: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==-64; */
 /*@ assert readonly_64: readonlyLength==SIZE_MAX; */
 osMemset(&value,-63,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_65: error==NO_ERROR; */
 /*@ assert initialized_65: \initialized(&value.timeTicks); */
 /*@ assert bound_65: value.timeTicks<=429496729; */
 /*@ assert suffix_65: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==-63; */
 /*@ assert readonly_65: readonlyLength==SIZE_MAX; */
 osMemset(&value,-62,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_66: error==NO_ERROR; */
 /*@ assert initialized_66: \initialized(&value.timeTicks); */
 /*@ assert bound_66: value.timeTicks<=429496729; */
 /*@ assert suffix_66: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==-62; */
 /*@ assert readonly_66: readonlyLength==SIZE_MAX; */
 osMemset(&value,-61,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_67: error==NO_ERROR; */
 /*@ assert initialized_67: \initialized(&value.timeTicks); */
 /*@ assert bound_67: value.timeTicks<=429496729; */
 /*@ assert suffix_67: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==-61; */
 /*@ assert readonly_67: readonlyLength==SIZE_MAX; */
 osMemset(&value,-60,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_68: error==NO_ERROR; */
 /*@ assert initialized_68: \initialized(&value.timeTicks); */
 /*@ assert bound_68: value.timeTicks<=429496729; */
 /*@ assert suffix_68: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==-60; */
 /*@ assert readonly_68: readonlyLength==SIZE_MAX; */
 osMemset(&value,-59,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_69: error==NO_ERROR; */
 /*@ assert initialized_69: \initialized(&value.timeTicks); */
 /*@ assert bound_69: value.timeTicks<=429496729; */
 /*@ assert suffix_69: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==-59; */
 /*@ assert readonly_69: readonlyLength==SIZE_MAX; */
 osMemset(&value,-58,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_70: error==NO_ERROR; */
 /*@ assert initialized_70: \initialized(&value.timeTicks); */
 /*@ assert bound_70: value.timeTicks<=429496729; */
 /*@ assert suffix_70: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==-58; */
 /*@ assert readonly_70: readonlyLength==SIZE_MAX; */
 osMemset(&value,-57,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_71: error==NO_ERROR; */
 /*@ assert initialized_71: \initialized(&value.timeTicks); */
 /*@ assert bound_71: value.timeTicks<=429496729; */
 /*@ assert suffix_71: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==-57; */
 /*@ assert readonly_71: readonlyLength==SIZE_MAX; */
 osMemset(&value,-56,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_72: error==NO_ERROR; */
 /*@ assert initialized_72: \initialized(&value.timeTicks); */
 /*@ assert bound_72: value.timeTicks<=429496729; */
 /*@ assert suffix_72: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==-56; */
 /*@ assert readonly_72: readonlyLength==SIZE_MAX; */
 osMemset(&value,-55,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_73: error==NO_ERROR; */
 /*@ assert initialized_73: \initialized(&value.timeTicks); */
 /*@ assert bound_73: value.timeTicks<=429496729; */
 /*@ assert suffix_73: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==-55; */
 /*@ assert readonly_73: readonlyLength==SIZE_MAX; */
 osMemset(&value,-54,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_74: error==NO_ERROR; */
 /*@ assert initialized_74: \initialized(&value.timeTicks); */
 /*@ assert bound_74: value.timeTicks<=429496729; */
 /*@ assert suffix_74: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==-54; */
 /*@ assert readonly_74: readonlyLength==SIZE_MAX; */
 osMemset(&value,-53,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_75: error==NO_ERROR; */
 /*@ assert initialized_75: \initialized(&value.timeTicks); */
 /*@ assert bound_75: value.timeTicks<=429496729; */
 /*@ assert suffix_75: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==-53; */
 /*@ assert readonly_75: readonlyLength==SIZE_MAX; */
 osMemset(&value,-52,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_76: error==NO_ERROR; */
 /*@ assert initialized_76: \initialized(&value.timeTicks); */
 /*@ assert bound_76: value.timeTicks<=429496729; */
 /*@ assert suffix_76: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==-52; */
 /*@ assert readonly_76: readonlyLength==SIZE_MAX; */
 osMemset(&value,-51,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_77: error==NO_ERROR; */
 /*@ assert initialized_77: \initialized(&value.timeTicks); */
 /*@ assert bound_77: value.timeTicks<=429496729; */
 /*@ assert suffix_77: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==-51; */
 /*@ assert readonly_77: readonlyLength==SIZE_MAX; */
 osMemset(&value,-50,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_78: error==NO_ERROR; */
 /*@ assert initialized_78: \initialized(&value.timeTicks); */
 /*@ assert bound_78: value.timeTicks<=429496729; */
 /*@ assert suffix_78: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==-50; */
 /*@ assert readonly_78: readonlyLength==SIZE_MAX; */
 osMemset(&value,-49,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_79: error==NO_ERROR; */
 /*@ assert initialized_79: \initialized(&value.timeTicks); */
 /*@ assert bound_79: value.timeTicks<=429496729; */
 /*@ assert suffix_79: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==-49; */
 /*@ assert readonly_79: readonlyLength==SIZE_MAX; */
 osMemset(&value,-48,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_80: error==NO_ERROR; */
 /*@ assert initialized_80: \initialized(&value.timeTicks); */
 /*@ assert bound_80: value.timeTicks<=429496729; */
 /*@ assert suffix_80: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==-48; */
 /*@ assert readonly_80: readonlyLength==SIZE_MAX; */
 osMemset(&value,-47,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_81: error==NO_ERROR; */
 /*@ assert initialized_81: \initialized(&value.timeTicks); */
 /*@ assert bound_81: value.timeTicks<=429496729; */
 /*@ assert suffix_81: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==-47; */
 /*@ assert readonly_81: readonlyLength==SIZE_MAX; */
 osMemset(&value,-46,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_82: error==NO_ERROR; */
 /*@ assert initialized_82: \initialized(&value.timeTicks); */
 /*@ assert bound_82: value.timeTicks<=429496729; */
 /*@ assert suffix_82: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==-46; */
 /*@ assert readonly_82: readonlyLength==SIZE_MAX; */
 osMemset(&value,-45,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_83: error==NO_ERROR; */
 /*@ assert initialized_83: \initialized(&value.timeTicks); */
 /*@ assert bound_83: value.timeTicks<=429496729; */
 /*@ assert suffix_83: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==-45; */
 /*@ assert readonly_83: readonlyLength==SIZE_MAX; */
 osMemset(&value,-44,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_84: error==NO_ERROR; */
 /*@ assert initialized_84: \initialized(&value.timeTicks); */
 /*@ assert bound_84: value.timeTicks<=429496729; */
 /*@ assert suffix_84: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==-44; */
 /*@ assert readonly_84: readonlyLength==SIZE_MAX; */
 osMemset(&value,-43,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_85: error==NO_ERROR; */
 /*@ assert initialized_85: \initialized(&value.timeTicks); */
 /*@ assert bound_85: value.timeTicks<=429496729; */
 /*@ assert suffix_85: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==-43; */
 /*@ assert readonly_85: readonlyLength==SIZE_MAX; */
 osMemset(&value,-42,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_86: error==NO_ERROR; */
 /*@ assert initialized_86: \initialized(&value.timeTicks); */
 /*@ assert bound_86: value.timeTicks<=429496729; */
 /*@ assert suffix_86: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==-42; */
 /*@ assert readonly_86: readonlyLength==SIZE_MAX; */
 osMemset(&value,-41,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_87: error==NO_ERROR; */
 /*@ assert initialized_87: \initialized(&value.timeTicks); */
 /*@ assert bound_87: value.timeTicks<=429496729; */
 /*@ assert suffix_87: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==-41; */
 /*@ assert readonly_87: readonlyLength==SIZE_MAX; */
 osMemset(&value,-40,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_88: error==NO_ERROR; */
 /*@ assert initialized_88: \initialized(&value.timeTicks); */
 /*@ assert bound_88: value.timeTicks<=429496729; */
 /*@ assert suffix_88: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==-40; */
 /*@ assert readonly_88: readonlyLength==SIZE_MAX; */
 osMemset(&value,-39,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_89: error==NO_ERROR; */
 /*@ assert initialized_89: \initialized(&value.timeTicks); */
 /*@ assert bound_89: value.timeTicks<=429496729; */
 /*@ assert suffix_89: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==-39; */
 /*@ assert readonly_89: readonlyLength==SIZE_MAX; */
 osMemset(&value,-38,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_90: error==NO_ERROR; */
 /*@ assert initialized_90: \initialized(&value.timeTicks); */
 /*@ assert bound_90: value.timeTicks<=429496729; */
 /*@ assert suffix_90: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==-38; */
 /*@ assert readonly_90: readonlyLength==SIZE_MAX; */
 osMemset(&value,-37,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_91: error==NO_ERROR; */
 /*@ assert initialized_91: \initialized(&value.timeTicks); */
 /*@ assert bound_91: value.timeTicks<=429496729; */
 /*@ assert suffix_91: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==-37; */
 /*@ assert readonly_91: readonlyLength==SIZE_MAX; */
 osMemset(&value,-36,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_92: error==NO_ERROR; */
 /*@ assert initialized_92: \initialized(&value.timeTicks); */
 /*@ assert bound_92: value.timeTicks<=429496729; */
 /*@ assert suffix_92: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==-36; */
 /*@ assert readonly_92: readonlyLength==SIZE_MAX; */
 osMemset(&value,-35,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_93: error==NO_ERROR; */
 /*@ assert initialized_93: \initialized(&value.timeTicks); */
 /*@ assert bound_93: value.timeTicks<=429496729; */
 /*@ assert suffix_93: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==-35; */
 /*@ assert readonly_93: readonlyLength==SIZE_MAX; */
 osMemset(&value,-34,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_94: error==NO_ERROR; */
 /*@ assert initialized_94: \initialized(&value.timeTicks); */
 /*@ assert bound_94: value.timeTicks<=429496729; */
 /*@ assert suffix_94: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==-34; */
 /*@ assert readonly_94: readonlyLength==SIZE_MAX; */
 osMemset(&value,-33,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_95: error==NO_ERROR; */
 /*@ assert initialized_95: \initialized(&value.timeTicks); */
 /*@ assert bound_95: value.timeTicks<=429496729; */
 /*@ assert suffix_95: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==-33; */
 /*@ assert readonly_95: readonlyLength==SIZE_MAX; */
 osMemset(&value,-32,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_96: error==NO_ERROR; */
 /*@ assert initialized_96: \initialized(&value.timeTicks); */
 /*@ assert bound_96: value.timeTicks<=429496729; */
 /*@ assert suffix_96: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==-32; */
 /*@ assert readonly_96: readonlyLength==SIZE_MAX; */
 osMemset(&value,-31,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_97: error==NO_ERROR; */
 /*@ assert initialized_97: \initialized(&value.timeTicks); */
 /*@ assert bound_97: value.timeTicks<=429496729; */
 /*@ assert suffix_97: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==-31; */
 /*@ assert readonly_97: readonlyLength==SIZE_MAX; */
 osMemset(&value,-30,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_98: error==NO_ERROR; */
 /*@ assert initialized_98: \initialized(&value.timeTicks); */
 /*@ assert bound_98: value.timeTicks<=429496729; */
 /*@ assert suffix_98: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==-30; */
 /*@ assert readonly_98: readonlyLength==SIZE_MAX; */
 osMemset(&value,-29,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_99: error==NO_ERROR; */
 /*@ assert initialized_99: \initialized(&value.timeTicks); */
 /*@ assert bound_99: value.timeTicks<=429496729; */
 /*@ assert suffix_99: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==-29; */
 /*@ assert readonly_99: readonlyLength==SIZE_MAX; */
 osMemset(&value,-28,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_100: error==NO_ERROR; */
 /*@ assert initialized_100: \initialized(&value.timeTicks); */
 /*@ assert bound_100: value.timeTicks<=429496729; */
 /*@ assert suffix_100: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==-28; */
 /*@ assert readonly_100: readonlyLength==SIZE_MAX; */
 osMemset(&value,-27,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_101: error==NO_ERROR; */
 /*@ assert initialized_101: \initialized(&value.timeTicks); */
 /*@ assert bound_101: value.timeTicks<=429496729; */
 /*@ assert suffix_101: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==-27; */
 /*@ assert readonly_101: readonlyLength==SIZE_MAX; */
 osMemset(&value,-26,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_102: error==NO_ERROR; */
 /*@ assert initialized_102: \initialized(&value.timeTicks); */
 /*@ assert bound_102: value.timeTicks<=429496729; */
 /*@ assert suffix_102: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==-26; */
 /*@ assert readonly_102: readonlyLength==SIZE_MAX; */
 osMemset(&value,-25,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_103: error==NO_ERROR; */
 /*@ assert initialized_103: \initialized(&value.timeTicks); */
 /*@ assert bound_103: value.timeTicks<=429496729; */
 /*@ assert suffix_103: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==-25; */
 /*@ assert readonly_103: readonlyLength==SIZE_MAX; */
 osMemset(&value,-24,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_104: error==NO_ERROR; */
 /*@ assert initialized_104: \initialized(&value.timeTicks); */
 /*@ assert bound_104: value.timeTicks<=429496729; */
 /*@ assert suffix_104: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==-24; */
 /*@ assert readonly_104: readonlyLength==SIZE_MAX; */
 osMemset(&value,-23,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_105: error==NO_ERROR; */
 /*@ assert initialized_105: \initialized(&value.timeTicks); */
 /*@ assert bound_105: value.timeTicks<=429496729; */
 /*@ assert suffix_105: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==-23; */
 /*@ assert readonly_105: readonlyLength==SIZE_MAX; */
 osMemset(&value,-22,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_106: error==NO_ERROR; */
 /*@ assert initialized_106: \initialized(&value.timeTicks); */
 /*@ assert bound_106: value.timeTicks<=429496729; */
 /*@ assert suffix_106: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==-22; */
 /*@ assert readonly_106: readonlyLength==SIZE_MAX; */
 osMemset(&value,-21,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_107: error==NO_ERROR; */
 /*@ assert initialized_107: \initialized(&value.timeTicks); */
 /*@ assert bound_107: value.timeTicks<=429496729; */
 /*@ assert suffix_107: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==-21; */
 /*@ assert readonly_107: readonlyLength==SIZE_MAX; */
 osMemset(&value,-20,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_108: error==NO_ERROR; */
 /*@ assert initialized_108: \initialized(&value.timeTicks); */
 /*@ assert bound_108: value.timeTicks<=429496729; */
 /*@ assert suffix_108: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==-20; */
 /*@ assert readonly_108: readonlyLength==SIZE_MAX; */
 osMemset(&value,-19,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_109: error==NO_ERROR; */
 /*@ assert initialized_109: \initialized(&value.timeTicks); */
 /*@ assert bound_109: value.timeTicks<=429496729; */
 /*@ assert suffix_109: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==-19; */
 /*@ assert readonly_109: readonlyLength==SIZE_MAX; */
 osMemset(&value,-18,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_110: error==NO_ERROR; */
 /*@ assert initialized_110: \initialized(&value.timeTicks); */
 /*@ assert bound_110: value.timeTicks<=429496729; */
 /*@ assert suffix_110: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==-18; */
 /*@ assert readonly_110: readonlyLength==SIZE_MAX; */
 osMemset(&value,-17,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_111: error==NO_ERROR; */
 /*@ assert initialized_111: \initialized(&value.timeTicks); */
 /*@ assert bound_111: value.timeTicks<=429496729; */
 /*@ assert suffix_111: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==-17; */
 /*@ assert readonly_111: readonlyLength==SIZE_MAX; */
 osMemset(&value,-16,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_112: error==NO_ERROR; */
 /*@ assert initialized_112: \initialized(&value.timeTicks); */
 /*@ assert bound_112: value.timeTicks<=429496729; */
 /*@ assert suffix_112: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==-16; */
 /*@ assert readonly_112: readonlyLength==SIZE_MAX; */
 osMemset(&value,-15,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_113: error==NO_ERROR; */
 /*@ assert initialized_113: \initialized(&value.timeTicks); */
 /*@ assert bound_113: value.timeTicks<=429496729; */
 /*@ assert suffix_113: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==-15; */
 /*@ assert readonly_113: readonlyLength==SIZE_MAX; */
 osMemset(&value,-14,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_114: error==NO_ERROR; */
 /*@ assert initialized_114: \initialized(&value.timeTicks); */
 /*@ assert bound_114: value.timeTicks<=429496729; */
 /*@ assert suffix_114: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==-14; */
 /*@ assert readonly_114: readonlyLength==SIZE_MAX; */
 osMemset(&value,-13,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_115: error==NO_ERROR; */
 /*@ assert initialized_115: \initialized(&value.timeTicks); */
 /*@ assert bound_115: value.timeTicks<=429496729; */
 /*@ assert suffix_115: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==-13; */
 /*@ assert readonly_115: readonlyLength==SIZE_MAX; */
 osMemset(&value,-12,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_116: error==NO_ERROR; */
 /*@ assert initialized_116: \initialized(&value.timeTicks); */
 /*@ assert bound_116: value.timeTicks<=429496729; */
 /*@ assert suffix_116: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==-12; */
 /*@ assert readonly_116: readonlyLength==SIZE_MAX; */
 osMemset(&value,-11,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_117: error==NO_ERROR; */
 /*@ assert initialized_117: \initialized(&value.timeTicks); */
 /*@ assert bound_117: value.timeTicks<=429496729; */
 /*@ assert suffix_117: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==-11; */
 /*@ assert readonly_117: readonlyLength==SIZE_MAX; */
 osMemset(&value,-10,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_118: error==NO_ERROR; */
 /*@ assert initialized_118: \initialized(&value.timeTicks); */
 /*@ assert bound_118: value.timeTicks<=429496729; */
 /*@ assert suffix_118: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==-10; */
 /*@ assert readonly_118: readonlyLength==SIZE_MAX; */
 osMemset(&value,-9,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_119: error==NO_ERROR; */
 /*@ assert initialized_119: \initialized(&value.timeTicks); */
 /*@ assert bound_119: value.timeTicks<=429496729; */
 /*@ assert suffix_119: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==-9; */
 /*@ assert readonly_119: readonlyLength==SIZE_MAX; */
 osMemset(&value,-8,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_120: error==NO_ERROR; */
 /*@ assert initialized_120: \initialized(&value.timeTicks); */
 /*@ assert bound_120: value.timeTicks<=429496729; */
 /*@ assert suffix_120: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==-8; */
 /*@ assert readonly_120: readonlyLength==SIZE_MAX; */
 osMemset(&value,-7,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_121: error==NO_ERROR; */
 /*@ assert initialized_121: \initialized(&value.timeTicks); */
 /*@ assert bound_121: value.timeTicks<=429496729; */
 /*@ assert suffix_121: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==-7; */
 /*@ assert readonly_121: readonlyLength==SIZE_MAX; */
 osMemset(&value,-6,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_122: error==NO_ERROR; */
 /*@ assert initialized_122: \initialized(&value.timeTicks); */
 /*@ assert bound_122: value.timeTicks<=429496729; */
 /*@ assert suffix_122: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==-6; */
 /*@ assert readonly_122: readonlyLength==SIZE_MAX; */
 osMemset(&value,-5,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_123: error==NO_ERROR; */
 /*@ assert initialized_123: \initialized(&value.timeTicks); */
 /*@ assert bound_123: value.timeTicks<=429496729; */
 /*@ assert suffix_123: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==-5; */
 /*@ assert readonly_123: readonlyLength==SIZE_MAX; */
 osMemset(&value,-4,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_124: error==NO_ERROR; */
 /*@ assert initialized_124: \initialized(&value.timeTicks); */
 /*@ assert bound_124: value.timeTicks<=429496729; */
 /*@ assert suffix_124: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==-4; */
 /*@ assert readonly_124: readonlyLength==SIZE_MAX; */
 osMemset(&value,-3,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_125: error==NO_ERROR; */
 /*@ assert initialized_125: \initialized(&value.timeTicks); */
 /*@ assert bound_125: value.timeTicks<=429496729; */
 /*@ assert suffix_125: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==-3; */
 /*@ assert readonly_125: readonlyLength==SIZE_MAX; */
 osMemset(&value,-2,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_126: error==NO_ERROR; */
 /*@ assert initialized_126: \initialized(&value.timeTicks); */
 /*@ assert bound_126: value.timeTicks<=429496729; */
 /*@ assert suffix_126: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==-2; */
 /*@ assert readonly_126: readonlyLength==SIZE_MAX; */
 osMemset(&value,-1,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_127: error==NO_ERROR; */
 /*@ assert initialized_127: \initialized(&value.timeTicks); */
 /*@ assert bound_127: value.timeTicks<=429496729; */
 /*@ assert suffix_127: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==-1; */
 /*@ assert readonly_127: readonlyLength==SIZE_MAX; */
 osMemset(&value,0,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_128: error==NO_ERROR; */
 /*@ assert initialized_128: \initialized(&value.timeTicks); */
 /*@ assert bound_128: value.timeTicks<=429496729; */
 /*@ assert suffix_128: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==0; */
 /*@ assert readonly_128: readonlyLength==SIZE_MAX; */
 osMemset(&value,1,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_129: error==NO_ERROR; */
 /*@ assert initialized_129: \initialized(&value.timeTicks); */
 /*@ assert bound_129: value.timeTicks<=429496729; */
 /*@ assert suffix_129: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==1; */
 /*@ assert readonly_129: readonlyLength==SIZE_MAX; */
 osMemset(&value,2,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_130: error==NO_ERROR; */
 /*@ assert initialized_130: \initialized(&value.timeTicks); */
 /*@ assert bound_130: value.timeTicks<=429496729; */
 /*@ assert suffix_130: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==2; */
 /*@ assert readonly_130: readonlyLength==SIZE_MAX; */
 osMemset(&value,3,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_131: error==NO_ERROR; */
 /*@ assert initialized_131: \initialized(&value.timeTicks); */
 /*@ assert bound_131: value.timeTicks<=429496729; */
 /*@ assert suffix_131: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==3; */
 /*@ assert readonly_131: readonlyLength==SIZE_MAX; */
 osMemset(&value,4,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_132: error==NO_ERROR; */
 /*@ assert initialized_132: \initialized(&value.timeTicks); */
 /*@ assert bound_132: value.timeTicks<=429496729; */
 /*@ assert suffix_132: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==4; */
 /*@ assert readonly_132: readonlyLength==SIZE_MAX; */
 osMemset(&value,5,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_133: error==NO_ERROR; */
 /*@ assert initialized_133: \initialized(&value.timeTicks); */
 /*@ assert bound_133: value.timeTicks<=429496729; */
 /*@ assert suffix_133: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==5; */
 /*@ assert readonly_133: readonlyLength==SIZE_MAX; */
 osMemset(&value,6,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_134: error==NO_ERROR; */
 /*@ assert initialized_134: \initialized(&value.timeTicks); */
 /*@ assert bound_134: value.timeTicks<=429496729; */
 /*@ assert suffix_134: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==6; */
 /*@ assert readonly_134: readonlyLength==SIZE_MAX; */
 osMemset(&value,7,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_135: error==NO_ERROR; */
 /*@ assert initialized_135: \initialized(&value.timeTicks); */
 /*@ assert bound_135: value.timeTicks<=429496729; */
 /*@ assert suffix_135: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==7; */
 /*@ assert readonly_135: readonlyLength==SIZE_MAX; */
 osMemset(&value,8,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_136: error==NO_ERROR; */
 /*@ assert initialized_136: \initialized(&value.timeTicks); */
 /*@ assert bound_136: value.timeTicks<=429496729; */
 /*@ assert suffix_136: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==8; */
 /*@ assert readonly_136: readonlyLength==SIZE_MAX; */
 osMemset(&value,9,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_137: error==NO_ERROR; */
 /*@ assert initialized_137: \initialized(&value.timeTicks); */
 /*@ assert bound_137: value.timeTicks<=429496729; */
 /*@ assert suffix_137: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==9; */
 /*@ assert readonly_137: readonlyLength==SIZE_MAX; */
 osMemset(&value,10,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_138: error==NO_ERROR; */
 /*@ assert initialized_138: \initialized(&value.timeTicks); */
 /*@ assert bound_138: value.timeTicks<=429496729; */
 /*@ assert suffix_138: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==10; */
 /*@ assert readonly_138: readonlyLength==SIZE_MAX; */
 osMemset(&value,11,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_139: error==NO_ERROR; */
 /*@ assert initialized_139: \initialized(&value.timeTicks); */
 /*@ assert bound_139: value.timeTicks<=429496729; */
 /*@ assert suffix_139: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==11; */
 /*@ assert readonly_139: readonlyLength==SIZE_MAX; */
 osMemset(&value,12,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_140: error==NO_ERROR; */
 /*@ assert initialized_140: \initialized(&value.timeTicks); */
 /*@ assert bound_140: value.timeTicks<=429496729; */
 /*@ assert suffix_140: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==12; */
 /*@ assert readonly_140: readonlyLength==SIZE_MAX; */
 osMemset(&value,13,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_141: error==NO_ERROR; */
 /*@ assert initialized_141: \initialized(&value.timeTicks); */
 /*@ assert bound_141: value.timeTicks<=429496729; */
 /*@ assert suffix_141: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==13; */
 /*@ assert readonly_141: readonlyLength==SIZE_MAX; */
 osMemset(&value,14,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_142: error==NO_ERROR; */
 /*@ assert initialized_142: \initialized(&value.timeTicks); */
 /*@ assert bound_142: value.timeTicks<=429496729; */
 /*@ assert suffix_142: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==14; */
 /*@ assert readonly_142: readonlyLength==SIZE_MAX; */
 osMemset(&value,15,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_143: error==NO_ERROR; */
 /*@ assert initialized_143: \initialized(&value.timeTicks); */
 /*@ assert bound_143: value.timeTicks<=429496729; */
 /*@ assert suffix_143: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==15; */
 /*@ assert readonly_143: readonlyLength==SIZE_MAX; */
 osMemset(&value,16,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_144: error==NO_ERROR; */
 /*@ assert initialized_144: \initialized(&value.timeTicks); */
 /*@ assert bound_144: value.timeTicks<=429496729; */
 /*@ assert suffix_144: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==16; */
 /*@ assert readonly_144: readonlyLength==SIZE_MAX; */
 osMemset(&value,17,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_145: error==NO_ERROR; */
 /*@ assert initialized_145: \initialized(&value.timeTicks); */
 /*@ assert bound_145: value.timeTicks<=429496729; */
 /*@ assert suffix_145: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==17; */
 /*@ assert readonly_145: readonlyLength==SIZE_MAX; */
 osMemset(&value,18,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_146: error==NO_ERROR; */
 /*@ assert initialized_146: \initialized(&value.timeTicks); */
 /*@ assert bound_146: value.timeTicks<=429496729; */
 /*@ assert suffix_146: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==18; */
 /*@ assert readonly_146: readonlyLength==SIZE_MAX; */
 osMemset(&value,19,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_147: error==NO_ERROR; */
 /*@ assert initialized_147: \initialized(&value.timeTicks); */
 /*@ assert bound_147: value.timeTicks<=429496729; */
 /*@ assert suffix_147: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==19; */
 /*@ assert readonly_147: readonlyLength==SIZE_MAX; */
 osMemset(&value,20,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_148: error==NO_ERROR; */
 /*@ assert initialized_148: \initialized(&value.timeTicks); */
 /*@ assert bound_148: value.timeTicks<=429496729; */
 /*@ assert suffix_148: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==20; */
 /*@ assert readonly_148: readonlyLength==SIZE_MAX; */
 osMemset(&value,21,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_149: error==NO_ERROR; */
 /*@ assert initialized_149: \initialized(&value.timeTicks); */
 /*@ assert bound_149: value.timeTicks<=429496729; */
 /*@ assert suffix_149: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==21; */
 /*@ assert readonly_149: readonlyLength==SIZE_MAX; */
 osMemset(&value,22,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_150: error==NO_ERROR; */
 /*@ assert initialized_150: \initialized(&value.timeTicks); */
 /*@ assert bound_150: value.timeTicks<=429496729; */
 /*@ assert suffix_150: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==22; */
 /*@ assert readonly_150: readonlyLength==SIZE_MAX; */
 osMemset(&value,23,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_151: error==NO_ERROR; */
 /*@ assert initialized_151: \initialized(&value.timeTicks); */
 /*@ assert bound_151: value.timeTicks<=429496729; */
 /*@ assert suffix_151: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==23; */
 /*@ assert readonly_151: readonlyLength==SIZE_MAX; */
 osMemset(&value,24,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_152: error==NO_ERROR; */
 /*@ assert initialized_152: \initialized(&value.timeTicks); */
 /*@ assert bound_152: value.timeTicks<=429496729; */
 /*@ assert suffix_152: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==24; */
 /*@ assert readonly_152: readonlyLength==SIZE_MAX; */
 osMemset(&value,25,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_153: error==NO_ERROR; */
 /*@ assert initialized_153: \initialized(&value.timeTicks); */
 /*@ assert bound_153: value.timeTicks<=429496729; */
 /*@ assert suffix_153: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==25; */
 /*@ assert readonly_153: readonlyLength==SIZE_MAX; */
 osMemset(&value,26,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_154: error==NO_ERROR; */
 /*@ assert initialized_154: \initialized(&value.timeTicks); */
 /*@ assert bound_154: value.timeTicks<=429496729; */
 /*@ assert suffix_154: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==26; */
 /*@ assert readonly_154: readonlyLength==SIZE_MAX; */
 osMemset(&value,27,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_155: error==NO_ERROR; */
 /*@ assert initialized_155: \initialized(&value.timeTicks); */
 /*@ assert bound_155: value.timeTicks<=429496729; */
 /*@ assert suffix_155: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==27; */
 /*@ assert readonly_155: readonlyLength==SIZE_MAX; */
 osMemset(&value,28,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_156: error==NO_ERROR; */
 /*@ assert initialized_156: \initialized(&value.timeTicks); */
 /*@ assert bound_156: value.timeTicks<=429496729; */
 /*@ assert suffix_156: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==28; */
 /*@ assert readonly_156: readonlyLength==SIZE_MAX; */
 osMemset(&value,29,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_157: error==NO_ERROR; */
 /*@ assert initialized_157: \initialized(&value.timeTicks); */
 /*@ assert bound_157: value.timeTicks<=429496729; */
 /*@ assert suffix_157: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==29; */
 /*@ assert readonly_157: readonlyLength==SIZE_MAX; */
 osMemset(&value,30,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_158: error==NO_ERROR; */
 /*@ assert initialized_158: \initialized(&value.timeTicks); */
 /*@ assert bound_158: value.timeTicks<=429496729; */
 /*@ assert suffix_158: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==30; */
 /*@ assert readonly_158: readonlyLength==SIZE_MAX; */
 osMemset(&value,31,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_159: error==NO_ERROR; */
 /*@ assert initialized_159: \initialized(&value.timeTicks); */
 /*@ assert bound_159: value.timeTicks<=429496729; */
 /*@ assert suffix_159: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==31; */
 /*@ assert readonly_159: readonlyLength==SIZE_MAX; */
 osMemset(&value,32,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_160: error==NO_ERROR; */
 /*@ assert initialized_160: \initialized(&value.timeTicks); */
 /*@ assert bound_160: value.timeTicks<=429496729; */
 /*@ assert suffix_160: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==32; */
 /*@ assert readonly_160: readonlyLength==SIZE_MAX; */
 osMemset(&value,33,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_161: error==NO_ERROR; */
 /*@ assert initialized_161: \initialized(&value.timeTicks); */
 /*@ assert bound_161: value.timeTicks<=429496729; */
 /*@ assert suffix_161: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==33; */
 /*@ assert readonly_161: readonlyLength==SIZE_MAX; */
 osMemset(&value,34,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_162: error==NO_ERROR; */
 /*@ assert initialized_162: \initialized(&value.timeTicks); */
 /*@ assert bound_162: value.timeTicks<=429496729; */
 /*@ assert suffix_162: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==34; */
 /*@ assert readonly_162: readonlyLength==SIZE_MAX; */
 osMemset(&value,35,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_163: error==NO_ERROR; */
 /*@ assert initialized_163: \initialized(&value.timeTicks); */
 /*@ assert bound_163: value.timeTicks<=429496729; */
 /*@ assert suffix_163: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==35; */
 /*@ assert readonly_163: readonlyLength==SIZE_MAX; */
 osMemset(&value,36,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_164: error==NO_ERROR; */
 /*@ assert initialized_164: \initialized(&value.timeTicks); */
 /*@ assert bound_164: value.timeTicks<=429496729; */
 /*@ assert suffix_164: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==36; */
 /*@ assert readonly_164: readonlyLength==SIZE_MAX; */
 osMemset(&value,37,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_165: error==NO_ERROR; */
 /*@ assert initialized_165: \initialized(&value.timeTicks); */
 /*@ assert bound_165: value.timeTicks<=429496729; */
 /*@ assert suffix_165: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==37; */
 /*@ assert readonly_165: readonlyLength==SIZE_MAX; */
 osMemset(&value,38,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_166: error==NO_ERROR; */
 /*@ assert initialized_166: \initialized(&value.timeTicks); */
 /*@ assert bound_166: value.timeTicks<=429496729; */
 /*@ assert suffix_166: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==38; */
 /*@ assert readonly_166: readonlyLength==SIZE_MAX; */
 osMemset(&value,39,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_167: error==NO_ERROR; */
 /*@ assert initialized_167: \initialized(&value.timeTicks); */
 /*@ assert bound_167: value.timeTicks<=429496729; */
 /*@ assert suffix_167: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==39; */
 /*@ assert readonly_167: readonlyLength==SIZE_MAX; */
 osMemset(&value,40,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_168: error==NO_ERROR; */
 /*@ assert initialized_168: \initialized(&value.timeTicks); */
 /*@ assert bound_168: value.timeTicks<=429496729; */
 /*@ assert suffix_168: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==40; */
 /*@ assert readonly_168: readonlyLength==SIZE_MAX; */
 osMemset(&value,41,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_169: error==NO_ERROR; */
 /*@ assert initialized_169: \initialized(&value.timeTicks); */
 /*@ assert bound_169: value.timeTicks<=429496729; */
 /*@ assert suffix_169: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==41; */
 /*@ assert readonly_169: readonlyLength==SIZE_MAX; */
 osMemset(&value,42,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_170: error==NO_ERROR; */
 /*@ assert initialized_170: \initialized(&value.timeTicks); */
 /*@ assert bound_170: value.timeTicks<=429496729; */
 /*@ assert suffix_170: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==42; */
 /*@ assert readonly_170: readonlyLength==SIZE_MAX; */
 osMemset(&value,43,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_171: error==NO_ERROR; */
 /*@ assert initialized_171: \initialized(&value.timeTicks); */
 /*@ assert bound_171: value.timeTicks<=429496729; */
 /*@ assert suffix_171: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==43; */
 /*@ assert readonly_171: readonlyLength==SIZE_MAX; */
 osMemset(&value,44,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_172: error==NO_ERROR; */
 /*@ assert initialized_172: \initialized(&value.timeTicks); */
 /*@ assert bound_172: value.timeTicks<=429496729; */
 /*@ assert suffix_172: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==44; */
 /*@ assert readonly_172: readonlyLength==SIZE_MAX; */
 osMemset(&value,45,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_173: error==NO_ERROR; */
 /*@ assert initialized_173: \initialized(&value.timeTicks); */
 /*@ assert bound_173: value.timeTicks<=429496729; */
 /*@ assert suffix_173: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==45; */
 /*@ assert readonly_173: readonlyLength==SIZE_MAX; */
 osMemset(&value,46,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_174: error==NO_ERROR; */
 /*@ assert initialized_174: \initialized(&value.timeTicks); */
 /*@ assert bound_174: value.timeTicks<=429496729; */
 /*@ assert suffix_174: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==46; */
 /*@ assert readonly_174: readonlyLength==SIZE_MAX; */
 osMemset(&value,47,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_175: error==NO_ERROR; */
 /*@ assert initialized_175: \initialized(&value.timeTicks); */
 /*@ assert bound_175: value.timeTicks<=429496729; */
 /*@ assert suffix_175: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==47; */
 /*@ assert readonly_175: readonlyLength==SIZE_MAX; */
 osMemset(&value,48,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_176: error==NO_ERROR; */
 /*@ assert initialized_176: \initialized(&value.timeTicks); */
 /*@ assert bound_176: value.timeTicks<=429496729; */
 /*@ assert suffix_176: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==48; */
 /*@ assert readonly_176: readonlyLength==SIZE_MAX; */
 osMemset(&value,49,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_177: error==NO_ERROR; */
 /*@ assert initialized_177: \initialized(&value.timeTicks); */
 /*@ assert bound_177: value.timeTicks<=429496729; */
 /*@ assert suffix_177: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==49; */
 /*@ assert readonly_177: readonlyLength==SIZE_MAX; */
 osMemset(&value,50,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_178: error==NO_ERROR; */
 /*@ assert initialized_178: \initialized(&value.timeTicks); */
 /*@ assert bound_178: value.timeTicks<=429496729; */
 /*@ assert suffix_178: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==50; */
 /*@ assert readonly_178: readonlyLength==SIZE_MAX; */
 osMemset(&value,51,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_179: error==NO_ERROR; */
 /*@ assert initialized_179: \initialized(&value.timeTicks); */
 /*@ assert bound_179: value.timeTicks<=429496729; */
 /*@ assert suffix_179: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==51; */
 /*@ assert readonly_179: readonlyLength==SIZE_MAX; */
 osMemset(&value,52,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_180: error==NO_ERROR; */
 /*@ assert initialized_180: \initialized(&value.timeTicks); */
 /*@ assert bound_180: value.timeTicks<=429496729; */
 /*@ assert suffix_180: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==52; */
 /*@ assert readonly_180: readonlyLength==SIZE_MAX; */
 osMemset(&value,53,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_181: error==NO_ERROR; */
 /*@ assert initialized_181: \initialized(&value.timeTicks); */
 /*@ assert bound_181: value.timeTicks<=429496729; */
 /*@ assert suffix_181: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==53; */
 /*@ assert readonly_181: readonlyLength==SIZE_MAX; */
 osMemset(&value,54,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_182: error==NO_ERROR; */
 /*@ assert initialized_182: \initialized(&value.timeTicks); */
 /*@ assert bound_182: value.timeTicks<=429496729; */
 /*@ assert suffix_182: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==54; */
 /*@ assert readonly_182: readonlyLength==SIZE_MAX; */
 osMemset(&value,55,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_183: error==NO_ERROR; */
 /*@ assert initialized_183: \initialized(&value.timeTicks); */
 /*@ assert bound_183: value.timeTicks<=429496729; */
 /*@ assert suffix_183: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==55; */
 /*@ assert readonly_183: readonlyLength==SIZE_MAX; */
 osMemset(&value,56,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_184: error==NO_ERROR; */
 /*@ assert initialized_184: \initialized(&value.timeTicks); */
 /*@ assert bound_184: value.timeTicks<=429496729; */
 /*@ assert suffix_184: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==56; */
 /*@ assert readonly_184: readonlyLength==SIZE_MAX; */
 osMemset(&value,57,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_185: error==NO_ERROR; */
 /*@ assert initialized_185: \initialized(&value.timeTicks); */
 /*@ assert bound_185: value.timeTicks<=429496729; */
 /*@ assert suffix_185: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==57; */
 /*@ assert readonly_185: readonlyLength==SIZE_MAX; */
 osMemset(&value,58,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_186: error==NO_ERROR; */
 /*@ assert initialized_186: \initialized(&value.timeTicks); */
 /*@ assert bound_186: value.timeTicks<=429496729; */
 /*@ assert suffix_186: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==58; */
 /*@ assert readonly_186: readonlyLength==SIZE_MAX; */
 osMemset(&value,59,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_187: error==NO_ERROR; */
 /*@ assert initialized_187: \initialized(&value.timeTicks); */
 /*@ assert bound_187: value.timeTicks<=429496729; */
 /*@ assert suffix_187: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==59; */
 /*@ assert readonly_187: readonlyLength==SIZE_MAX; */
 osMemset(&value,60,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_188: error==NO_ERROR; */
 /*@ assert initialized_188: \initialized(&value.timeTicks); */
 /*@ assert bound_188: value.timeTicks<=429496729; */
 /*@ assert suffix_188: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==60; */
 /*@ assert readonly_188: readonlyLength==SIZE_MAX; */
 osMemset(&value,61,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_189: error==NO_ERROR; */
 /*@ assert initialized_189: \initialized(&value.timeTicks); */
 /*@ assert bound_189: value.timeTicks<=429496729; */
 /*@ assert suffix_189: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==61; */
 /*@ assert readonly_189: readonlyLength==SIZE_MAX; */
 osMemset(&value,62,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_190: error==NO_ERROR; */
 /*@ assert initialized_190: \initialized(&value.timeTicks); */
 /*@ assert bound_190: value.timeTicks<=429496729; */
 /*@ assert suffix_190: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==62; */
 /*@ assert readonly_190: readonlyLength==SIZE_MAX; */
 osMemset(&value,63,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_191: error==NO_ERROR; */
 /*@ assert initialized_191: \initialized(&value.timeTicks); */
 /*@ assert bound_191: value.timeTicks<=429496729; */
 /*@ assert suffix_191: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==63; */
 /*@ assert readonly_191: readonlyLength==SIZE_MAX; */
 osMemset(&value,64,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_192: error==NO_ERROR; */
 /*@ assert initialized_192: \initialized(&value.timeTicks); */
 /*@ assert bound_192: value.timeTicks<=429496729; */
 /*@ assert suffix_192: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==64; */
 /*@ assert readonly_192: readonlyLength==SIZE_MAX; */
 osMemset(&value,65,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_193: error==NO_ERROR; */
 /*@ assert initialized_193: \initialized(&value.timeTicks); */
 /*@ assert bound_193: value.timeTicks<=429496729; */
 /*@ assert suffix_193: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==65; */
 /*@ assert readonly_193: readonlyLength==SIZE_MAX; */
 osMemset(&value,66,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_194: error==NO_ERROR; */
 /*@ assert initialized_194: \initialized(&value.timeTicks); */
 /*@ assert bound_194: value.timeTicks<=429496729; */
 /*@ assert suffix_194: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==66; */
 /*@ assert readonly_194: readonlyLength==SIZE_MAX; */
 osMemset(&value,67,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_195: error==NO_ERROR; */
 /*@ assert initialized_195: \initialized(&value.timeTicks); */
 /*@ assert bound_195: value.timeTicks<=429496729; */
 /*@ assert suffix_195: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==67; */
 /*@ assert readonly_195: readonlyLength==SIZE_MAX; */
 osMemset(&value,68,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_196: error==NO_ERROR; */
 /*@ assert initialized_196: \initialized(&value.timeTicks); */
 /*@ assert bound_196: value.timeTicks<=429496729; */
 /*@ assert suffix_196: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==68; */
 /*@ assert readonly_196: readonlyLength==SIZE_MAX; */
 osMemset(&value,69,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_197: error==NO_ERROR; */
 /*@ assert initialized_197: \initialized(&value.timeTicks); */
 /*@ assert bound_197: value.timeTicks<=429496729; */
 /*@ assert suffix_197: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==69; */
 /*@ assert readonly_197: readonlyLength==SIZE_MAX; */
 osMemset(&value,70,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_198: error==NO_ERROR; */
 /*@ assert initialized_198: \initialized(&value.timeTicks); */
 /*@ assert bound_198: value.timeTicks<=429496729; */
 /*@ assert suffix_198: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==70; */
 /*@ assert readonly_198: readonlyLength==SIZE_MAX; */
 osMemset(&value,71,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_199: error==NO_ERROR; */
 /*@ assert initialized_199: \initialized(&value.timeTicks); */
 /*@ assert bound_199: value.timeTicks<=429496729; */
 /*@ assert suffix_199: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==71; */
 /*@ assert readonly_199: readonlyLength==SIZE_MAX; */
 osMemset(&value,72,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_200: error==NO_ERROR; */
 /*@ assert initialized_200: \initialized(&value.timeTicks); */
 /*@ assert bound_200: value.timeTicks<=429496729; */
 /*@ assert suffix_200: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==72; */
 /*@ assert readonly_200: readonlyLength==SIZE_MAX; */
 osMemset(&value,73,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_201: error==NO_ERROR; */
 /*@ assert initialized_201: \initialized(&value.timeTicks); */
 /*@ assert bound_201: value.timeTicks<=429496729; */
 /*@ assert suffix_201: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==73; */
 /*@ assert readonly_201: readonlyLength==SIZE_MAX; */
 osMemset(&value,74,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_202: error==NO_ERROR; */
 /*@ assert initialized_202: \initialized(&value.timeTicks); */
 /*@ assert bound_202: value.timeTicks<=429496729; */
 /*@ assert suffix_202: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==74; */
 /*@ assert readonly_202: readonlyLength==SIZE_MAX; */
 osMemset(&value,75,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_203: error==NO_ERROR; */
 /*@ assert initialized_203: \initialized(&value.timeTicks); */
 /*@ assert bound_203: value.timeTicks<=429496729; */
 /*@ assert suffix_203: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==75; */
 /*@ assert readonly_203: readonlyLength==SIZE_MAX; */
 osMemset(&value,76,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_204: error==NO_ERROR; */
 /*@ assert initialized_204: \initialized(&value.timeTicks); */
 /*@ assert bound_204: value.timeTicks<=429496729; */
 /*@ assert suffix_204: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==76; */
 /*@ assert readonly_204: readonlyLength==SIZE_MAX; */
 osMemset(&value,77,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_205: error==NO_ERROR; */
 /*@ assert initialized_205: \initialized(&value.timeTicks); */
 /*@ assert bound_205: value.timeTicks<=429496729; */
 /*@ assert suffix_205: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==77; */
 /*@ assert readonly_205: readonlyLength==SIZE_MAX; */
 osMemset(&value,78,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_206: error==NO_ERROR; */
 /*@ assert initialized_206: \initialized(&value.timeTicks); */
 /*@ assert bound_206: value.timeTicks<=429496729; */
 /*@ assert suffix_206: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==78; */
 /*@ assert readonly_206: readonlyLength==SIZE_MAX; */
 osMemset(&value,79,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_207: error==NO_ERROR; */
 /*@ assert initialized_207: \initialized(&value.timeTicks); */
 /*@ assert bound_207: value.timeTicks<=429496729; */
 /*@ assert suffix_207: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==79; */
 /*@ assert readonly_207: readonlyLength==SIZE_MAX; */
 osMemset(&value,80,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_208: error==NO_ERROR; */
 /*@ assert initialized_208: \initialized(&value.timeTicks); */
 /*@ assert bound_208: value.timeTicks<=429496729; */
 /*@ assert suffix_208: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==80; */
 /*@ assert readonly_208: readonlyLength==SIZE_MAX; */
 osMemset(&value,81,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_209: error==NO_ERROR; */
 /*@ assert initialized_209: \initialized(&value.timeTicks); */
 /*@ assert bound_209: value.timeTicks<=429496729; */
 /*@ assert suffix_209: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==81; */
 /*@ assert readonly_209: readonlyLength==SIZE_MAX; */
 osMemset(&value,82,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_210: error==NO_ERROR; */
 /*@ assert initialized_210: \initialized(&value.timeTicks); */
 /*@ assert bound_210: value.timeTicks<=429496729; */
 /*@ assert suffix_210: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==82; */
 /*@ assert readonly_210: readonlyLength==SIZE_MAX; */
 osMemset(&value,83,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_211: error==NO_ERROR; */
 /*@ assert initialized_211: \initialized(&value.timeTicks); */
 /*@ assert bound_211: value.timeTicks<=429496729; */
 /*@ assert suffix_211: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==83; */
 /*@ assert readonly_211: readonlyLength==SIZE_MAX; */
 osMemset(&value,84,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_212: error==NO_ERROR; */
 /*@ assert initialized_212: \initialized(&value.timeTicks); */
 /*@ assert bound_212: value.timeTicks<=429496729; */
 /*@ assert suffix_212: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==84; */
 /*@ assert readonly_212: readonlyLength==SIZE_MAX; */
 osMemset(&value,85,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_213: error==NO_ERROR; */
 /*@ assert initialized_213: \initialized(&value.timeTicks); */
 /*@ assert bound_213: value.timeTicks<=429496729; */
 /*@ assert suffix_213: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==85; */
 /*@ assert readonly_213: readonlyLength==SIZE_MAX; */
 osMemset(&value,86,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_214: error==NO_ERROR; */
 /*@ assert initialized_214: \initialized(&value.timeTicks); */
 /*@ assert bound_214: value.timeTicks<=429496729; */
 /*@ assert suffix_214: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==86; */
 /*@ assert readonly_214: readonlyLength==SIZE_MAX; */
 osMemset(&value,87,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_215: error==NO_ERROR; */
 /*@ assert initialized_215: \initialized(&value.timeTicks); */
 /*@ assert bound_215: value.timeTicks<=429496729; */
 /*@ assert suffix_215: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==87; */
 /*@ assert readonly_215: readonlyLength==SIZE_MAX; */
 osMemset(&value,88,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_216: error==NO_ERROR; */
 /*@ assert initialized_216: \initialized(&value.timeTicks); */
 /*@ assert bound_216: value.timeTicks<=429496729; */
 /*@ assert suffix_216: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==88; */
 /*@ assert readonly_216: readonlyLength==SIZE_MAX; */
 osMemset(&value,89,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_217: error==NO_ERROR; */
 /*@ assert initialized_217: \initialized(&value.timeTicks); */
 /*@ assert bound_217: value.timeTicks<=429496729; */
 /*@ assert suffix_217: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==89; */
 /*@ assert readonly_217: readonlyLength==SIZE_MAX; */
 osMemset(&value,90,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_218: error==NO_ERROR; */
 /*@ assert initialized_218: \initialized(&value.timeTicks); */
 /*@ assert bound_218: value.timeTicks<=429496729; */
 /*@ assert suffix_218: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==90; */
 /*@ assert readonly_218: readonlyLength==SIZE_MAX; */
 osMemset(&value,91,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_219: error==NO_ERROR; */
 /*@ assert initialized_219: \initialized(&value.timeTicks); */
 /*@ assert bound_219: value.timeTicks<=429496729; */
 /*@ assert suffix_219: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==91; */
 /*@ assert readonly_219: readonlyLength==SIZE_MAX; */
 osMemset(&value,92,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_220: error==NO_ERROR; */
 /*@ assert initialized_220: \initialized(&value.timeTicks); */
 /*@ assert bound_220: value.timeTicks<=429496729; */
 /*@ assert suffix_220: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==92; */
 /*@ assert readonly_220: readonlyLength==SIZE_MAX; */
 osMemset(&value,93,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_221: error==NO_ERROR; */
 /*@ assert initialized_221: \initialized(&value.timeTicks); */
 /*@ assert bound_221: value.timeTicks<=429496729; */
 /*@ assert suffix_221: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==93; */
 /*@ assert readonly_221: readonlyLength==SIZE_MAX; */
 osMemset(&value,94,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_222: error==NO_ERROR; */
 /*@ assert initialized_222: \initialized(&value.timeTicks); */
 /*@ assert bound_222: value.timeTicks<=429496729; */
 /*@ assert suffix_222: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==94; */
 /*@ assert readonly_222: readonlyLength==SIZE_MAX; */
 osMemset(&value,95,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_223: error==NO_ERROR; */
 /*@ assert initialized_223: \initialized(&value.timeTicks); */
 /*@ assert bound_223: value.timeTicks<=429496729; */
 /*@ assert suffix_223: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==95; */
 /*@ assert readonly_223: readonlyLength==SIZE_MAX; */
 osMemset(&value,96,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_224: error==NO_ERROR; */
 /*@ assert initialized_224: \initialized(&value.timeTicks); */
 /*@ assert bound_224: value.timeTicks<=429496729; */
 /*@ assert suffix_224: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==96; */
 /*@ assert readonly_224: readonlyLength==SIZE_MAX; */
 osMemset(&value,97,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_225: error==NO_ERROR; */
 /*@ assert initialized_225: \initialized(&value.timeTicks); */
 /*@ assert bound_225: value.timeTicks<=429496729; */
 /*@ assert suffix_225: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==97; */
 /*@ assert readonly_225: readonlyLength==SIZE_MAX; */
 osMemset(&value,98,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_226: error==NO_ERROR; */
 /*@ assert initialized_226: \initialized(&value.timeTicks); */
 /*@ assert bound_226: value.timeTicks<=429496729; */
 /*@ assert suffix_226: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==98; */
 /*@ assert readonly_226: readonlyLength==SIZE_MAX; */
 osMemset(&value,99,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_227: error==NO_ERROR; */
 /*@ assert initialized_227: \initialized(&value.timeTicks); */
 /*@ assert bound_227: value.timeTicks<=429496729; */
 /*@ assert suffix_227: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==99; */
 /*@ assert readonly_227: readonlyLength==SIZE_MAX; */
 osMemset(&value,100,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_228: error==NO_ERROR; */
 /*@ assert initialized_228: \initialized(&value.timeTicks); */
 /*@ assert bound_228: value.timeTicks<=429496729; */
 /*@ assert suffix_228: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==100; */
 /*@ assert readonly_228: readonlyLength==SIZE_MAX; */
 osMemset(&value,101,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_229: error==NO_ERROR; */
 /*@ assert initialized_229: \initialized(&value.timeTicks); */
 /*@ assert bound_229: value.timeTicks<=429496729; */
 /*@ assert suffix_229: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==101; */
 /*@ assert readonly_229: readonlyLength==SIZE_MAX; */
 osMemset(&value,102,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_230: error==NO_ERROR; */
 /*@ assert initialized_230: \initialized(&value.timeTicks); */
 /*@ assert bound_230: value.timeTicks<=429496729; */
 /*@ assert suffix_230: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==102; */
 /*@ assert readonly_230: readonlyLength==SIZE_MAX; */
 osMemset(&value,103,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_231: error==NO_ERROR; */
 /*@ assert initialized_231: \initialized(&value.timeTicks); */
 /*@ assert bound_231: value.timeTicks<=429496729; */
 /*@ assert suffix_231: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==103; */
 /*@ assert readonly_231: readonlyLength==SIZE_MAX; */
 osMemset(&value,104,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_232: error==NO_ERROR; */
 /*@ assert initialized_232: \initialized(&value.timeTicks); */
 /*@ assert bound_232: value.timeTicks<=429496729; */
 /*@ assert suffix_232: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==104; */
 /*@ assert readonly_232: readonlyLength==SIZE_MAX; */
 osMemset(&value,105,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_233: error==NO_ERROR; */
 /*@ assert initialized_233: \initialized(&value.timeTicks); */
 /*@ assert bound_233: value.timeTicks<=429496729; */
 /*@ assert suffix_233: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==105; */
 /*@ assert readonly_233: readonlyLength==SIZE_MAX; */
 osMemset(&value,106,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_234: error==NO_ERROR; */
 /*@ assert initialized_234: \initialized(&value.timeTicks); */
 /*@ assert bound_234: value.timeTicks<=429496729; */
 /*@ assert suffix_234: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==106; */
 /*@ assert readonly_234: readonlyLength==SIZE_MAX; */
 osMemset(&value,107,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_235: error==NO_ERROR; */
 /*@ assert initialized_235: \initialized(&value.timeTicks); */
 /*@ assert bound_235: value.timeTicks<=429496729; */
 /*@ assert suffix_235: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==107; */
 /*@ assert readonly_235: readonlyLength==SIZE_MAX; */
 osMemset(&value,108,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_236: error==NO_ERROR; */
 /*@ assert initialized_236: \initialized(&value.timeTicks); */
 /*@ assert bound_236: value.timeTicks<=429496729; */
 /*@ assert suffix_236: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==108; */
 /*@ assert readonly_236: readonlyLength==SIZE_MAX; */
 osMemset(&value,109,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_237: error==NO_ERROR; */
 /*@ assert initialized_237: \initialized(&value.timeTicks); */
 /*@ assert bound_237: value.timeTicks<=429496729; */
 /*@ assert suffix_237: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==109; */
 /*@ assert readonly_237: readonlyLength==SIZE_MAX; */
 osMemset(&value,110,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_238: error==NO_ERROR; */
 /*@ assert initialized_238: \initialized(&value.timeTicks); */
 /*@ assert bound_238: value.timeTicks<=429496729; */
 /*@ assert suffix_238: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==110; */
 /*@ assert readonly_238: readonlyLength==SIZE_MAX; */
 osMemset(&value,111,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_239: error==NO_ERROR; */
 /*@ assert initialized_239: \initialized(&value.timeTicks); */
 /*@ assert bound_239: value.timeTicks<=429496729; */
 /*@ assert suffix_239: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==111; */
 /*@ assert readonly_239: readonlyLength==SIZE_MAX; */
 osMemset(&value,112,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_240: error==NO_ERROR; */
 /*@ assert initialized_240: \initialized(&value.timeTicks); */
 /*@ assert bound_240: value.timeTicks<=429496729; */
 /*@ assert suffix_240: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==112; */
 /*@ assert readonly_240: readonlyLength==SIZE_MAX; */
 osMemset(&value,113,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_241: error==NO_ERROR; */
 /*@ assert initialized_241: \initialized(&value.timeTicks); */
 /*@ assert bound_241: value.timeTicks<=429496729; */
 /*@ assert suffix_241: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==113; */
 /*@ assert readonly_241: readonlyLength==SIZE_MAX; */
 osMemset(&value,114,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_242: error==NO_ERROR; */
 /*@ assert initialized_242: \initialized(&value.timeTicks); */
 /*@ assert bound_242: value.timeTicks<=429496729; */
 /*@ assert suffix_242: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==114; */
 /*@ assert readonly_242: readonlyLength==SIZE_MAX; */
 osMemset(&value,115,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_243: error==NO_ERROR; */
 /*@ assert initialized_243: \initialized(&value.timeTicks); */
 /*@ assert bound_243: value.timeTicks<=429496729; */
 /*@ assert suffix_243: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==115; */
 /*@ assert readonly_243: readonlyLength==SIZE_MAX; */
 osMemset(&value,116,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_244: error==NO_ERROR; */
 /*@ assert initialized_244: \initialized(&value.timeTicks); */
 /*@ assert bound_244: value.timeTicks<=429496729; */
 /*@ assert suffix_244: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==116; */
 /*@ assert readonly_244: readonlyLength==SIZE_MAX; */
 osMemset(&value,117,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_245: error==NO_ERROR; */
 /*@ assert initialized_245: \initialized(&value.timeTicks); */
 /*@ assert bound_245: value.timeTicks<=429496729; */
 /*@ assert suffix_245: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==117; */
 /*@ assert readonly_245: readonlyLength==SIZE_MAX; */
 osMemset(&value,118,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_246: error==NO_ERROR; */
 /*@ assert initialized_246: \initialized(&value.timeTicks); */
 /*@ assert bound_246: value.timeTicks<=429496729; */
 /*@ assert suffix_246: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==118; */
 /*@ assert readonly_246: readonlyLength==SIZE_MAX; */
 osMemset(&value,119,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_247: error==NO_ERROR; */
 /*@ assert initialized_247: \initialized(&value.timeTicks); */
 /*@ assert bound_247: value.timeTicks<=429496729; */
 /*@ assert suffix_247: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==119; */
 /*@ assert readonly_247: readonlyLength==SIZE_MAX; */
 osMemset(&value,120,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_248: error==NO_ERROR; */
 /*@ assert initialized_248: \initialized(&value.timeTicks); */
 /*@ assert bound_248: value.timeTicks<=429496729; */
 /*@ assert suffix_248: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==120; */
 /*@ assert readonly_248: readonlyLength==SIZE_MAX; */
 osMemset(&value,121,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_249: error==NO_ERROR; */
 /*@ assert initialized_249: \initialized(&value.timeTicks); */
 /*@ assert bound_249: value.timeTicks<=429496729; */
 /*@ assert suffix_249: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==121; */
 /*@ assert readonly_249: readonlyLength==SIZE_MAX; */
 osMemset(&value,122,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_250: error==NO_ERROR; */
 /*@ assert initialized_250: \initialized(&value.timeTicks); */
 /*@ assert bound_250: value.timeTicks<=429496729; */
 /*@ assert suffix_250: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==122; */
 /*@ assert readonly_250: readonlyLength==SIZE_MAX; */
 osMemset(&value,123,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_251: error==NO_ERROR; */
 /*@ assert initialized_251: \initialized(&value.timeTicks); */
 /*@ assert bound_251: value.timeTicks<=429496729; */
 /*@ assert suffix_251: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==123; */
 /*@ assert readonly_251: readonlyLength==SIZE_MAX; */
 osMemset(&value,124,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_252: error==NO_ERROR; */
 /*@ assert initialized_252: \initialized(&value.timeTicks); */
 /*@ assert bound_252: value.timeTicks<=429496729; */
 /*@ assert suffix_252: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==124; */
 /*@ assert readonly_252: readonlyLength==SIZE_MAX; */
 osMemset(&value,125,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_253: error==NO_ERROR; */
 /*@ assert initialized_253: \initialized(&value.timeTicks); */
 /*@ assert bound_253: value.timeTicks<=429496729; */
 /*@ assert suffix_253: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==125; */
 /*@ assert readonly_253: readonlyLength==SIZE_MAX; */
 osMemset(&value,126,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_254: error==NO_ERROR; */
 /*@ assert initialized_254: \initialized(&value.timeTicks); */
 /*@ assert bound_254: value.timeTicks<=429496729; */
 /*@ assert suffix_254: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==126; */
 /*@ assert readonly_254: readonlyLength==SIZE_MAX; */
 osMemset(&value,127,sizeof value);
 error=snmpMibGetSysUpTime(NULL,NULL,0,&value,(size_t *)&readonlyLength);
 /*@ assert success_255: error==NO_ERROR; */
 /*@ assert initialized_255: \initialized(&value.timeTicks); */
 /*@ assert bound_255: value.timeTicks<=429496729; */
 /*@ assert suffix_255: \forall integer k;4<=k<sizeof(value) ==> ((char *)&value)[k]==127; */
 /*@ assert readonly_255: readonlyLength==SIZE_MAX; */
 MibVariant fresh;
 error=snmpMibGetSysUpTime(NULL,NULL,SIZE_MAX,&fresh,NULL);
 /*@ assert null_length_success: error==NO_ERROR; */
 /*@ assert null_length_initialized: \initialized(&fresh.timeTicks); */
 /*@ assert null_length_bound: fresh.timeTicks<=429496729; */
}
