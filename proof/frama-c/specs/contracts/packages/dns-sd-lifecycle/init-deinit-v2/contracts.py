"""Concrete no-RTOS, trace-inactive candidates; no input/model bridge."""
from pathlib import Path
HERE = Path(__file__).resolve().parent
nonnull = r'context != \null && settings != \null'
iface = nonnull + r' && settings->interface != \null'
services = iface + r' && settings->services != \null'
ready = services + r' && settings->numServices > 0'
init = ['function dnsSdResponderInit:', '  contract:']
def add(s):
    init.append('    ' + s)
def req(label, guard, claim):
    add('requires ' + label + ': (' + guard + ') ==> (' + claim + ');')
req('interface_readable', nonnull, r'\valid_read(&settings->interface)')
req('interface_initialized', nonnull, r'\initialized(&settings->interface)')
req('services_readable', iface, r'\valid_read(&settings->services)')
req('services_initialized', iface, r'\initialized(&settings->services)')
req('count_readable', services, r'\valid_read(&settings->numServices)')
req('count_initialized', services, r'\initialized(&settings->numServices)')
req('context_writable', ready, r'\valid(context)')
req('service_array_writable', ready, r'\valid(settings->services + (0 .. settings->numServices - 1))')
for field in ('numAnnouncements', 'ttl', 'stateChangeEvent'):
    req(field + '_readable', ready, r'\valid_read(&settings->' + field + ')')
    req(field + '_initialized', ready, r'\initialized(&settings->' + field + ')')
req('network_pointer_readable', ready, r'\valid_read(&settings->interface->netContext)')
req('network_pointer_initialized', ready, r'\initialized(&settings->interface->netContext)')
req('network_helper_domain', ready, r'\valid_read(settings->interface->netContext)')
req('attachment_writable', ready, r'\valid(&settings->interface->dnsSdResponderContext)')
for field in ('interface', 'numServices', 'services', 'numAnnouncements', 'ttl', 'stateChangeEvent'):
    req('context_separated_' + field, ready, r'\separated(context, &settings->' + field + ')')
req('context_separated_network_pointer', ready, r'\separated(context, &settings->interface->netContext)')
req('context_separated_services', ready, r'\separated(context, settings->services + (0 .. settings->numServices - 1))')
req('context_separated_attachment', ready, r'\separated(context, &settings->interface->dnsSdResponderContext)')
req('services_separated_attachment', ready, r'\separated(settings->services + (0 .. settings->numServices - 1), &settings->interface->dnsSdResponderContext)')
add(r'terminates \true;')
add(r'exits \false;')
add(r'ensures status_set: \result == NO_ERROR || \result == ERROR_INVALID_PARAMETER;')
for name, guard in [
    ('null_args', r'context == \null || settings == \null'),
    ('null_interface', nonnull + r' && settings->interface == \null'),
    ('null_services', iface + r' && settings->services == \null'),
    ('zero_count', services + r' && settings->numServices == 0'),
]:
    add('behavior ' + name + ':')
    add('  assumes ' + guard + ';')
    add(r'  assigns \nothing;')
    add(r'  ensures rejected: \result == ERROR_INVALID_PARAMETER;')
add('behavior initialized:')
add('  assumes ' + ready + ';')
add(r'  assigns *context \from settings->interface, settings->numServices, settings->services, settings->numAnnouncements, settings->ttl, settings->stateChangeEvent, settings->interface->netContext, indirect: context, settings, indirect: settings, indirect: settings->interface, indirect: settings->services, indirect: settings->numServices;')
add(r'  assigns settings->services[0 .. settings->numServices - 1] \from context, indirect: context, settings, settings->services, settings->numServices, settings->interface, indirect: settings, indirect: settings->interface, indirect: settings->services, indirect: settings->numServices;')
add(r'  assigns settings->interface->dnsSdResponderContext \from context, indirect: context, settings, settings->interface, settings->services, settings->numServices, indirect: settings, indirect: settings->interface, indirect: settings->services, indirect: settings->numServices;')
add(r'  ensures success: \result == NO_ERROR;')
add(r'  ensures context_initialized: \initialized(context);')
for field in ('interface', 'numServices', 'services', 'numAnnouncements', 'ttl', 'stateChangeEvent'):
    add('  ensures copied_' + field + ': context->' + field + r' == \old(settings->' + field + ');')
add(r'  ensures copied_network: context->netContext == \old(settings->interface->netContext);')
add(r'  ensures suspended: context->running == 0;')
add(r'  ensures attached: \old(settings->interface)->dnsSdResponderContext == context;')
add(r'  ensures service_initialization: \forall integer j; 0 <= j < \old(settings->numServices) ==> \initialized(&\old(settings->services)[j]);')
add(r'  ensures service_backpointers: \forall integer j; 0 <= j < \old(settings->numServices) ==> \old(settings->services)[j].context == context;')
add(r'  ensures service_states: \forall integer j; 0 <= j < \old(settings->numServices) ==> \old(settings->services)[j].state == MDNS_STATE_INIT;')
add(r'  ensures empty_names: \forall integer j; 0 <= j < \old(settings->numServices) ==> (\old(settings->services)[j].instanceName[0] == 0 && \old(settings->services)[j].serviceName[0] == 0);')
add(r'  ensures empty_metadata: \forall integer j; 0 <= j < \old(settings->numServices) ==> \old(settings->services)[j].metadataLen == 0;')
add('complete behaviors null_args, null_interface, null_services, zero_count, initialized;')
add('disjoint behaviors null_args, null_interface, null_services, zero_count, initialized;')
deinit = r"""function dnsSdResponderDeinit:
  contract:
    requires context_writable: context != \null ==> \valid(context);
    requires network_initialized: context != \null ==> \initialized(&context->netContext);
    requires interface_initialized: context != \null ==> \initialized(&context->interface);
    requires network_helper_domain: context != \null ==> \valid_read(context->netContext);
    requires attachment_writable: context != \null ==> \valid(&context->interface->dnsSdResponderContext);
    requires detach_does_not_clobber_context: context != \null ==> \separated(context, &context->interface->dnsSdResponderContext);
    terminates \true;
    exits \false;
    behavior absent:
      assumes context == \null;
      assigns \nothing;
    behavior cleared:
      assumes context != \null;
      assigns ((unsigned char *)context)[0 .. sizeof(*context)-1] \from indirect: context, context->netContext, context->interface, indirect: context->netContext, indirect: context->interface;
      assigns context->interface->dnsSdResponderContext \from indirect: context, context->netContext, context->interface, indirect: context->netContext, indirect: context->interface;
      ensures detached: \old(context->interface)->dnsSdResponderContext == \null;
      ensures bytes_initialized: \initialized((unsigned char *)context + (0 .. sizeof(*context)-1));
      ensures zero_bytes: \forall integer k; 0 <= k < sizeof(*context) ==> ((unsigned char *)context)[k] == 0;
    complete behaviors absent, cleared;
    disjoint behaviors absent, cleared;
"""
mutex = r"""function osAcquireMutex:
  contract:
    terminates \true;
    exits \false;
    assigns \nothing;
function osReleaseMutex:
  contract:
    terminates \true;
    exits \false;
    assigns \nothing;
"""
if __name__ == '__main__':
    for name, text in [
        ('init.acsl', '\n'.join(init) + '\n'),
        ('deinit.acsl', deinit),
        ('mutex.acsl', mutex),
        ('lifecycle.acsl', '\n'.join(init) + '\n' + deinit + mutex),
    ]:
        with (HERE / name).open('x') as stream:
            stream.write(text)
