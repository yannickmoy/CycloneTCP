#include "date_time.h"
/*@ requires \valid(date); terminates \true; exits \false; assigns *date \from t; ensures \initialized(date);
    ensures 1 <= date->month <= 12; ensures 1 <= date->day <= 31; ensures date->hours <= 23 && date->minutes <= 59 && date->seconds <= 59; */
void convertUnixTimeToDate(time_t t, DateTime *date);
