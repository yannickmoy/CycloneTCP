#include "core/net.h"
#include "dns_sd/dns_sd_responder.h"
#include "dns_sd/dns_sd_responder_misc.h"
#define BASE(N) NetContext n; DnsSdResponderContext c; DnsSdResponderService s[N]; c.netContext=&n;c.numServices=(N);c.services=s;s[0].instanceName[0]=0
#define REG(M) dnsSdResponderRegisterService(&c,0,"Node","_test._tcp",1,2,80,(M))
void nullRegister(void){error_t e=dnsSdResponderRegisterService(NULL,0,NULL,NULL,0,0,0,NULL);/*@ assert e==ERROR_INVALID_PARAMETER; */}
void nullInstance(void){DnsSdResponderContext c;char u;error_t e=dnsSdResponderRegisterService(&c,0,NULL,&u,0,0,0,&u);/*@ assert e==ERROR_INVALID_PARAMETER; */}
void nullService(void){DnsSdResponderContext c;char u;error_t e=dnsSdResponderRegisterService(&c,0,&u,NULL,0,0,0,&u);/*@ assert e==ERROR_INVALID_PARAMETER; */}
void nullMetadata(void){DnsSdResponderContext c;char u;error_t e=dnsSdResponderRegisterService(&c,0,&u,&u,0,0,0,NULL);/*@ assert e==ERROR_INVALID_PARAMETER; */}
void indexRegister(void){DnsSdResponderContext c;char u;c.numServices=0;error_t e=dnsSdResponderRegisterService(&c,0,&u,&u,0,0,0,&u);/*@ assert e==ERROR_INVALID_PARAMETER; */}
void longInstance(void){DnsSdResponderContext c;char u;c.numServices=1;error_t e=dnsSdResponderRegisterService(&c,0,"xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx",&u,0,0,0,&u);/*@ assert e==ERROR_INVALID_LENGTH; */}
void longService(void){DnsSdResponderContext c;char u;c.numServices=1;error_t e=dnsSdResponderRegisterService(&c,0,"A","xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx",0,0,0,&u);/*@ assert e==ERROR_INVALID_LENGTH; */}
void emptyRegister(void){BASE(1);error_t e=REG("");/*@ assert e==NO_ERROR; */ /*@ assert s[0].metadataLen==1 && s[0].metadata[0]==0; */ /*@ assert s[0].state==MDNS_STATE_INIT; */}
void twoRegister(void){BASE(2);error_t e=REG("a=b;c=d");/*@ assert e==NO_ERROR; */ /*@ assert s[0].metadataLen==8 && s[0].metadata[0]==3 && s[0].metadata[4]==3; */ /*@ assert s[0].state==MDNS_STATE_INIT && s[1].state==MDNS_STATE_INIT; */}
void trailingMetadata(void){BASE(1);error_t e=REG("abc;");/*@ assert e==NO_ERROR; */ /*@ assert s[0].metadataLen==5 && s[0].metadata[4]==0; */}
void capacityPrefix(void){BASE(1);char m[129]=";;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;";error_t e=REG(m);/*@ assert e==NO_ERROR; */ /*@ assert s[0].metadataLen==128; */}
void rejectedSegment(void){BASE(1);error_t e=REG("xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx");/*@ assert e==NO_ERROR; */ /*@ assert s[0].metadataLen==1 && s[0].metadata[0]==0; */}
void nameOrderAlias(void){BASE(1);error_t e=dnsSdResponderRegisterService(&c,0,"N",s[0].instanceName,1,2,80,"");/*@ assert e==NO_ERROR; */ /*@ assert s[0].instanceName[0]=='N' && s[0].serviceName[0]=='N' && s[0].serviceName[1]==0; */}
void nameConsumedAlias(void){BASE(1);s[0].serviceName[0]='O';s[0].serviceName[1]=0;error_t e=dnsSdResponderRegisterService(&c,0,s[0].serviceName,"N",1,2,80,"");/*@ assert e==NO_ERROR; */ /*@ assert s[0].instanceName[0]=='O' && s[0].serviceName[0]=='N'; */}
void metadataAlias(void){BASE(1);s[0].metadata[0]='a';s[0].metadata[1]=';';s[0].metadata[2]='b';s[0].metadata[3]=0;s[0].metadata[4]=0;error_t e=REG((char *)s[0].metadata);/*@ assert e==NO_ERROR; */ /*@ assert s[0].metadataLen==5 && s[0].metadata[0]==1 && s[0].metadata[1]==1 && s[0].metadata[2]==1 && s[0].metadata[3]==1 && s[0].metadata[4]==0; */}
void badOldNameRegister(void){BASE(1);s[0].instanceName[0]='A';s[0].instanceName[1]=0;s[0].serviceName[0]='.';s[0].serviceName[1]=0;s[0].context=&c;c.interface=NULL;error_t e=REG("");/*@ assert e==NO_ERROR; */}
void nullUnregister(void){error_t e=dnsSdResponderUnregisterService(NULL,0);/*@ assert e==ERROR_INVALID_PARAMETER; */}
void indexUnregister(void){DnsSdResponderContext c;c.numServices=0;error_t e=dnsSdResponderUnregisterService(&c,0);/*@ assert e==ERROR_INVALID_PARAMETER; */}
void sparseUnregister(void){BASE(1);error_t e=dnsSdResponderUnregisterService(&c,0);/*@ assert e==NO_ERROR; */ /*@ assert s[0].instanceName[0]==0 && s[0].serviceName[0]==0; */}
void secondEmptyUnregister(void){BASE(1);s[0].instanceName[0]='A';s[0].serviceName[0]=0;error_t e=dnsSdResponderUnregisterService(&c,0);/*@ assert e==NO_ERROR; */ /*@ assert s[0].instanceName[0]==0 && s[0].serviceName[0]==0; */}
void badOldNameUnregister(void){BASE(1);s[0].instanceName[0]='A';s[0].instanceName[1]=0;s[0].serviceName[0]='.';s[0].serviceName[1]=0;s[0].context=&c;c.interface=NULL;error_t e=dnsSdResponderUnregisterService(&c,0);/*@ assert e==NO_ERROR; */}
void missingCountRegister(void){DnsSdResponderContext c;dnsSdResponderRegisterService(&c,0,"A","_x",0,0,0,"");}
void missingCountUnregister(void){DnsSdResponderContext c;dnsSdResponderUnregisterService(&c,0);}
void missingOldFirst(void){NetContext n;DnsSdResponderContext c;DnsSdResponderService s;c.netContext=&n;c.numServices=1;c.services=&s;dnsSdResponderUnregisterService(&c,0);}
void missingOldSecond(void){BASE(1);s[0].instanceName[0]='A';dnsSdResponderUnregisterService(&c,0);}
void nullNetwork(void){BASE(1);c.netContext=NULL;REG("");}
void nullList(void){BASE(1);c.services=NULL;dnsSdResponderUnregisterService(&c,0);}
void sourceUninitialized(void){DnsSdResponderContext c;char u;c.numServices=1;dnsSdResponderRegisterService(&c,0,&u,"_x",0,0,0,"");}
void metadataUninitialized(void){BASE(1);char u;REG(&u);}
void strcpyOverlap(void){BASE(1);s[0].instanceName[0]='A';s[0].instanceName[1]=0;s[0].serviceName[0]=0;dnsSdResponderRegisterService(&c,0,s[0].instanceName,"_x",0,0,0,"");}
void sparseCycle(void){BASE(1);REG("");dnsSdResponderUnregisterService(&c,0);}
void registerThenUnregister(void){NetContext n={0};NetInterface ni={0};MdnsResponderContext mr={0};DnsSdResponderContext c;DnsSdResponderService s[1];n.interfaces=&ni;n.numInterfaces=1;ni.netContext=&n;ni.linkState=FALSE;ni.mdnsResponderContext=&mr;mr.hostname[0]='n';mr.hostname[1]=0;c.netContext=&n;c.interface=&ni;c.numServices=1;c.services=s;s[0].context=&c;s[0].instanceName[0]=0;REG("");dnsSdResponderUnregisterService(&c,0);/*@ assert s[0].instanceName[0]==0 && s[0].serviceName[0]==0; */}
void falseRegister(void){error_t e=dnsSdResponderRegisterService(NULL,0,NULL,NULL,0,0,0,NULL);/*@ assert negative_post: e==NO_ERROR; */}
void falseUnregister(void){error_t e=dnsSdResponderUnregisterService(NULL,0);/*@ assert negative_post: e==NO_ERROR; */}
void falseMetadata(void){BASE(1);REG("");/*@ assert negative_post: s[0].metadataLen==0; */}
void falseClear(void){BASE(1);dnsSdResponderUnregisterService(&c,0);/*@ assert negative_post: s[0].serviceName[0]!=0; */}
void falseMutex(void){osReleaseMutex(NULL);/*@ assert negative_post: \false; */}
