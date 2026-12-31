#include "core/net.h"
#include "ntp/ntp_debug.h"
void structuralZero(void){ntpDumpNtsAeadExtension(NULL,0);}
void structuralSeven(void){ntpDumpNtsAeadExtension(NULL,7);}
void structuralInvalidNonce(void){NtpNtsAeadExtension x;x.nonceLength=HTONS(1);x.ciphertextLength=0;ntpDumpNtsAeadExtension(&x,8);}
void structuralMaxLengths(void){NtpNtsAeadExtension x;x.nonceLength=HTONS(65535);x.ciphertextLength=HTONS(65535);ntpDumpNtsAeadExtension(&x,8);}
void structuralEmpty(void){NtpNtsAeadExtension x;x.nonceLength=0;x.ciphertextLength=0;ntpDumpNtsAeadExtension(&x,8);}
void structuralSparsePayload(void){uint8_t b[11];b[4]=0;b[5]=1;b[6]=0;b[7]=2;b[8]=0xA1;b[9]=0xB2;b[10]=0xC3;ntpDumpNtsAeadExtension((NtpNtsAeadExtension*)b,11);}
void structuralUnusedTail(void){uint8_t b[16];b[4]=0;b[5]=1;b[6]=0;b[7]=2;b[8]=0xA1;b[9]=0xB2;b[10]=0xC3;ntpDumpNtsAeadExtension((NtpNtsAeadExtension*)b,16);}
void structuralArgumentBeyondStorage(void){uint8_t b[11];b[4]=0;b[5]=1;b[6]=0;b[7]=2;b[8]=0xA1;b[9]=0xB2;b[10]=0xC3;ntpDumpNtsAeadExtension((NtpNtsAeadExtension*)b,16);}
void structuralHugeArgument(void){NtpNtsAeadExtension x;x.nonceLength=0;x.ciphertextLength=0;ntpDumpNtsAeadExtension(&x,(size_t)-1);}
void structuralReadonly(void){static const NtpNtsAeadExtension x={0xA5A5,0xA5A5,0,0};ntpDumpNtsAeadExtension(&x,8);}
void actualExtensionShort(void){NtpExtension x;x.fieldType=HTONS(0x0404);ntpDumpExtension(&x,4);}
void actualExtensionInvalid(void){NtpNtsAeadExtension x;x.fieldType=HTONS(0x0404);x.nonceLength=HTONS(1);x.ciphertextLength=0;ntpDumpExtension((NtpExtension*)&x,8);}
void missingStructuralObject(void){ntpDumpNtsAeadExtension(NULL,8);}
void missingStructuralLengths(void){NtpNtsAeadExtension x;ntpDumpNtsAeadExtension(&x,8);}
void missingCipherLength(void){NtpNtsAeadExtension x;x.nonceLength=0;ntpDumpNtsAeadExtension(&x,8);}
void missingStructuralPayload(void){NtpNtsAeadExtension x;x.nonceLength=HTONS(1);x.ciphertextLength=0;ntpDumpNtsAeadExtension(&x,9);}
void falseStructuralShort(void){ntpDumpNtsAeadExtension(NULL,7);/*@ assert negative_post: \false; */}
void falseStructuralEmpty(void){NtpNtsAeadExtension x;x.nonceLength=0;x.ciphertextLength=0;ntpDumpNtsAeadExtension(&x,8);/*@ assert negative_post: \false; */}
void falseStructuralInvalid(void){NtpNtsAeadExtension x;x.nonceLength=HTONS(1);x.ciphertextLength=0;ntpDumpNtsAeadExtension(&x,8);/*@ assert negative_post: \false; */}
