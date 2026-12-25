#include "mqtt_sn/mqtt_sn_debug.c"
#include <__fc_builtin.h>
#include <stdint.h>
_Static_assert(sizeof(uint16_t)==2,"Reviewed input domain");
void proofEvaGeneratedEntry(void) {
 const char *result;
 result=mqttSnGetMessageName(0);
 /*@ assert pointer_0: result==mqttSnMsgTypeLabel[0]; */
 /*@ assert text_0: result[0]==65 && result[1]==68 && result[2]==86 && result[3]==69 && result[4]==82 && result[5]==84 && result[6]==73 && result[7]==83 && result[8]==69 && result[9]==0; */
 /*@ assert readable_0: \valid_read(result+(0 .. 9)); */
 /*@ assert initialized_0: \initialized(result+(0 .. 9)); */
 result=mqttSnGetMessageName(1);
 /*@ assert pointer_1: result==mqttSnMsgTypeLabel[1]; */
 /*@ assert text_1: result[0]==83 && result[1]==69 && result[2]==65 && result[3]==82 && result[4]==67 && result[5]==72 && result[6]==71 && result[7]==87 && result[8]==0; */
 /*@ assert readable_1: \valid_read(result+(0 .. 8)); */
 /*@ assert initialized_1: \initialized(result+(0 .. 8)); */
 result=mqttSnGetMessageName(2);
 /*@ assert pointer_2: result==mqttSnMsgTypeLabel[2]; */
 /*@ assert text_2: result[0]==71 && result[1]==87 && result[2]==73 && result[3]==78 && result[4]==70 && result[5]==79 && result[6]==0; */
 /*@ assert readable_2: \valid_read(result+(0 .. 6)); */
 /*@ assert initialized_2: \initialized(result+(0 .. 6)); */
 result=mqttSnGetMessageName(3);
 /*@ assert pointer_3: result==mqttSnMsgTypeLabel[3]; */
 /*@ assert text_3: result[0]==82 && result[1]==101 && result[2]==115 && result[3]==101 && result[4]==114 && result[5]==118 && result[6]==101 && result[7]==100 && result[8]==0; */
 /*@ assert readable_3: \valid_read(result+(0 .. 8)); */
 /*@ assert initialized_3: \initialized(result+(0 .. 8)); */
 result=mqttSnGetMessageName(4);
 /*@ assert pointer_4: result==mqttSnMsgTypeLabel[4]; */
 /*@ assert text_4: result[0]==67 && result[1]==79 && result[2]==78 && result[3]==78 && result[4]==69 && result[5]==67 && result[6]==84 && result[7]==0; */
 /*@ assert readable_4: \valid_read(result+(0 .. 7)); */
 /*@ assert initialized_4: \initialized(result+(0 .. 7)); */
 result=mqttSnGetMessageName(5);
 /*@ assert pointer_5: result==mqttSnMsgTypeLabel[5]; */
 /*@ assert text_5: result[0]==67 && result[1]==79 && result[2]==78 && result[3]==78 && result[4]==65 && result[5]==67 && result[6]==75 && result[7]==0; */
 /*@ assert readable_5: \valid_read(result+(0 .. 7)); */
 /*@ assert initialized_5: \initialized(result+(0 .. 7)); */
 result=mqttSnGetMessageName(6);
 /*@ assert pointer_6: result==mqttSnMsgTypeLabel[6]; */
 /*@ assert text_6: result[0]==87 && result[1]==73 && result[2]==76 && result[3]==76 && result[4]==84 && result[5]==79 && result[6]==80 && result[7]==73 && result[8]==67 && result[9]==82 && result[10]==69 && result[11]==81 && result[12]==0; */
 /*@ assert readable_6: \valid_read(result+(0 .. 12)); */
 /*@ assert initialized_6: \initialized(result+(0 .. 12)); */
 result=mqttSnGetMessageName(7);
 /*@ assert pointer_7: result==mqttSnMsgTypeLabel[7]; */
 /*@ assert text_7: result[0]==87 && result[1]==73 && result[2]==76 && result[3]==76 && result[4]==84 && result[5]==79 && result[6]==80 && result[7]==73 && result[8]==67 && result[9]==0; */
 /*@ assert readable_7: \valid_read(result+(0 .. 9)); */
 /*@ assert initialized_7: \initialized(result+(0 .. 9)); */
 result=mqttSnGetMessageName(8);
 /*@ assert pointer_8: result==mqttSnMsgTypeLabel[8]; */
 /*@ assert text_8: result[0]==87 && result[1]==73 && result[2]==76 && result[3]==76 && result[4]==77 && result[5]==83 && result[6]==71 && result[7]==82 && result[8]==69 && result[9]==81 && result[10]==0; */
 /*@ assert readable_8: \valid_read(result+(0 .. 10)); */
 /*@ assert initialized_8: \initialized(result+(0 .. 10)); */
 result=mqttSnGetMessageName(9);
 /*@ assert pointer_9: result==mqttSnMsgTypeLabel[9]; */
 /*@ assert text_9: result[0]==87 && result[1]==73 && result[2]==76 && result[3]==76 && result[4]==77 && result[5]==83 && result[6]==71 && result[7]==0; */
 /*@ assert readable_9: \valid_read(result+(0 .. 7)); */
 /*@ assert initialized_9: \initialized(result+(0 .. 7)); */
 result=mqttSnGetMessageName(10);
 /*@ assert pointer_10: result==mqttSnMsgTypeLabel[10]; */
 /*@ assert text_10: result[0]==82 && result[1]==69 && result[2]==71 && result[3]==73 && result[4]==83 && result[5]==84 && result[6]==69 && result[7]==82 && result[8]==0; */
 /*@ assert readable_10: \valid_read(result+(0 .. 8)); */
 /*@ assert initialized_10: \initialized(result+(0 .. 8)); */
 result=mqttSnGetMessageName(11);
 /*@ assert pointer_11: result==mqttSnMsgTypeLabel[11]; */
 /*@ assert text_11: result[0]==82 && result[1]==69 && result[2]==71 && result[3]==65 && result[4]==67 && result[5]==75 && result[6]==0; */
 /*@ assert readable_11: \valid_read(result+(0 .. 6)); */
 /*@ assert initialized_11: \initialized(result+(0 .. 6)); */
 result=mqttSnGetMessageName(12);
 /*@ assert pointer_12: result==mqttSnMsgTypeLabel[12]; */
 /*@ assert text_12: result[0]==80 && result[1]==85 && result[2]==66 && result[3]==76 && result[4]==73 && result[5]==83 && result[6]==72 && result[7]==0; */
 /*@ assert readable_12: \valid_read(result+(0 .. 7)); */
 /*@ assert initialized_12: \initialized(result+(0 .. 7)); */
 result=mqttSnGetMessageName(13);
 /*@ assert pointer_13: result==mqttSnMsgTypeLabel[13]; */
 /*@ assert text_13: result[0]==80 && result[1]==85 && result[2]==66 && result[3]==65 && result[4]==67 && result[5]==75 && result[6]==0; */
 /*@ assert readable_13: \valid_read(result+(0 .. 6)); */
 /*@ assert initialized_13: \initialized(result+(0 .. 6)); */
 result=mqttSnGetMessageName(14);
 /*@ assert pointer_14: result==mqttSnMsgTypeLabel[14]; */
 /*@ assert text_14: result[0]==80 && result[1]==85 && result[2]==66 && result[3]==67 && result[4]==79 && result[5]==77 && result[6]==80 && result[7]==0; */
 /*@ assert readable_14: \valid_read(result+(0 .. 7)); */
 /*@ assert initialized_14: \initialized(result+(0 .. 7)); */
 result=mqttSnGetMessageName(15);
 /*@ assert pointer_15: result==mqttSnMsgTypeLabel[15]; */
 /*@ assert text_15: result[0]==80 && result[1]==85 && result[2]==66 && result[3]==82 && result[4]==69 && result[5]==67 && result[6]==0; */
 /*@ assert readable_15: \valid_read(result+(0 .. 6)); */
 /*@ assert initialized_15: \initialized(result+(0 .. 6)); */
 result=mqttSnGetMessageName(16);
 /*@ assert pointer_16: result==mqttSnMsgTypeLabel[16]; */
 /*@ assert text_16: result[0]==80 && result[1]==85 && result[2]==66 && result[3]==82 && result[4]==69 && result[5]==76 && result[6]==0; */
 /*@ assert readable_16: \valid_read(result+(0 .. 6)); */
 /*@ assert initialized_16: \initialized(result+(0 .. 6)); */
 result=mqttSnGetMessageName(17);
 /*@ assert pointer_17: result==mqttSnMsgTypeLabel[17]; */
 /*@ assert text_17: result[0]==82 && result[1]==101 && result[2]==115 && result[3]==101 && result[4]==114 && result[5]==118 && result[6]==101 && result[7]==100 && result[8]==0; */
 /*@ assert readable_17: \valid_read(result+(0 .. 8)); */
 /*@ assert initialized_17: \initialized(result+(0 .. 8)); */
 result=mqttSnGetMessageName(18);
 /*@ assert pointer_18: result==mqttSnMsgTypeLabel[18]; */
 /*@ assert text_18: result[0]==83 && result[1]==85 && result[2]==66 && result[3]==83 && result[4]==67 && result[5]==82 && result[6]==73 && result[7]==66 && result[8]==69 && result[9]==0; */
 /*@ assert readable_18: \valid_read(result+(0 .. 9)); */
 /*@ assert initialized_18: \initialized(result+(0 .. 9)); */
 result=mqttSnGetMessageName(19);
 /*@ assert pointer_19: result==mqttSnMsgTypeLabel[19]; */
 /*@ assert text_19: result[0]==83 && result[1]==85 && result[2]==66 && result[3]==65 && result[4]==67 && result[5]==75 && result[6]==0; */
 /*@ assert readable_19: \valid_read(result+(0 .. 6)); */
 /*@ assert initialized_19: \initialized(result+(0 .. 6)); */
 result=mqttSnGetMessageName(20);
 /*@ assert pointer_20: result==mqttSnMsgTypeLabel[20]; */
 /*@ assert text_20: result[0]==85 && result[1]==78 && result[2]==83 && result[3]==85 && result[4]==66 && result[5]==83 && result[6]==67 && result[7]==82 && result[8]==73 && result[9]==66 && result[10]==69 && result[11]==0; */
 /*@ assert readable_20: \valid_read(result+(0 .. 11)); */
 /*@ assert initialized_20: \initialized(result+(0 .. 11)); */
 result=mqttSnGetMessageName(21);
 /*@ assert pointer_21: result==mqttSnMsgTypeLabel[21]; */
 /*@ assert text_21: result[0]==85 && result[1]==78 && result[2]==83 && result[3]==85 && result[4]==66 && result[5]==65 && result[6]==67 && result[7]==75 && result[8]==0; */
 /*@ assert readable_21: \valid_read(result+(0 .. 8)); */
 /*@ assert initialized_21: \initialized(result+(0 .. 8)); */
 result=mqttSnGetMessageName(22);
 /*@ assert pointer_22: result==mqttSnMsgTypeLabel[22]; */
 /*@ assert text_22: result[0]==80 && result[1]==73 && result[2]==78 && result[3]==71 && result[4]==82 && result[5]==69 && result[6]==81 && result[7]==0; */
 /*@ assert readable_22: \valid_read(result+(0 .. 7)); */
 /*@ assert initialized_22: \initialized(result+(0 .. 7)); */
 result=mqttSnGetMessageName(23);
 /*@ assert pointer_23: result==mqttSnMsgTypeLabel[23]; */
 /*@ assert text_23: result[0]==80 && result[1]==73 && result[2]==78 && result[3]==71 && result[4]==82 && result[5]==69 && result[6]==83 && result[7]==80 && result[8]==0; */
 /*@ assert readable_23: \valid_read(result+(0 .. 8)); */
 /*@ assert initialized_23: \initialized(result+(0 .. 8)); */
 result=mqttSnGetMessageName(24);
 /*@ assert pointer_24: result==mqttSnMsgTypeLabel[24]; */
 /*@ assert text_24: result[0]==68 && result[1]==73 && result[2]==83 && result[3]==67 && result[4]==79 && result[5]==78 && result[6]==78 && result[7]==69 && result[8]==67 && result[9]==84 && result[10]==0; */
 /*@ assert readable_24: \valid_read(result+(0 .. 10)); */
 /*@ assert initialized_24: \initialized(result+(0 .. 10)); */
 result=mqttSnGetMessageName(25);
 /*@ assert pointer_25: result==mqttSnMsgTypeLabel[25]; */
 /*@ assert text_25: result[0]==82 && result[1]==101 && result[2]==115 && result[3]==101 && result[4]==114 && result[5]==118 && result[6]==101 && result[7]==100 && result[8]==0; */
 /*@ assert readable_25: \valid_read(result+(0 .. 8)); */
 /*@ assert initialized_25: \initialized(result+(0 .. 8)); */
 result=mqttSnGetMessageName(26);
 /*@ assert pointer_26: result==mqttSnMsgTypeLabel[26]; */
 /*@ assert text_26: result[0]==87 && result[1]==73 && result[2]==76 && result[3]==76 && result[4]==84 && result[5]==79 && result[6]==80 && result[7]==73 && result[8]==67 && result[9]==85 && result[10]==80 && result[11]==68 && result[12]==0; */
 /*@ assert readable_26: \valid_read(result+(0 .. 12)); */
 /*@ assert initialized_26: \initialized(result+(0 .. 12)); */
 result=mqttSnGetMessageName(27);
 /*@ assert pointer_27: result==mqttSnMsgTypeLabel[27]; */
 /*@ assert text_27: result[0]==87 && result[1]==73 && result[2]==76 && result[3]==76 && result[4]==84 && result[5]==79 && result[6]==80 && result[7]==73 && result[8]==67 && result[9]==82 && result[10]==69 && result[11]==83 && result[12]==80 && result[13]==0; */
 /*@ assert readable_27: \valid_read(result+(0 .. 13)); */
 /*@ assert initialized_27: \initialized(result+(0 .. 13)); */
 result=mqttSnGetMessageName(28);
 /*@ assert pointer_28: result==mqttSnMsgTypeLabel[28]; */
 /*@ assert text_28: result[0]==87 && result[1]==73 && result[2]==76 && result[3]==76 && result[4]==77 && result[5]==83 && result[6]==71 && result[7]==85 && result[8]==80 && result[9]==68 && result[10]==0; */
 /*@ assert readable_28: \valid_read(result+(0 .. 10)); */
 /*@ assert initialized_28: \initialized(result+(0 .. 10)); */
 result=mqttSnGetMessageName(29);
 /*@ assert pointer_29: result==mqttSnMsgTypeLabel[29]; */
 /*@ assert text_29: result[0]==87 && result[1]==73 && result[2]==76 && result[3]==76 && result[4]==77 && result[5]==83 && result[6]==71 && result[7]==82 && result[8]==69 && result[9]==83 && result[10]==80 && result[11]==0; */
 /*@ assert readable_29: \valid_read(result+(0 .. 11)); */
 /*@ assert initialized_29: \initialized(result+(0 .. 11)); */
 uint16_t code=Frama_C_interval(30,65535);
 result=mqttSnGetMessageName(code);
 /*@ assert arbitrary_unknown: result[0]==85 && result[1]==110 && result[2]==107 && result[3]==110 && result[4]==111 && result[5]==119 && result[6]==110 && result[7]==0; */
 /*@ assert unknown_readable: \valid_read(result+(0 .. 7)); */
 /*@ assert unknown_initialized: \initialized(result+(0 .. 7)); */
 result=mqttSnGetMessageName(UINT16_MAX);
 /*@ assert maximum_unknown: result[0]==85 && result[1]==110 && result[2]==107 && result[3]==110 && result[4]==111 && result[5]==119 && result[6]==110 && result[7]==0; */
}
