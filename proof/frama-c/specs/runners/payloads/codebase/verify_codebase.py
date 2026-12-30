#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-2.0-or-later
"""Attempt all selected production functions without hiding profile/tool blockers."""
import argparse
import collections
import concurrent.futures
import functools
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import re
import shlex
import subprocess
import sys

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/'core'))
import verify_core as gates
verify=gates.verify
spec=importlib.util.spec_from_file_location('codebase_inventory',HERE/'inventory.py')
invmod=importlib.util.module_from_spec(spec);spec.loader.exec_module(invmod)
ROOT=invmod.ROOT
import proof_policy as policy
import checkpoints
from proof_policy import STRING_MODEL, STANDARD_STRING_SHA256, check_local_string_model


def blocking_warnings(text):
    return [n for n in policy.BLOCKING_WARNINGS if n in text]

def diagnostic_targets(declared, overrides, selected):
    """Merge bounded diagnostic profiles without granting reviewed status."""
    if not isinstance(overrides,list) or any(not isinstance(t,dict) or
            not isinstance(t.get('file'),str) or not isinstance(t.get('name'),str)
            for t in overrides):
        raise ValueError('Target overrides must be a list of named file/function objects')
    keys=[(t['file'],t['name']) for t in overrides]
    if len(keys)!=len(set(keys)):raise ValueError('Duplicate target override')
    if not set(keys)<={(f['file'],f['name']) for f in selected}:
        raise ValueError('Target override outside the selected functions')
    result=dict(declared)
    for key,item in zip(keys,overrides):
        result[key]={**declared.get(key,{}),**item,'reviewed':False}
    return result

def check_profile_hashes(out,profiles):
    for file,p in profiles.items():
        if digest(out/file.replace('/','__')/'config/net_config.h')!=p['config_sha256']:
            raise ValueError('Generated profile changed: '+file)
        for name,expected in p.get('sdk',{}).get('configuration_sha256',{}).items():
            if digest(Path(name))!=expected:
                raise ValueError('Generated SDK configuration changed: '+name)
        for item in p.get('contract_interfaces',[]):
            if digest(Path(item['path']))!=item['sha256']:
                raise ValueError('Generated callee interface changed: '+item['path'])

def digest(path):return hashlib.sha256(path.read_bytes()).hexdigest()
def check_input_set(expected,current):
    if set(expected)!=set(current):
        raise ValueError("Production or proof input set changed during verification")

def check_hashes(root,hashes):
    for name,old in hashes.items():
        if digest(root/name)!=old:raise ValueError('Input changed: '+name)
def eligible(item):
    return item.get('present') is True and item.get('variants_in_file')==1 and item.get('reviewed') is True

def complete_scope(ids,results):
    return bool(ids) and set(ids)==set(results) and all(r['status']=='proved' for r in results.values())

def entry_overrides(file,text,first_definition=None):
    # Exercise the LLC registration bodies instead of their disabled stubs.
    if file == 'core/ethernet.c':
        return {'ETH_LLC_SUPPORT': 'ENABLED'}
    # Keep Ethernet statistics updates substantive in the proof profile.
    if file == 'core/ethernet_misc.c':
        return {'NET_IF_STATS_SUPPORT': 'ENABLED'}
    if file in ('core/tcp_misc.c', 'core/bsd_socket_options.c', 'core/socket.c'):
        return {'TCP_WINDOW_SCALE_SUPPORT': 'ENABLED'}
    if file.startswith(('ipv4/','ipv6/','core/')):return {}
    if first_definition is None:
        # Function selection must not turn earlier function-internal branches
        # into translation-unit feature requirements.
        first_definition=min(f['start'] for f in invmod.definitions(text))
    switches=set(re.findall(r'\b(\w+_SUPPORT)\s*==\s*ENABLED',text[:first_definition]))
    # Optional TLS callbacks otherwise disappear after the first definition.
    switches.update(re.findall(r'\b(\w+_(?:TLS|DTLS)_SUPPORT)\s*==\s*ENABLED',text))
    switches.discard('NET_RTOS_SUPPORT')
    if 'DNS_SD_RESPONDER_SUPPORT' in switches:switches.add('MDNS_RESPONDER_SUPPORT')
    # LLDP MIB operations call the actual LLDP management implementation.
    if 'LLDP_MIB_SUPPORT' in switches:switches.add('LLDP_SUPPORT')
    # These MIBs access fields present only in the SNMPv3 agent layout.
    if switches & {'SNMP_MIB_SUPPORT', 'SNMP_COMMUNITY_MIB_SUPPORT', 'SNMP_FRAMEWORK_MIB_SUPPORT',
                   'SNMP_USM_MIB_SUPPORT', 'SNMP_VACM_MIB_SUPPORT',
                   'SNMP_AGENT_VACM_SUPPORT'}:
        switches.add('SNMP_V3_SUPPORT')
    if 'SNMP_VACM_MIB_SUPPORT' in switches:
        switches.add('SNMP_AGENT_VACM_SUPPORT')
    if file=='http/http_client_auth.c':
        switches.discard('HTTP_CLIENT_AUTH_SUPPORT')
        switches.update(['HTTP_CLIENT_BASIC_AUTH_SUPPORT','HTTP_CLIENT_DIGEST_AUTH_SUPPORT'])
    # Exercise substantive bodies hidden by these optional unit features.
    # HTTP's secure upgrade also needs the WebSocket TLS declaration/layout.
    switches.update({
        'http/http_client.c': ['HTTP_CLIENT_BASIC_AUTH_SUPPORT',
                               'HTTP_CLIENT_DIGEST_AUTH_SUPPORT'],
        'http/http_server.c': ['HTTP_SERVER_WEB_SOCKET_SUPPORT',
                               'WEB_SOCKET_SUPPORT', 'WEB_SOCKET_TLS_SUPPORT'],
        'http/http_server_auth.c': ['HTTP_SERVER_BASIC_AUTH_SUPPORT',
                                    'HTTP_SERVER_DIGEST_AUTH_SUPPORT'],
        'web_socket/web_socket_auth.c': ['WEB_SOCKET_BASIC_AUTH_SUPPORT',
                                         'WEB_SOCKET_DIGEST_AUTH_SUPPORT'],
        'snmp/snmp_agent_pdu.c': ['SNMP_V3_SUPPORT'],
        'snmp/snmp_agent_message.c': ['SNMP_V3_SUPPORT'],
        'snmp/snmp_agent.c': ['SNMP_V3_SUPPORT'],
        'lldp/lldp_mgmt.c': ['LLDP_TX_MODE_SUPPORT', 'LLDP_RX_MODE_SUPPORT'],
        'lldp/lldp_misc.c': ['LLDP_TX_MODE_SUPPORT', 'LLDP_RX_MODE_SUPPORT'],
        'snmp/snmp_agent_misc.c': ['SNMP_V1_SUPPORT', 'SNMP_V2C_SUPPORT',
                                 'SNMP_V3_SUPPORT', 'MIB2_SUPPORT',
                                 'MIB2_SNMP_GROUP_SUPPORT'],
    }.get(file, []))
    if file.startswith('coap/coap_server'):
        # Exercise the observer fields and notification setter, whose internal
        # feature guard otherwise leaves only ERROR_NOT_IMPLEMENTED in scope.
        switches.add('COAP_SERVER_OBSERVE_SUPPORT')
    if file=='snmp/snmp_agent_usm.c':
        # Exercise every branch of the algorithm/length selectors. This is
        # configuration coverage, not a claim about cryptographic security.
        switches.update('SNMP_'+name+'_SUPPORT' for name in
                        ['MD5','SHA1','SHA224','SHA256','SHA384','SHA512'])
    result={s:'ENABLED' for s in sorted(switches)}
    if Path(file).stem.endswith('_debug'):
        trace=re.search(r'^\s*#define\s+TRACE_LEVEL\s+(\w+_TRACE_LEVEL)',text,re.M)
        if trace:result[trace[1]]='5'
    return result


def dependency_include_dirs(root=ROOT):
    candidates=[root/'config', root.parent/'CycloneCRYPTO',
                root.parent/'CycloneCRYPTO/config', root.parent/'CycloneSSL',
                root.parent/'CycloneSSL/config']
    return [path for path in candidates if path.is_dir()]


def pcap_include_dir():
    return next((p for p in (Path('/usr/local/include'),Path('/usr/include'))
                 if (p/'pcap.h').is_file()),None)


def dependency_hashes(root=ROOT):
    # Include external headers/configurations in the proof-input freeze.
    paths={p for directory in dependency_include_dirs(root)
           for p in directory.rglob('*.h') if p.is_file()}
    pcap=pcap_include_dir()
    if pcap:
        paths.update(p for p in pcap.glob('pcap*.h') if p.is_file())
        paths.update(p for p in (pcap/'pcap').rglob('*.h') if p.is_file())
    return {os.path.relpath(p,root):digest(p) for p in sorted(paths)}


def native_flags(file,common,config):
    # The generated per-unit net_config.h must precede application configs.
    flags=['-U__linux__','-U__FreeBSD__','-I'+str(common),'-I.',
            '-I'+str((ROOT/file).parent),'-I'+str(config),'-Iproof/frama-c/config',
            *['-I'+str(p) for p in dependency_include_dirs()]]
    if file=='http/http_client.c':
        # Match the x86_64 size_t ABI and Common's PRIuSIZE selection.
        # USE_NO_RTOS in os_port_config.h still selects the real no-RTOS port.
        flags.remove('-U__linux__')
        flags.append('-D__linux__=1')
    if file=='drivers/pcap/pcap_driver.c':
        # Installed libpcap uses the BSD aliases hidden by strict C11 in glibc.
        flags.append('-D_DEFAULT_SOURCE=1')
        pcap=pcap_include_dir()
        if pcap:
            # Frama-C uses -nostdinc; keep its libc models ahead of system headers.
            flags.extend(['-idirafter',str(pcap)])
    return flags


def source_hashes(inv):
    inputs=list(inv['sources'])
    for directory,children,names in os.walk(HERE.parent):
        children[:]=[c for c in children if not c.startswith('out') and c not in {'__pycache__','history'}]
        for name in names:
            p=Path(directory)/name
            if p.suffix in {'.py','.c','.h'} or name=='targets.json':inputs.append(str(p.relative_to(ROOT)))
    inputs+=verify.approved_baseline.INPUTS
    hashes={name:digest(ROOT/name) for name in sorted(set(inputs))}
    hashes.update(dependency_hashes())
    return hashes


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--dirs',nargs='+',default=['ipv4','ipv6'])
    ap.add_argument('--all-codebase',action='store_true')
    ap.add_argument('--baseline',action='store_true',help='per-unit diagnostic attempt; no positive certificates')
    ap.add_argument('--functions',nargs='+')
    ap.add_argument('--out',type=Path,default=HERE/'out')
    ap.add_argument('--jobs',type=int,default=3)
    ap.add_argument('--wall-timeout',type=int,default=45)
    ap.add_argument('--timeout',type=int,default=5)
    ap.add_argument('--diagnostic-wall-timeout',type=int,default=15)
    ap.add_argument('--continue-on-model-warnings',action='store_true',
                    help='allow bounded diagnostic runs to export goals; warnings still prevent automatic acceptance')
    ap.add_argument('--diagnostic-qed',action='store_true',
                    help='export Qed-only diagnostics before external solver retries')
    policy.add_arguments(ap)
    ap.add_argument('--selection-file',type=Path,help='JSON array of exact inventory IDs')
    ap.add_argument('--target-overrides',type=Path,
                    help='JSON list of diagnostic target settings; overrides cannot mark targets reviewed')
    ap.add_argument('--individual',action='store_true',help='attempt every selected function separately')
    ap.add_argument('--sdk-root',type=Path,
                    help='use pinned successful sdk-profiles.json configurations from this existing SDK cache')
    ap.add_argument('--sdk-manifest',type=Path,help='reviewed SDK build-profile manifest; requires --sdk-root')
    ap.add_argument('--context-after-proved',action='store_true',
                    help='also obtain context certificates for modular successes with outstanding callee proofs')
    ap.add_argument('--contract-interfaces',action='store_true',
                    help='import existing definition contracts through generated declaration-only units')
    ap.add_argument('--eva-gate-wp',action='store_true',
                    help='defer WP on Eva environment/tool errors or missing target end states; retain ordinary RTE alarms for WP')
    ap.add_argument('--resume',action='store_true',help='reuse checked attempts with exactly the original inputs and settings')
    args=ap.parse_args()
    run_process=functools.partial(gates.run_proof_process,
                                 stop_on_model_warning=not args.continue_on_model_warnings)
    if args.eva_gate_wp and not args.eva_before_wp:
        ap.error('--eva-gate-wp requires --eva-before-wp')
    out=args.out.resolve();out.mkdir(parents=True,exist_ok=True)
    output_lock=checkpoints.lock_output(out)
    summary=out/'summary.json'
    common=ROOT.parent/'Common';verify.check_source(common)
    common_hashes=verify.common_snapshot(common)
    whole=invmod.source_inventory();hashes=source_hashes(whole)
    selected=[f for f in whole['functions'] if (args.all_codebase or f['file'].split('/')[0] in args.dirs)
              and (not args.functions or f['name'] in args.functions)]
    if args.selection_file:
        requested=json.loads(args.selection_file.read_text())
        if not isinstance(requested,list) or len(requested)!=len(set(requested)):
            raise ValueError('Selection must be a unique list of function IDs')
        if not set(requested)<={f['id'] for f in selected}:raise ValueError('Unknown or out-of-scope function ID')
        selected=[f for f in selected if f['id'] in set(requested)]
    if not selected:raise ValueError('Empty function selection')
    if args.functions and not set(args.functions)<={f['name'] for f in selected}:raise ValueError('Unknown requested function')
    if args.sdk_manifest and not args.sdk_root:raise ValueError('--sdk-manifest requires --sdk-root')
    sdk=None
    if args.sdk_root:
        from sdk_support import SdkProfiles
        sdk=SdkProfiles(ROOT,args.sdk_root,{f['file'] for f in selected},
                        args.sdk_manifest.resolve() if args.sdk_manifest else None)
    interfaces=None
    if args.contract_interfaces:
        from contract_interfaces import ContractInterfaces
        interfaces=ContractInterfaces(ROOT,whole,HERE/'contract-interface-selection.json')
    declared={(t['file'],t['name']):t for t in json.loads((HERE/'targets.json').read_text())}
    override_hash=None
    if args.target_overrides:
        overrides=json.loads(args.target_overrides.read_text())
        override_hash=digest(args.target_overrides)
        declared=diagnostic_targets(declared,overrides,selected)
    env=os.environ.copy();env['PATH']=str(ROOT.parent/'.proof-tools/bin')+os.pathsep+str(Path.home()/'.opam/default/bin')+os.pathsep+env['PATH']
    if verify.output(['frama-c','-version'],env=env)!='33.0 (Arsenic)':raise ValueError('Frama-C 33 required')
    string_model=policy.model(args,env)
    cvc5_version=verify.output(['cvc5','--version'],env=env).splitlines()[0]
    why3=out/'why3.conf'
    if args.resume:
        if not why3.is_file():raise ValueError('Resume requires the original why3.conf')
    else:
        if (out/'run-inputs.json').exists():raise ValueError('Existing run; use --resume')
        why3.write_text('[main]\nmagic = 14\n')
        with (out/'prover-detection.log').open('w') as stream:verify.run(['why3','config','detect','-C',str(why3)],env=env,stdout=stream)
    gccversion=verify.output(['gcc','-dumpversion'],env=env).split('.')[0]
    units=collections.defaultdict(list)
    for f in selected:units[f['file']].append(f)

    tool_flags=[('frama-c','-version'),('gcc','-dumpfullversion'),('why3','--version'),('alt-ergo','--version'),('z3','-version'),('cvc5','--version')]
    def tool_versions():return {n:verify.output([n,flag],env=env) for n,flag in tool_flags}
    versions=tool_versions()
    binaries=checkpoints.executable_inputs(env,[n for n,_ in tool_flags])
    settings={k:str(v.resolve()) if isinstance(v,Path) else v for k,v in vars(args).items()
              if k not in {'resume','out','selection_file','functions','dirs','all_codebase'}}
    fingerprint={'selected':selected,'inventory':whole['functions'],'sha256':hashes,
                 'common_sha256':common_hashes,'sdk_input_sha256':sdk.inputs if sdk else {},
                 'contract_interface_manifest_sha256':interfaces.manifest_hash if interfaces else None,
                 'string_model':string_model,'tools':versions,'executables':binaries,
                 'why3_config_sha256':digest(why3),'settings':settings,
                 'provers':'qed' if args.diagnostic_qed else verify.WP_PROVERS,
                 'target_overrides_sha256':override_hash}
    saved=checkpoints.Checkpoints(out,fingerprint,units,args.resume)
    summary.unlink(missing_ok=True)

    def run_unit(file,functions):
        cached=saved.load(file)
        if cached and set(cached['results'])=={f['id'] for f in functions}:
            checkpoints.atomic_json(out/file.replace('/','__')/'profile.json',cached['profile'])
            print(file+': reused '+str(len(cached['results']))+' checked attempts',flush=True)
            return cached['profile'],cached['results']
        folder=out/file.replace('/','__');folder.mkdir(exist_ok=True)
        config=folder/'config';config.mkdir(exist_ok=True)
        # Per-unit entry feature overrides for other modules. IP profile is fixed.
        text=invmod.read_source(ROOT/file)
        overrides=entry_overrides(file,text)
        sdk_profile=sdk.prepare(file,folder) if sdk else None
        if sdk_profile:
            overrides=sdk_profile['feature_overrides']
        configtext='#include "'+str(HERE/'config/net_config.h')+'"\n'
        configtext+=''.join('#undef '+s+'\n#define '+s+' '+value+'\n' for s,value in overrides.items())
        (config/'net_config.h').write_text(configtext)
        flags=native_flags(file,common,config)
        if sdk_profile:
            flags+=sdk_profile['extra_args']
        cpp=shlex.join(['-D__GNUC__='+gccversion,*flags,'-include',str(common/'error.h'),'-include','strings.h'])
        if sdk_profile:
            cpp+=' -D__GNUC_MINOR__='+verify.output(['gcc','-dumpfullversion'],env=env).split('.')[1]
        cpp=policy.cpp_arguments(cpp,args)
        parsed=folder/'parsed.c';parsed.unlink(missing_ok=True)
        profile={'file':file,'feature_overrides':overrides,'config_sha256':digest(config/'net_config.h'),
                 'string_model':string_model,
                 'dependency_include_dirs':[str(p) for p in dependency_include_dirs()]}
        if sdk_profile:
            profile['sdk']=sdk_profile
        local={f['id']:{'file':file,'name':f['name'],'variant':f['variant'],'status':'not_attempted'} for f in functions}
        if file.endswith('.h'):
            for r in local.values():r.update(status='header_context_required',reason='Header definition requires a reviewed including translation unit')
            profile['status']='header_context_required'
        else:
            cmd=['gcc','-std=c11',*flags,'-fsyntax-only',file]
            (folder/'native-command.txt').write_text(shlex.join(cmd)+'\n')
            code,_,timeout=run_process(cmd,ROOT,env,folder/'native.log',45)
            if code or timeout:
                profile.update(status='native_compile_error' if not timeout else 'profile_timeout',exit_code=code)
            else:
                cmd=['frama-c','-machdep','x86_64','-cpp-extra-args='+cpp,file,'-print','-ocode',str(parsed)]
                (folder/'parse-command.txt').write_text(shlex.join(cmd)+'\n')
                code,_,timeout=run_process(cmd,ROOT,env,folder/'parse.log',45)
                if code or timeout:profile.update(status='frama_parse_error' if not timeout else 'profile_timeout',exit_code=code)
                else:
                    present={f['name'] for f in invmod.definitions(parsed.read_text())}
                    profile.update(status='parsed',present=sorted({f['name'] for f in functions}&present))
                    # Compare native preprocessing against the approved executable baseline.
                    baseline=folder/('baseline-'+Path(file).name)
                    if file in verify.approved_baseline.FILES:
                        baseline.write_text(verify.approved_baseline.expected_source(ROOT,file), errors='surrogateescape')
                    else:baseline.write_bytes(subprocess.check_output(['git','show',verify.BASE+':'+file],cwd=ROOT))
                    with (folder/'equivalence.log').open('w') as stream:
                        old=subprocess.check_output(['gcc','-std=c11',*flags,'-E','-P',str(baseline)],cwd=ROOT,stderr=stream)
                        new=subprocess.check_output(['gcc','-std=c11',*flags,'-E','-P',file],cwd=ROOT,stderr=stream)
                    if old!=new:raise ValueError('Native executable preprocessing differs: '+file)
                    profile.update(native_byte_identical=True,native_preprocessed_sha256=hashlib.sha256(new).hexdigest())
                    for f in functions:
                        if f['name'] not in present:local[f['id']].update(status='configuration_excluded',reason='Definition not present in the selected compiled profile')
                    active=[f for f in functions if f['name'] in present]
                    batches=[]
                    if not args.baseline:
                        for f in active:
                            if args.individual or (file,f['name']) in declared or file.startswith(('ipv4/','ipv6/')):batches.append([f])
                    rest=[f for f in active if args.baseline or (not args.individual and (file,f['name']) not in declared and not file.startswith(('ipv4/','ipv6/')))]
                    if rest:batches.append(rest)
                    evidence=saved.base_evidence(folder)
                    if cached:
                        checkpoints.check_rebuilt_profile(cached['profile'],profile)
                        profile['contract_interfaces']=cached['profile'].get('contract_interfaces',[])
                        local.update(cached['results'])
                        # Rebuilt prerequisite logs may contain new timings.
                        evidence={**cached['evidence_sha256'],**evidence}
                    for batch in batches:
                        done=[f['id'] in (cached['results'] if cached else {}) for f in batch]
                        if any(done):
                            if not all(done):raise ValueError('Partially cached batch: '+file)
                            continue
                        names=sorted({f['name'] for f in batch})
                        item=declared.get((file,names[0])) if len(batch)==1 and not args.baseline else None
                        bdir=folder/(names[0] if len(batch)==1 else 'unreviewed');bdir.mkdir(exist_ok=True)
                        report=bdir/'report.json';report.unlink(missing_ok=True)
                        log=bdir/'proof.log';units=[file]+(item.get('units',[]) if item else [])
                        units=list(dict.fromkeys(str(common/Path(u).name) if u.startswith('../Common/') else u for u in units))
                        if interfaces:
                            declarations=interfaces.generate(units,bdir/'interfaces')
                            if declarations:
                                units.append(declarations['path'])
                                profile.setdefault('contract_interfaces',[]).append(declarations)
                        inline=item.get('inline',[]) if item else []
                        model_headers=item.get('model_headers',[]) if item else []
                        proof_cpp=cpp + ''.join(' -include '+shlex.quote(str(ROOT/header)) for header in model_headers)
                        cmd=['frama-c','-wp-why3-config',str(why3),'-machdep','x86_64','-cpp-extra-args='+proof_cpp,*units,
                             'proof/frama-c/strategies.c','proof/frama-c/core/strategies.c']
                        cmd+=policy.absolute_address_options(item)
                        cmd+=policy.volatile_transform_options(item)
                        if inline:cmd+=['-inline-calls',','.join(inline),'-inline-stmt-contracts']
                        cmd+=['-then','-wp','-wp-rte','-wp-fct',','.join(names),'-rte-initialized',','.join(names+inline),
                              '-warn-invalid-pointer','-wp-no-init-const','-wp-no-init-summarize-array','-wp-literals',
                              '-wp-split','-wp-no-pruning','-wp-cache','none','-wp-par',str(args.prover_jobs),'-wp-timeout',str(args.timeout),
                              '-wp-report-json',str(report),'-wp-session',str(bdir/'session'),'-wp-script','dry',
                              '-wp-prover','qed' if args.diagnostic_qed else verify.WP_PROVERS,
                              '-wp-strategy',item.get('strategy','Memory') if item else 'Memory']
                        cmd+=policy.initialization_filter_options(item)
                        if item and item.get('model'):cmd+=['-wp-model',item['model']]
                        if item and item.get('alias_vars'):cmd+=['-wp-alias-vars',','.join(item['alias_vars'])]
                        if item and item.get('variant_with_terminates') is True:
                            cmd+=['-wp-variant-with-terminates']
                        if item and item.get('init_const') is True:
                            cmd[cmd.index('-wp-no-init-const')]='-wp-init-const'
                        if item and item.get('split') is False:cmd.remove('-wp-split')
                        if item and item.get('pruning') is True:
                            cmd[cmd.index('-wp-no-pruning')]='-wp-pruning'
                        (bdir/'command.txt').write_text(shlex.join(cmd)+'\n')
                        eva_results={name:policy.run_eva(cmd,file,name,bdir/'eva'/name,args,env,run_process) for name in names}
                        eva_gate = {name: policy.eva_preflight_blockers(eva_results[name], name, bdir/'eva'/name)
                                    for name in names} if args.eva_gate_wp else {}
                        eva_gate = {name: reasons for name, reasons in eva_gate.items() if reasons}
                        if eva_gate:
                            log.write_text('WP deferred pending Eva investigation. See eva/*/proof.log and result.json.\n')
                            result = {'status':'deferred_eva', 'exit_code':None,
                                      'log':str(log.relative_to(out)),
                                      'command':str((bdir/'command.txt').relative_to(out)),
                                      'attempt_scope':'function' if len(batch)==1 else 'translation_unit_batch',
                                      'string_model':string_model, 'eva':eva_results,
                                      'proof_scope':'not_attempted_pending_eva',
                                      'eva_gate_reasons':eva_gate,
                                      'assumed_generated_assigns':False,
                                      'context_proof':{'status':'deferred_eva',
                                                       'scope':'generated-entry-context',
                                                       'full_contract_certificate':False}}
                        else:
                            code,blocked,timedout=run_process(cmd,ROOT,env,log,args.wall_timeout if item else args.diagnostic_wall_timeout,not bool(item))
                            result={'status':'unproved','exit_code':code,'log':str(log.relative_to(out)),
                                    'command':str((bdir/'command.txt').relative_to(out)), 'attempt_scope':'function' if len(batch)==1 else 'translation_unit_batch',
                                    'string_model':string_model,'eva':eva_results,'proof_scope':'full-contract-WP-independent-of-Eva'}
                            warnings=blocking_warnings(log.read_text(errors='replace'))
                            generated_effects = policy.GENERATED_ASSIGNS_WARNING in warnings
                            result['assumed_generated_assigns'] = generated_effects
                            warnings = [w for w in warnings if w != policy.GENERATED_ASSIGNS_WARNING]
                            if blocked:result.update(status='blocked',warnings=warnings)
                            elif timedout:result['status']='wall_timeout'
                            elif code:result['status']='tool_error'
                            elif report.exists():
                                result.update(report=str(report.relative_to(out)),report_sha256=digest(report),warnings=warnings)
                                try:
                                    schedule=re.findall(r'\[wp\] (\d+) goals? scheduled',log.read_text())
                                    if len(schedule)!=1:raise ValueError('Missing or repeated WP schedule')
                                    counts,rte,failures=gates.check_report(report,set(names),set(names) if item and item.get('allow_no_rte') else (),int(schedule[0]))
                                    result.update(goals=counts,rte_subgoals=rte,unproved_goals=failures)
                                    if not failures and not warnings:
                                        cert=bool(item) and eligible({'present':True,'variants_in_file':batch[0]['variants_in_file'],'reviewed':item.get('reviewed')})
                                        result['status']=('generated_effects_conditional' if generated_effects else
                                                          'proved' if cert else 'unreviewed_target')
                                except (ValueError,KeyError) as e:result.update(status='invalid_report',error=str(e))
                            else:result['status']='missing_report'
                            if len(names)==1 and (result['status']!='proved' or args.context_after_proved) and args.eva_before_wp:
                                result['context_proof']=policy.context_wp(cmd,names[0],bdir/'eva'/names[0],args,env,run_process,blocking_warnings,gates.check_report)
                        # An assumed environment model is not a callee-closed proof.
                        assumptions=item.get('assumed_external_contracts',[]) if item else []
                        policy.mark_external_model(result,assumptions)
                        if assumptions:
                            result['model_headers']=model_headers
                            if 'context_proof' in result:
                                combined=bdir/'eva'/names[0]/'combined'
                                if combined.exists():
                                    checkpoints.atomic_json(combined/'result.json',result['context_proof'])
                        checkpoints.atomic_json(bdir/'result.json',result)
                        for f in batch:local[f['id']].update(result)
                        evidence.update(saved.batch_evidence(bdir))
                        saved.save(file,profile,local,evidence)
                        print(file+':'+','.join(names if len(batch)==1 else ['batch '+str(len(batch))])+': '+result['status'],flush=True)
            if profile['status']!='parsed':
                for r in local.values():r.update(status=profile['status'],reason='Compilation/profile prerequisite failed; see unit logs')
        if cached and profile['status']!='parsed':
            raise ValueError('Cached unit prerequisites no longer parse: '+file)
        if profile['status']!='parsed':evidence=saved.base_evidence(folder)
        saved.save(file,profile,local,evidence)
        checkpoints.atomic_json(folder/'profile.json',profile)
        print(file+': profile '+profile['status'],flush=True)
        return profile,local

    profiles={};results={}
    with concurrent.futures.ThreadPoolExecutor(max_workers=args.jobs) as pool:
        futures=[pool.submit(run_unit,file,functions) for file,functions in sorted(units.items(), key=lambda item: (not item[0].startswith(('ipv4/', 'ipv6/')), item[0]))]
        for future in futures:
            profile,local=future.result();profiles[profile['file']]=profile;results.update(local)
    current=invmod.source_inventory()
    current_hashes=source_hashes(current)
    if args.target_overrides and digest(args.target_overrides)!=override_hash:
        raise ValueError('Diagnostic target overrides changed during verification')
    check_input_set(hashes,current_hashes)
    if current['functions']!=whole['functions']:
        raise ValueError('Production function inventory changed during verification')
    check_hashes(ROOT,hashes);check_profile_hashes(out,profiles);verify.check_common_snapshot(common,common_hashes)
    if sdk:
        sdk.check()
    if interfaces and digest(interfaces.manifest_path)!=interfaces.manifest_hash:
        raise ValueError('Callee interface selection changed during verification')
    if policy.model(args,env)!=string_model:
        raise ValueError('String library model changed during verification')
    saved.check(profiles,results)
    if digest(why3)!=fingerprint['why3_config_sha256'] or tool_versions()!=versions or checkpoints.executable_inputs(env,[n for n,_ in tool_flags])!=binaries:
        raise ValueError('Proof tools or prover configuration changed')
    ids=[f['id'] for f in selected]
    assert set(ids)==set(results)
    record={'selected_count':len(selected),'codebase_function_count':whole['function_count'],'complete_selected':complete_scope(ids,results),
            'complete_codebase':complete_scope([f['id'] for f in whole['functions']],results),
            'configuration':'IPv4/IPv6 feature profile plus recorded per-unit entry overrides elsewhere',
            'tools':versions,'run_inputs_sha256':saved.manifest_hash,
            'provers':'qed' if args.diagnostic_qed else verify.WP_PROVERS,'eva_before_wp':args.eva_before_wp,
            'string_model':string_model,
            'base':verify.BASE,'common_base':verify.COMMON_BASE,'common_sha256':common_hashes,'sha256':hashes,
            'sdk_input_sha256':sdk.inputs if sdk else {},
            'contract_interface_manifest_sha256':interfaces.manifest_hash if interfaces else None,
            'selected':selected,'profiles':profiles,'results':results,'status_counts':dict(collections.Counter(r['status'] for r in results.values()))}
    checkpoints.atomic_json(summary,record)
    print(json.dumps(record['status_counts'],sort_keys=True),flush=True)
    return 0 if record['complete_selected'] else 1

if __name__=='__main__':
    try:sys.exit(main())
    except (ValueError,RuntimeError,subprocess.CalledProcessError,OSError) as exc:
        print('FAIL: '+str(exc),file=sys.stderr);sys.exit(1)
