#include "ppp/ppp.c"
#include <__fc_builtin.h>
#include <stdint.h>
_Static_assert(sizeof(size_t)==8 && sizeof(uint16_t)==2,"Reviewed x86_64 profile");
void proofEvaGeneratedEntry(void) {
 { uint8_t frame[4]={(uint8_t)(2*Frama_C_interval(0,127)),(uint8_t)Frama_C_interval(0,255),(uint8_t)Frama_C_interval(0,255),(uint8_t)Frama_C_interval(0,255)};uint16_t protocol;
 size_t n=pppParseFrameHeader(frame,0,&protocol);
 /*@ assert bounds_even_0: n<=0 && n<=4; */
 /*@ assert initialized_even_0: n>0 ==> \initialized(&protocol); */
 /*@ assert untouched_even_0: n==0 ==> !\initialized(&protocol); */
 /*@ assert exact_size_even_0: n==pppFrameHeaderSize(frame+0,0); */
 /*@ assert exact_value_even_0: n>0 ==> protocol==pppFrameHeaderValue(frame+0,0); */
 }
 { uint8_t frame[4]={(uint8_t)(2*Frama_C_interval(0,127)),(uint8_t)Frama_C_interval(0,255),(uint8_t)Frama_C_interval(0,255),(uint8_t)Frama_C_interval(0,255)};uint16_t protocol;
 size_t n=pppParseFrameHeader(frame,1,&protocol);
 /*@ assert bounds_even_1: n<=1 && n<=4; */
 /*@ assert initialized_even_1: n>0 ==> \initialized(&protocol); */
 /*@ assert untouched_even_1: n==0 ==> !\initialized(&protocol); */
 /*@ assert exact_size_even_1: n==pppFrameHeaderSize(frame+0,1); */
 /*@ assert exact_value_even_1: n>0 ==> protocol==pppFrameHeaderValue(frame+0,1); */
 }
 { uint8_t frame[4]={(uint8_t)(2*Frama_C_interval(0,127)),(uint8_t)Frama_C_interval(0,255),(uint8_t)Frama_C_interval(0,255),(uint8_t)Frama_C_interval(0,255)};uint16_t protocol;
 size_t n=pppParseFrameHeader(frame,2,&protocol);
 /*@ assert bounds_even_2: n<=2 && n<=4; */
 /*@ assert initialized_even_2: n>0 ==> \initialized(&protocol); */
 /*@ assert untouched_even_2: n==0 ==> !\initialized(&protocol); */
 /*@ assert exact_size_even_2: n==pppFrameHeaderSize(frame+0,2); */
 /*@ assert exact_value_even_2: n>0 ==> protocol==pppFrameHeaderValue(frame+0,2); */
 }
 { uint8_t frame[4]={(uint8_t)(2*Frama_C_interval(0,127)),(uint8_t)Frama_C_interval(0,255),(uint8_t)Frama_C_interval(0,255),(uint8_t)Frama_C_interval(0,255)};uint16_t protocol;
 size_t n=pppParseFrameHeader(frame,3,&protocol);
 /*@ assert bounds_even_3: n<=3 && n<=4; */
 /*@ assert initialized_even_3: n>0 ==> \initialized(&protocol); */
 /*@ assert untouched_even_3: n==0 ==> !\initialized(&protocol); */
 /*@ assert exact_size_even_3: n==pppFrameHeaderSize(frame+0,3); */
 /*@ assert exact_value_even_3: n>0 ==> protocol==pppFrameHeaderValue(frame+0,3); */
 }
 { uint8_t frame[4]={(uint8_t)(2*Frama_C_interval(0,127)),(uint8_t)Frama_C_interval(0,255),(uint8_t)Frama_C_interval(0,255),(uint8_t)Frama_C_interval(0,255)};uint16_t protocol;
 size_t n=pppParseFrameHeader(frame,4,&protocol);
 /*@ assert bounds_even_4: n<=4 && n<=4; */
 /*@ assert initialized_even_4: n>0 ==> \initialized(&protocol); */
 /*@ assert untouched_even_4: n==0 ==> !\initialized(&protocol); */
 /*@ assert exact_size_even_4: n==pppFrameHeaderSize(frame+0,4); */
 /*@ assert exact_value_even_4: n>0 ==> protocol==pppFrameHeaderValue(frame+0,4); */
 }
 { uint8_t frame[4]={(uint8_t)(2*Frama_C_interval(0,126)+1),(uint8_t)Frama_C_interval(0,255),(uint8_t)Frama_C_interval(0,255),(uint8_t)Frama_C_interval(0,255)};uint16_t protocol;
 size_t n=pppParseFrameHeader(frame,0,&protocol);
 /*@ assert bounds_odd_non_ff_0: n<=0 && n<=4; */
 /*@ assert initialized_odd_non_ff_0: n>0 ==> \initialized(&protocol); */
 /*@ assert untouched_odd_non_ff_0: n==0 ==> !\initialized(&protocol); */
 /*@ assert exact_size_odd_non_ff_0: n==pppFrameHeaderSize(frame+0,0); */
 /*@ assert exact_value_odd_non_ff_0: n>0 ==> protocol==pppFrameHeaderValue(frame+0,0); */
 }
 { uint8_t frame[4]={(uint8_t)(2*Frama_C_interval(0,126)+1),(uint8_t)Frama_C_interval(0,255),(uint8_t)Frama_C_interval(0,255),(uint8_t)Frama_C_interval(0,255)};uint16_t protocol;
 size_t n=pppParseFrameHeader(frame,1,&protocol);
 /*@ assert bounds_odd_non_ff_1: n<=1 && n<=4; */
 /*@ assert initialized_odd_non_ff_1: n>0 ==> \initialized(&protocol); */
 /*@ assert untouched_odd_non_ff_1: n==0 ==> !\initialized(&protocol); */
 /*@ assert exact_size_odd_non_ff_1: n==pppFrameHeaderSize(frame+0,1); */
 /*@ assert exact_value_odd_non_ff_1: n>0 ==> protocol==pppFrameHeaderValue(frame+0,1); */
 }
 { uint8_t frame[4]={(uint8_t)(2*Frama_C_interval(0,126)+1),(uint8_t)Frama_C_interval(0,255),(uint8_t)Frama_C_interval(0,255),(uint8_t)Frama_C_interval(0,255)};uint16_t protocol;
 size_t n=pppParseFrameHeader(frame,2,&protocol);
 /*@ assert bounds_odd_non_ff_2: n<=2 && n<=4; */
 /*@ assert initialized_odd_non_ff_2: n>0 ==> \initialized(&protocol); */
 /*@ assert untouched_odd_non_ff_2: n==0 ==> !\initialized(&protocol); */
 /*@ assert exact_size_odd_non_ff_2: n==pppFrameHeaderSize(frame+0,2); */
 /*@ assert exact_value_odd_non_ff_2: n>0 ==> protocol==pppFrameHeaderValue(frame+0,2); */
 }
 { uint8_t frame[4]={(uint8_t)(2*Frama_C_interval(0,126)+1),(uint8_t)Frama_C_interval(0,255),(uint8_t)Frama_C_interval(0,255),(uint8_t)Frama_C_interval(0,255)};uint16_t protocol;
 size_t n=pppParseFrameHeader(frame,3,&protocol);
 /*@ assert bounds_odd_non_ff_3: n<=3 && n<=4; */
 /*@ assert initialized_odd_non_ff_3: n>0 ==> \initialized(&protocol); */
 /*@ assert untouched_odd_non_ff_3: n==0 ==> !\initialized(&protocol); */
 /*@ assert exact_size_odd_non_ff_3: n==pppFrameHeaderSize(frame+0,3); */
 /*@ assert exact_value_odd_non_ff_3: n>0 ==> protocol==pppFrameHeaderValue(frame+0,3); */
 }
 { uint8_t frame[4]={(uint8_t)(2*Frama_C_interval(0,126)+1),(uint8_t)Frama_C_interval(0,255),(uint8_t)Frama_C_interval(0,255),(uint8_t)Frama_C_interval(0,255)};uint16_t protocol;
 size_t n=pppParseFrameHeader(frame,4,&protocol);
 /*@ assert bounds_odd_non_ff_4: n<=4 && n<=4; */
 /*@ assert initialized_odd_non_ff_4: n>0 ==> \initialized(&protocol); */
 /*@ assert untouched_odd_non_ff_4: n==0 ==> !\initialized(&protocol); */
 /*@ assert exact_size_odd_non_ff_4: n==pppFrameHeaderSize(frame+0,4); */
 /*@ assert exact_value_odd_non_ff_4: n>0 ==> protocol==pppFrameHeaderValue(frame+0,4); */
 }
 { uint8_t frame[4]={255,(uint8_t)Frama_C_interval(0,2),(uint8_t)Frama_C_interval(0,255),(uint8_t)Frama_C_interval(0,255)};uint16_t protocol;
 size_t n=pppParseFrameHeader(frame,0,&protocol);
 /*@ assert bounds_ff_second_low_0: n<=0 && n<=4; */
 /*@ assert initialized_ff_second_low_0: n>0 ==> \initialized(&protocol); */
 /*@ assert untouched_ff_second_low_0: n==0 ==> !\initialized(&protocol); */
 /*@ assert exact_size_ff_second_low_0: n==pppFrameHeaderSize(frame+0,0); */
 /*@ assert exact_value_ff_second_low_0: n>0 ==> protocol==pppFrameHeaderValue(frame+0,0); */
 }
 { uint8_t frame[4]={255,(uint8_t)Frama_C_interval(0,2),(uint8_t)Frama_C_interval(0,255),(uint8_t)Frama_C_interval(0,255)};uint16_t protocol;
 size_t n=pppParseFrameHeader(frame,1,&protocol);
 /*@ assert bounds_ff_second_low_1: n<=1 && n<=4; */
 /*@ assert initialized_ff_second_low_1: n>0 ==> \initialized(&protocol); */
 /*@ assert untouched_ff_second_low_1: n==0 ==> !\initialized(&protocol); */
 /*@ assert exact_size_ff_second_low_1: n==pppFrameHeaderSize(frame+0,1); */
 /*@ assert exact_value_ff_second_low_1: n>0 ==> protocol==pppFrameHeaderValue(frame+0,1); */
 }
 { uint8_t frame[4]={255,(uint8_t)Frama_C_interval(0,2),(uint8_t)Frama_C_interval(0,255),(uint8_t)Frama_C_interval(0,255)};uint16_t protocol;
 size_t n=pppParseFrameHeader(frame,2,&protocol);
 /*@ assert bounds_ff_second_low_2: n<=2 && n<=4; */
 /*@ assert initialized_ff_second_low_2: n>0 ==> \initialized(&protocol); */
 /*@ assert untouched_ff_second_low_2: n==0 ==> !\initialized(&protocol); */
 /*@ assert exact_size_ff_second_low_2: n==pppFrameHeaderSize(frame+0,2); */
 /*@ assert exact_value_ff_second_low_2: n>0 ==> protocol==pppFrameHeaderValue(frame+0,2); */
 }
 { uint8_t frame[4]={255,(uint8_t)Frama_C_interval(0,2),(uint8_t)Frama_C_interval(0,255),(uint8_t)Frama_C_interval(0,255)};uint16_t protocol;
 size_t n=pppParseFrameHeader(frame,3,&protocol);
 /*@ assert bounds_ff_second_low_3: n<=3 && n<=4; */
 /*@ assert initialized_ff_second_low_3: n>0 ==> \initialized(&protocol); */
 /*@ assert untouched_ff_second_low_3: n==0 ==> !\initialized(&protocol); */
 /*@ assert exact_size_ff_second_low_3: n==pppFrameHeaderSize(frame+0,3); */
 /*@ assert exact_value_ff_second_low_3: n>0 ==> protocol==pppFrameHeaderValue(frame+0,3); */
 }
 { uint8_t frame[4]={255,(uint8_t)Frama_C_interval(0,2),(uint8_t)Frama_C_interval(0,255),(uint8_t)Frama_C_interval(0,255)};uint16_t protocol;
 size_t n=pppParseFrameHeader(frame,4,&protocol);
 /*@ assert bounds_ff_second_low_4: n<=4 && n<=4; */
 /*@ assert initialized_ff_second_low_4: n>0 ==> \initialized(&protocol); */
 /*@ assert untouched_ff_second_low_4: n==0 ==> !\initialized(&protocol); */
 /*@ assert exact_size_ff_second_low_4: n==pppFrameHeaderSize(frame+0,4); */
 /*@ assert exact_value_ff_second_low_4: n>0 ==> protocol==pppFrameHeaderValue(frame+0,4); */
 }
 { uint8_t frame[4]={255,(uint8_t)Frama_C_interval(4,255),(uint8_t)Frama_C_interval(0,255),(uint8_t)Frama_C_interval(0,255)};uint16_t protocol;
 size_t n=pppParseFrameHeader(frame,0,&protocol);
 /*@ assert bounds_ff_second_high_0: n<=0 && n<=4; */
 /*@ assert initialized_ff_second_high_0: n>0 ==> \initialized(&protocol); */
 /*@ assert untouched_ff_second_high_0: n==0 ==> !\initialized(&protocol); */
 /*@ assert exact_size_ff_second_high_0: n==pppFrameHeaderSize(frame+0,0); */
 /*@ assert exact_value_ff_second_high_0: n>0 ==> protocol==pppFrameHeaderValue(frame+0,0); */
 }
 { uint8_t frame[4]={255,(uint8_t)Frama_C_interval(4,255),(uint8_t)Frama_C_interval(0,255),(uint8_t)Frama_C_interval(0,255)};uint16_t protocol;
 size_t n=pppParseFrameHeader(frame,1,&protocol);
 /*@ assert bounds_ff_second_high_1: n<=1 && n<=4; */
 /*@ assert initialized_ff_second_high_1: n>0 ==> \initialized(&protocol); */
 /*@ assert untouched_ff_second_high_1: n==0 ==> !\initialized(&protocol); */
 /*@ assert exact_size_ff_second_high_1: n==pppFrameHeaderSize(frame+0,1); */
 /*@ assert exact_value_ff_second_high_1: n>0 ==> protocol==pppFrameHeaderValue(frame+0,1); */
 }
 { uint8_t frame[4]={255,(uint8_t)Frama_C_interval(4,255),(uint8_t)Frama_C_interval(0,255),(uint8_t)Frama_C_interval(0,255)};uint16_t protocol;
 size_t n=pppParseFrameHeader(frame,2,&protocol);
 /*@ assert bounds_ff_second_high_2: n<=2 && n<=4; */
 /*@ assert initialized_ff_second_high_2: n>0 ==> \initialized(&protocol); */
 /*@ assert untouched_ff_second_high_2: n==0 ==> !\initialized(&protocol); */
 /*@ assert exact_size_ff_second_high_2: n==pppFrameHeaderSize(frame+0,2); */
 /*@ assert exact_value_ff_second_high_2: n>0 ==> protocol==pppFrameHeaderValue(frame+0,2); */
 }
 { uint8_t frame[4]={255,(uint8_t)Frama_C_interval(4,255),(uint8_t)Frama_C_interval(0,255),(uint8_t)Frama_C_interval(0,255)};uint16_t protocol;
 size_t n=pppParseFrameHeader(frame,3,&protocol);
 /*@ assert bounds_ff_second_high_3: n<=3 && n<=4; */
 /*@ assert initialized_ff_second_high_3: n>0 ==> \initialized(&protocol); */
 /*@ assert untouched_ff_second_high_3: n==0 ==> !\initialized(&protocol); */
 /*@ assert exact_size_ff_second_high_3: n==pppFrameHeaderSize(frame+0,3); */
 /*@ assert exact_value_ff_second_high_3: n>0 ==> protocol==pppFrameHeaderValue(frame+0,3); */
 }
 { uint8_t frame[4]={255,(uint8_t)Frama_C_interval(4,255),(uint8_t)Frama_C_interval(0,255),(uint8_t)Frama_C_interval(0,255)};uint16_t protocol;
 size_t n=pppParseFrameHeader(frame,4,&protocol);
 /*@ assert bounds_ff_second_high_4: n<=4 && n<=4; */
 /*@ assert initialized_ff_second_high_4: n>0 ==> \initialized(&protocol); */
 /*@ assert untouched_ff_second_high_4: n==0 ==> !\initialized(&protocol); */
 /*@ assert exact_size_ff_second_high_4: n==pppFrameHeaderSize(frame+0,4); */
 /*@ assert exact_value_ff_second_high_4: n>0 ==> protocol==pppFrameHeaderValue(frame+0,4); */
 }
 { uint8_t frame[4]={255,3,(uint8_t)(2*Frama_C_interval(0,127)+1),(uint8_t)Frama_C_interval(0,255)};uint16_t protocol;
 size_t n=pppParseFrameHeader(frame,0,&protocol);
 /*@ assert bounds_prefix_odd_0: n<=0 && n<=4; */
 /*@ assert initialized_prefix_odd_0: n>0 ==> \initialized(&protocol); */
 /*@ assert untouched_prefix_odd_0: n==0 ==> !\initialized(&protocol); */
 /*@ assert exact_size_prefix_odd_0: n==pppFrameHeaderSize(frame+0,0); */
 /*@ assert exact_value_prefix_odd_0: n>0 ==> protocol==pppFrameHeaderValue(frame+0,0); */
 }
 { uint8_t frame[4]={255,3,(uint8_t)(2*Frama_C_interval(0,127)+1),(uint8_t)Frama_C_interval(0,255)};uint16_t protocol;
 size_t n=pppParseFrameHeader(frame,1,&protocol);
 /*@ assert bounds_prefix_odd_1: n<=1 && n<=4; */
 /*@ assert initialized_prefix_odd_1: n>0 ==> \initialized(&protocol); */
 /*@ assert untouched_prefix_odd_1: n==0 ==> !\initialized(&protocol); */
 /*@ assert exact_size_prefix_odd_1: n==pppFrameHeaderSize(frame+0,1); */
 /*@ assert exact_value_prefix_odd_1: n>0 ==> protocol==pppFrameHeaderValue(frame+0,1); */
 }
 { uint8_t frame[4]={255,3,(uint8_t)(2*Frama_C_interval(0,127)+1),(uint8_t)Frama_C_interval(0,255)};uint16_t protocol;
 size_t n=pppParseFrameHeader(frame,2,&protocol);
 /*@ assert bounds_prefix_odd_2: n<=2 && n<=4; */
 /*@ assert initialized_prefix_odd_2: n>0 ==> \initialized(&protocol); */
 /*@ assert untouched_prefix_odd_2: n==0 ==> !\initialized(&protocol); */
 /*@ assert exact_size_prefix_odd_2: n==pppFrameHeaderSize(frame+0,2); */
 /*@ assert exact_value_prefix_odd_2: n>0 ==> protocol==pppFrameHeaderValue(frame+0,2); */
 }
 { uint8_t frame[4]={255,3,(uint8_t)(2*Frama_C_interval(0,127)+1),(uint8_t)Frama_C_interval(0,255)};uint16_t protocol;
 size_t n=pppParseFrameHeader(frame,3,&protocol);
 /*@ assert bounds_prefix_odd_3: n<=3 && n<=4; */
 /*@ assert initialized_prefix_odd_3: n>0 ==> \initialized(&protocol); */
 /*@ assert untouched_prefix_odd_3: n==0 ==> !\initialized(&protocol); */
 /*@ assert exact_size_prefix_odd_3: n==pppFrameHeaderSize(frame+0,3); */
 /*@ assert exact_value_prefix_odd_3: n>0 ==> protocol==pppFrameHeaderValue(frame+0,3); */
 }
 { uint8_t frame[4]={255,3,(uint8_t)(2*Frama_C_interval(0,127)+1),(uint8_t)Frama_C_interval(0,255)};uint16_t protocol;
 size_t n=pppParseFrameHeader(frame,4,&protocol);
 /*@ assert bounds_prefix_odd_4: n<=4 && n<=4; */
 /*@ assert initialized_prefix_odd_4: n>0 ==> \initialized(&protocol); */
 /*@ assert untouched_prefix_odd_4: n==0 ==> !\initialized(&protocol); */
 /*@ assert exact_size_prefix_odd_4: n==pppFrameHeaderSize(frame+0,4); */
 /*@ assert exact_value_prefix_odd_4: n>0 ==> protocol==pppFrameHeaderValue(frame+0,4); */
 }
 { uint8_t frame[4]={255,3,(uint8_t)(2*Frama_C_interval(0,127)),(uint8_t)Frama_C_interval(0,255)};uint16_t protocol;
 size_t n=pppParseFrameHeader(frame,0,&protocol);
 /*@ assert bounds_prefix_even_0: n<=0 && n<=4; */
 /*@ assert initialized_prefix_even_0: n>0 ==> \initialized(&protocol); */
 /*@ assert untouched_prefix_even_0: n==0 ==> !\initialized(&protocol); */
 /*@ assert exact_size_prefix_even_0: n==pppFrameHeaderSize(frame+0,0); */
 /*@ assert exact_value_prefix_even_0: n>0 ==> protocol==pppFrameHeaderValue(frame+0,0); */
 }
 { uint8_t frame[4]={255,3,(uint8_t)(2*Frama_C_interval(0,127)),(uint8_t)Frama_C_interval(0,255)};uint16_t protocol;
 size_t n=pppParseFrameHeader(frame,1,&protocol);
 /*@ assert bounds_prefix_even_1: n<=1 && n<=4; */
 /*@ assert initialized_prefix_even_1: n>0 ==> \initialized(&protocol); */
 /*@ assert untouched_prefix_even_1: n==0 ==> !\initialized(&protocol); */
 /*@ assert exact_size_prefix_even_1: n==pppFrameHeaderSize(frame+0,1); */
 /*@ assert exact_value_prefix_even_1: n>0 ==> protocol==pppFrameHeaderValue(frame+0,1); */
 }
 { uint8_t frame[4]={255,3,(uint8_t)(2*Frama_C_interval(0,127)),(uint8_t)Frama_C_interval(0,255)};uint16_t protocol;
 size_t n=pppParseFrameHeader(frame,2,&protocol);
 /*@ assert bounds_prefix_even_2: n<=2 && n<=4; */
 /*@ assert initialized_prefix_even_2: n>0 ==> \initialized(&protocol); */
 /*@ assert untouched_prefix_even_2: n==0 ==> !\initialized(&protocol); */
 /*@ assert exact_size_prefix_even_2: n==pppFrameHeaderSize(frame+0,2); */
 /*@ assert exact_value_prefix_even_2: n>0 ==> protocol==pppFrameHeaderValue(frame+0,2); */
 }
 { uint8_t frame[4]={255,3,(uint8_t)(2*Frama_C_interval(0,127)),(uint8_t)Frama_C_interval(0,255)};uint16_t protocol;
 size_t n=pppParseFrameHeader(frame,3,&protocol);
 /*@ assert bounds_prefix_even_3: n<=3 && n<=4; */
 /*@ assert initialized_prefix_even_3: n>0 ==> \initialized(&protocol); */
 /*@ assert untouched_prefix_even_3: n==0 ==> !\initialized(&protocol); */
 /*@ assert exact_size_prefix_even_3: n==pppFrameHeaderSize(frame+0,3); */
 /*@ assert exact_value_prefix_even_3: n>0 ==> protocol==pppFrameHeaderValue(frame+0,3); */
 }
 { uint8_t frame[4]={255,3,(uint8_t)(2*Frama_C_interval(0,127)),(uint8_t)Frama_C_interval(0,255)};uint16_t protocol;
 size_t n=pppParseFrameHeader(frame,4,&protocol);
 /*@ assert bounds_prefix_even_4: n<=4 && n<=4; */
 /*@ assert initialized_prefix_even_4: n>0 ==> \initialized(&protocol); */
 /*@ assert untouched_prefix_even_4: n==0 ==> !\initialized(&protocol); */
 /*@ assert exact_size_prefix_even_4: n==pppFrameHeaderSize(frame+0,4); */
 /*@ assert exact_value_prefix_even_4: n>0 ==> protocol==pppFrameHeaderValue(frame+0,4); */
 }
 size_t n=pppParseFrameHeader(NULL,0,NULL);
 /*@ assert empty: n==0; */
 uint8_t incomplete[3]={255,3,0};const uint16_t readonly=42;
 n=pppParseFrameHeader(incomplete,2,(uint16_t *)&readonly);
 /*@ assert readonly_short: n==0 && readonly==42; */
 n=pppParseFrameHeader(incomplete,3,NULL);
 /*@ assert null_short: n==0; */
 uint8_t compressed[1]={33};uint16_t protocol;
 n=pppParseFrameHeader(compressed,SIZE_MAX,&protocol);
 /*@ assert compressed_large: n==1 && protocol==33; */
 uint8_t ordinary[2]={2,0};
 n=pppParseFrameHeader(ordinary,2,&protocol);
 /*@ assert even_second: n==2 && protocol==512; */
 uint16_t alias=0;uint8_t *alias_bytes=(uint8_t *)&alias;alias_bytes[0]=2;alias_bytes[1]=0;
 n=pppParseFrameHeader(alias_bytes,2,&alias);
 /*@ assert alias_result: n==2 && alias==512 && alias_bytes[0]==0; */
}
