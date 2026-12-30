#!/usr/bin/env python3
"""ASan/UBSan regressions on extracted, unchanged production function bodies."""
import argparse
import hashlib
import json
import pathlib
import shlex
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / 'proof/frama-c/codebase'))
import inventory
import verify_codebase as runner

parser = argparse.ArgumentParser()
parser.add_argument('--out', required=True, type=pathlib.Path)
args = parser.parse_args()
out = args.out.resolve()
out.mkdir(parents=True, exist_ok=False)
config = out / 'config'
config.mkdir()
(config / 'net_config.h').write_text(
    '#ifndef MQTT_BYTE_SAFETY_CONFIG_H\n#define MQTT_BYTE_SAFETY_CONFIG_H\n'
    '#include "' + str(ROOT / 'proof/frama-c/codebase/config/net_config.h') + '"\n'
    '#undef MQTT_SN_CLIENT_SUPPORT\n#define MQTT_SN_CLIENT_SUPPORT ENABLED\n#endif\n')

def body(file, name):
    text = (ROOT / file).read_text()
    f = next(f for f in inventory.definitions(text) if f['name'] == name)
    return text[f['start']:f['end']]

client = body('mqtt_sn/mqtt_sn_client.c', 'mqttSnClientSetWillMessage')
formatter = body('mqtt_sn/mqtt_sn_message.c', 'mqttSnFormatPublish')
header = body('mqtt_sn/mqtt_sn_message.c', 'mqttSnFormatHeader')
prefix = '#include "core/net.h"\n#include "mqtt_sn/mqtt_sn_client.h"\n#include "mqtt_sn/mqtt_sn_message.h"\n#include <assert.h>\n#include <stdlib.h>\n'
main = r'''
int main(int argc, char **argv) {
 MqttSnClientContext context = {0};
 MqttSnMessage output;
 MqttSnFlags flags = {0};
 if (argc > 1 && argv[1][0] == 'b') {
   unsigned char *p = malloc(1); assert(p); p[0] = 0xff;
   assert(mqttSnClientSetWillMessage(&context,"x",p,1,0,0) == NO_ERROR);
   free(p); return 0;
 }
 if (argc > 1 && argv[1][0] == 'o') {
   size_t n = sizeof(context) + 1;
   unsigned char *p = calloc(n,1); assert(p);
   assert(mqttSnClientSetWillMessage(&context,"x",p,n,0,0) == ERROR_INVALID_LENGTH);
   free(p); return 0;
 }
 flags.topicIdType = MQTT_SN_SHORT_TOPIC_NAME;
 if (argc > 1 && argv[1][0] == 's') {
   char topic[3] = {(char)0x80,(char)0xff,0};
   unsigned char payload = 0;
   assert(mqttSnFormatPublish(&output,flags,0,0,topic,&payload,0) == NO_ERROR);
   assert(output.buffer[3] == 0x80 && output.buffer[4] == 0xff);
   return 0;
 }
 unsigned char payload[MQTT_SN_CLIENT_MAX_WILL_PAYLOAD_LEN + 1];
 memset(payload,0xff,sizeof(payload));
 for(size_t n=0;n<=MQTT_SN_CLIENT_MAX_WILL_PAYLOAD_LEN;n++) {
   assert(mqttSnClientSetWillMessage(&context,"x",payload,n,0,0) == NO_ERROR);
   assert(context.willMessage.length == n);
   assert(memcmp(context.willMessage.payload,payload,n) == 0);
 }
 assert(mqttSnClientSetWillMessage(&context,"x",payload,sizeof(payload),0,0) == ERROR_INVALID_LENGTH);
 assert(mqttSnClientSetWillMessage(NULL,"x",NULL,0,0,0) == ERROR_INVALID_PARAMETER);
 assert(mqttSnClientSetWillMessage(&context,NULL,NULL,0,0,0) == ERROR_INVALID_PARAMETER);
 assert(mqttSnClientSetWillMessage(&context,"x",NULL,0,0,0) == NO_ERROR);
 assert(mqttSnClientSetWillMessage(&context,"x",NULL,1,0,0) == ERROR_INVALID_PARAMETER);
 for(unsigned first=1;first<=255;first++) for(unsigned second=1;second<=255;second++) {
   char topic[3]={(char)first,(char)second,0};
   assert(mqttSnFormatPublish(&output,flags,0,0,topic,payload,0) == NO_ERROR);
   assert(output.buffer[3] == first && output.buffer[4] == second);
 }
 return 0;
}
'''
results = []
for label in ['before', 'after']:
    c, f = client, formatter
    if label == 'before':
        c = c.replace('if(length > MQTT_SN_CLIENT_MAX_WILL_PAYLOAD_LEN)',
                      'if(osStrlen(message) > MQTT_SN_CLIENT_MAX_WILL_PAYLOAD_LEN)')
        f = f.replace('htons(((uint8_t) topicName[0] << 8) |\n            (uint8_t) topicName[1])',
                      'htons((topicName[0] << 8) | topicName[1])')
    source = out / (label + '.c')
    source.write_text(prefix + header + '\n' + c + '\n' + f + '\n' + main)
    exe = out / label
    command = ['gcc', '-std=c11', '-O1', '-g', '-fsanitize=address,undefined',
               '-fno-sanitize-recover=all', *runner.native_flags('mqtt_sn/mqtt_sn_client.c', ROOT.parent / 'Common', config),
               str(source), str(ROOT.parent / 'Common/cpu_endian.c'), '-o', str(exe)]
    (out / (label + '.compile-command.txt')).write_text(shlex.join(command) + '\n')
    compile_result = subprocess.run(command, cwd=ROOT, capture_output=True, text=True)
    (out / (label + '.compile.log')).write_text(compile_result.stdout + compile_result.stderr)
    if compile_result.returncode:
        raise SystemExit(compile_result.stderr)
    for mode in (['binary', 'overflow', 'shift'] if label == 'before' else ['binary','overflow','shift','all']):
        p = subprocess.run([str(exe), mode], cwd=ROOT, capture_output=True, text=True)
        log = out / (label + '-' + mode + '.log')
        log.write_text(p.stdout + p.stderr)
        results.append({'variant': label, 'mode': mode, 'exit_code': p.returncode,
                        'log': str(log), 'source_sha256': hashlib.sha256(source.read_bytes()).hexdigest()})
        if (label == 'before' and p.returncode == 0) or (label == 'after' and p.returncode != 0):
            raise SystemExit('Unexpected regression result: ' + str(results[-1]))
(out / 'results.json').write_text(json.dumps(results, indent=2) + '\n')
print(json.dumps(results, indent=2))
