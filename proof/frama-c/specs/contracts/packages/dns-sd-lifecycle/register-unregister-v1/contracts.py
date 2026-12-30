"""Guarded early frames and explicit incomplete ordinary helper/string domains."""
from pathlib import Path
import argparse,json,hashlib

def register(im,sm,mm):
 present=r'(context != \null && instanceName != \null && serviceName != \null && metadata != \null)'
 indexed=f'({present} && index < context->numServices)'
 second=f'({indexed} && strlen(instanceName) <= {im})'
 ordinary=f'({second} && strlen(serviceName) <= {sm})'
 slot=r'context->services[index]'
 idle=f'({ordinary} && ({slot}.instanceName[0] == 0 || ({slot}.instanceName[0] != 0 && {slot}.serviceName[0] == 0)))'
 common=rf'''indirect: context, indirect: index, indirect: instanceName, indirect: serviceName, indirect: metadata, indirect: context->numServices'''
 return rf'''function dnsSdResponderRegisterService:
  contract:
    requires count_readable: {present} ==> \valid_read(&context->numServices);
    requires count_initialized: {present} ==> \initialized(&context->numServices);
    requires instance_string: {indexed} ==> valid_read_string(instanceName);
    requires instance_initialized: {indexed} ==> \initialized(instanceName + (0 .. strlen(instanceName)));
    requires service_string: {second} ==> valid_read_string(serviceName);
    requires service_initialized: {second} ==> \initialized(serviceName + (0 .. strlen(serviceName)));
    requires context_helper_domain: {ordinary} ==> \valid_read(context);
    requires network_initialized: {ordinary} ==> \initialized(&context->netContext);
    requires network_helper_domain: {ordinary} ==> \valid_read(context->netContext);
    requires list_initialized: {ordinary} ==> \initialized(&context->services);
    requires array_helper_domain: {ordinary} ==> \valid(context->services + (0 .. context->numServices-1));
    requires array_preserves_controls: {ordinary} ==> \separated(&context->numServices, &context->services, context->services + (0 .. context->numServices-1));
    requires array_preserves_network: {ordinary} ==> \separated(&context->netContext, context->services + (0 .. context->numServices-1));
    requires old_instance_initialized: {ordinary} ==> \initialized(&{slot}.instanceName[0]);
    requires old_service_initialized: {ordinary} && {slot}.instanceName[0] != 0 ==> \initialized(&{slot}.serviceName[0]);
    terminates !{present} || ({present} && index >= context->numServices);
    exits \true;
    ensures result_set: \result == NO_ERROR || \result == ERROR_INVALID_PARAMETER || \result == ERROR_INVALID_LENGTH;
    behavior bad_argument:
      assumes !{present};
      assigns \result \from indirect: context, indirect: instanceName, indirect: serviceName, indirect: metadata;
      ensures invalid: \result == ERROR_INVALID_PARAMETER;
    behavior bad_index:
      assumes {present} && index >= context->numServices;
      assigns \result \from {common};
      ensures invalid: \result == ERROR_INVALID_PARAMETER;
    behavior long_instance:
      assumes {indexed} && strlen(instanceName) > {im};
      assigns \result \from {common}, indirect: instanceName[0 .. strlen(instanceName)];
      ensures invalid_length: \result == ERROR_INVALID_LENGTH;
    behavior long_service:
      assumes {second} && strlen(serviceName) > {sm};
      assigns \result \from {common}, indirect: instanceName[0 .. strlen(instanceName)], indirect: serviceName[0 .. strlen(serviceName)];
      ensures invalid_length: \result == ERROR_INVALID_LENGTH;
    behavior ordinary:
      assumes {ordinary};
      ensures success: \result == NO_ERROR;
    behavior inactive_slot:
      assumes {idle};
      assigns \result, context->services[0 .. context->numServices-1].state, {slot}.instanceName[0 .. {im}], {slot}.serviceName[0 .. {sm}], {slot}.priority, {slot}.weight, {slot}.port, {slot}.metadata[0 .. {mm}-1], {slot}.metadataLen;
      ensures scalar_fields: \old(context->services)[index].priority == priority && \old(context->services)[index].weight == weight && \old(context->services)[index].port == port;
      ensures metadata_size: 1 <= \old(context->services)[index].metadataLen <= {mm};
      ensures metadata_size_initialized: \initialized(&\old(context->services)[index].metadataLen);
      ensures reset_states: \forall integer j; 0 <= j < \old(context->numServices) ==> \old(context->services)[j].state == MDNS_STATE_INIT;
      ensures state_initialization: \forall integer j; 0 <= j < \old(context->numServices) ==> \initialized(&\old(context->services)[j].state);
    complete behaviors bad_argument, bad_index, long_instance, long_service, ordinary;
    disjoint behaviors bad_argument, bad_index, long_instance, long_service, ordinary;
'''

def unregister():
 indexed=r'(context != \null && index < context->numServices)'
 slot='context->services[index]'
 idle=f'({indexed} && ({slot}.instanceName[0] == 0 || ({slot}.instanceName[0] != 0 && {slot}.serviceName[0] == 0)))'
 return rf'''function dnsSdResponderUnregisterService:
  contract:
    requires count_readable: context != \null ==> \valid_read(&context->numServices);
    requires count_initialized: context != \null ==> \initialized(&context->numServices);
    requires network_readable: {indexed} ==> \valid_read(&context->netContext);
    requires network_initialized: {indexed} ==> \initialized(&context->netContext);
    requires network_helper_domain: {indexed} ==> \valid_read(context->netContext);
    requires list_readable: {indexed} ==> \valid_read(&context->services);
    requires list_initialized: {indexed} ==> \initialized(&context->services);
    requires instance_first_writable: {indexed} ==> \valid(&{slot}.instanceName[0]);
    requires service_first_writable: {indexed} ==> \valid(&{slot}.serviceName[0]);
    requires instance_first_initialized: {indexed} ==> \initialized(&{slot}.instanceName[0]);
    requires service_first_initialized: {indexed} && {slot}.instanceName[0] != 0 ==> \initialized(&{slot}.serviceName[0]);
    requires first_bytes_preserve_network: {indexed} ==> \separated(&{slot}.instanceName[0], &{slot}.serviceName[0], &context->netContext);
    terminates context == \null || (context != \null && index >= context->numServices) || {idle};
    exits \true;
    ensures result_set: \result == NO_ERROR || \result == ERROR_INVALID_PARAMETER;
    behavior absent:
      assumes context == \null;
      assigns \result \from indirect: context;
      ensures invalid: \result == ERROR_INVALID_PARAMETER;
    behavior bad_index:
      assumes context != \null && index >= context->numServices;
      assigns \result \from indirect: context, indirect: index, indirect: context->numServices;
      ensures invalid: \result == ERROR_INVALID_PARAMETER;
    behavior ordinary:
      assumes {indexed};
      ensures success: \result == NO_ERROR;
      ensures removed: \old(context->services)[index].instanceName[0] == 0 && \old(context->services)[index].serviceName[0] == 0;
      ensures first_bytes_initialized: \initialized(&\old(context->services)[index].instanceName[0]) && \initialized(&\old(context->services)[index].serviceName[0]);
    behavior inactive_slot:
      assumes {idle};
      assigns context->services[index].instanceName[0], context->services[index].serviceName[0] \from indirect: context, indirect: index, indirect: context->numServices, indirect: context->services, indirect: context->netContext, indirect: context->services[index].instanceName[0], indirect: context->services[index].serviceName[0];
      assigns \result \from indirect: context, indirect: index, indirect: context->numServices, indirect: context->services, indirect: context->netContext, indirect: context->services[index].instanceName[0], indirect: context->services[index].serviceName[0];
    complete behaviors absent, bad_index, ordinary;
    disjoint behaviors absent, bad_index, ordinary;
'''

if __name__=='__main__':
 p=argparse.ArgumentParser()
 p.add_argument('--profile',type=Path,required=True)
 p.add_argument('--out',type=Path,required=True)
 p.add_argument('--mutex',type=Path,required=True)
 a=p.parse_args()
 d=json.loads(a.profile.read_text());m=d['macros']
 im=int(m['DNS_SD_MAX_INSTANCE_NAME_LEN']);sm=int(m['DNS_SD_MAX_SERVICE_NAME_LEN']);mm=int(m['DNS_SD_MAX_METADATA_LEN'])
 assert (im,sm,mm)==(32,32,128)
 a.out.mkdir(exist_ok=True)
 for name,text in [('register.acsl',register(im,sm,mm)),('unregister.acsl',unregister())]:
  q=a.out/name;assert not q.exists();q.write_text(text)
 q=a.out/'lifecycle.acsl';assert not q.exists()
 q.write_text((a.out/'register.acsl').read_text()+'\n'+(a.out/'unregister.acsl').read_text()+'\n'+a.mutex.read_text())
 q=a.out/'PROFILE_BINDING.json';assert not q.exists()
 q.write_text(json.dumps({'profile':str(a.profile),'sha256':hashlib.sha256(a.profile.read_bytes()).hexdigest(),'constants':[im,sm,mm],'mutex_source':str(a.mutex),'mutex_sha256':hashlib.sha256(a.mutex.read_bytes()).hexdigest(),'scope':'Measured profile literals, no raw macro imports. Interface is incomplete on ordinary Goodbye/string/metadata paths; exact helper contracts must be checked afresh.','reviewed':False,'accepted':False,'certified':False},indent=2)+'\n')
