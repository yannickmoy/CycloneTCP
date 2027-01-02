@@ contract pppDumpPacket
requires header: length >= 4 ==> \valid_read((uint8_t *)packet + (0 .. 3)) && \initialized((uint8_t *)packet + (0 .. 3));
requires body: 4 <= length && 4 <= be16(packet->length) <= length ==> \valid_read((uint8_t *)packet + (0 .. be16(packet->length) - 1)) && \initialized((uint8_t *)packet + (0 .. be16(packet->length) - 1));
terminates \true; exits \false; assigns \nothing;
@@ contract lcpDumpPacket
requires header: length >= 4 ==> \valid_read((uint8_t *)packet + (0 .. 3)) && \initialized((uint8_t *)packet + (0 .. 3));
requires body: 4 <= length && 4 <= be16(packet->length) <= length ==> \valid_read((uint8_t *)packet + (0 .. be16(packet->length) - 1)) && \initialized((uint8_t *)packet + (0 .. be16(packet->length) - 1));
terminates \true; exits \false; assigns \nothing;
@@ contract ncpDumpPacket
requires header: length >= 4 ==> \valid_read((uint8_t *)packet + (0 .. 3)) && \initialized((uint8_t *)packet + (0 .. 3));
requires body: 4 <= length && 4 <= be16(packet->length) <= length ==> \valid_read((uint8_t *)packet + (0 .. be16(packet->length) - 1)) && \initialized((uint8_t *)packet + (0 .. be16(packet->length) - 1));
terminates \true; exits \false; assigns \nothing;
@@ contract papDumpPacket
requires header: length >= 4 ==> \valid_read((uint8_t *)packet + (0 .. 3)) && \initialized((uint8_t *)packet + (0 .. 3));
requires body: 4 <= length && 4 <= be16(packet->length) <= length ==> \valid_read((uint8_t *)packet + (0 .. be16(packet->length) - 1)) && \initialized((uint8_t *)packet + (0 .. be16(packet->length) - 1));
terminates \true; exits \false; assigns \nothing;
@@ contract chapDumpPacket
requires header: length >= 4 ==> \valid_read((uint8_t *)packet + (0 .. 3)) && \initialized((uint8_t *)packet + (0 .. 3));
requires body: 4 <= length && 4 <= be16(packet->length) <= length ==> \valid_read((uint8_t *)packet + (0 .. be16(packet->length) - 1)) && \initialized((uint8_t *)packet + (0 .. be16(packet->length) - 1));
terminates \true; exits \false; assigns \nothing;
@@ contract lcpDumpOptions
requires length > 0 ==> \valid_read((uint8_t *)option + (0 .. length - 1)) && \initialized((uint8_t *)option + (0 .. length - 1));
terminates \true; exits \false; assigns \nothing;
@@ loop lcpDumpOptions 0
loop invariant 0 <= length <= \at(length, Pre) && (uint8_t *)option == (uint8_t *)\at(option, Pre) + \at(length, Pre) - length;
loop invariant length > 0 ==> \valid_read((uint8_t *)option + (0 .. length - 1)) && \initialized((uint8_t *)option + (0 .. length - 1));
loop assigns length, option, value;
loop variant length;
@@ contract ipcpDumpOptions
requires length > 0 ==> \valid_read((uint8_t *)option + (0 .. length - 1)) && \initialized((uint8_t *)option + (0 .. length - 1));
terminates \true; exits \false; assigns \nothing;
@@ loop ipcpDumpOptions 0
loop invariant 0 <= length <= \at(length, Pre) && (uint8_t *)option == (uint8_t *)\at(option, Pre) + \at(length, Pre) - length;
loop invariant length > 0 ==> \valid_read((uint8_t *)option + (0 .. length - 1)) && \initialized((uint8_t *)option + (0 .. length - 1));
loop assigns length, option, ipAddr;
loop variant length;
@@ contract ipv6cpDumpOptions
requires length > 0 ==> \valid_read((uint8_t *)option + (0 .. length - 1)) && \initialized((uint8_t *)option + (0 .. length - 1));
terminates \true; exits \false; assigns \nothing;
@@ loop ipv6cpDumpOptions 0
loop invariant 0 <= length <= \at(length, Pre) && (uint8_t *)option == (uint8_t *)\at(option, Pre) + \at(length, Pre) - length;
loop invariant length > 0 ==> \valid_read((uint8_t *)option + (0 .. length - 1)) && \initialized((uint8_t *)option + (0 .. length - 1));
loop assigns length, option;
loop variant length;
@@ before lcpDumpOptions "if(option->length < sizeof(PppOption))"
assert bridge_type: &option->type == (uint8_t *)option + 0 && \initialized((uint8_t *)option + 0);
@@ before lcpDumpOptions "if(option->length < sizeof(PppOption))"
assert bridge_length: &option->length == (uint8_t *)option + 1 && \initialized((uint8_t *)option + 1);
@@ before lcpDumpOptions "TRACE_DEBUG_ARRAY("
assert bridge_valid: &option->data[0] == (uint8_t *)option + 2 && (option->length > 2 ==> \valid_read((uint8_t *)option + (2 .. option->length - 1)));
@@ before lcpDumpOptions "TRACE_DEBUG_ARRAY("
assert bridge_init: \forall integer i; 0 <= i < option->length - 2 ==> \initialized((uint8_t *)option + (i + 2));
@@ before lcpDumpOptions "TRACE_DEBUG_ARRAY("
assert bridge_addr: \forall integer i; &option->data[i] == (uint8_t *)option + (i + 2);
@@ before lcpDumpOptions "TRACE_DEBUG_ARRAY("
assert bridge_data: \forall integer i; 0 <= i < option->length - 2 ==> \initialized(&option->data[i]);
@@ before ipcpDumpOptions "if(option->length < sizeof(PppOption))"
assert bridge_type: &option->type == (uint8_t *)option + 0 && \initialized((uint8_t *)option + 0);
@@ before ipcpDumpOptions "if(option->length < sizeof(PppOption))"
assert bridge_length: &option->length == (uint8_t *)option + 1 && \initialized((uint8_t *)option + 1);
@@ before ipcpDumpOptions "TRACE_DEBUG_ARRAY("
assert bridge_valid: &option->data[0] == (uint8_t *)option + 2 && (option->length > 2 ==> \valid_read((uint8_t *)option + (2 .. option->length - 1)));
@@ before ipcpDumpOptions "TRACE_DEBUG_ARRAY("
assert bridge_init: \forall integer i; 0 <= i < option->length - 2 ==> \initialized((uint8_t *)option + (i + 2));
@@ before ipcpDumpOptions "TRACE_DEBUG_ARRAY("
assert bridge_addr: \forall integer i; &option->data[i] == (uint8_t *)option + (i + 2);
@@ before ipcpDumpOptions "TRACE_DEBUG_ARRAY("
assert bridge_data: \forall integer i; 0 <= i < option->length - 2 ==> \initialized(&option->data[i]);
@@ before ipv6cpDumpOptions "if(option->length < sizeof(PppOption))"
assert bridge_type: &option->type == (uint8_t *)option + 0 && \initialized((uint8_t *)option + 0);
@@ before ipv6cpDumpOptions "if(option->length < sizeof(PppOption))"
assert bridge_length: &option->length == (uint8_t *)option + 1 && \initialized((uint8_t *)option + 1);
@@ before ipv6cpDumpOptions "TRACE_DEBUG_ARRAY("
assert bridge_valid: &option->data[0] == (uint8_t *)option + 2 && (option->length > 2 ==> \valid_read((uint8_t *)option + (2 .. option->length - 1)));
@@ before ipv6cpDumpOptions "TRACE_DEBUG_ARRAY("
assert bridge_init: \forall integer i; 0 <= i < option->length - 2 ==> \initialized((uint8_t *)option + (i + 2));
@@ before ipv6cpDumpOptions "TRACE_DEBUG_ARRAY("
assert bridge_addr: \forall integer i; &option->data[i] == (uint8_t *)option + (i + 2);
@@ before ipv6cpDumpOptions "TRACE_DEBUG_ARRAY("
assert bridge_data: \forall integer i; 0 <= i < option->length - 2 ==> \initialized(&option->data[i]);
