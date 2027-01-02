@@ contract ssiSearchTag
requires \valid_read(s + (0 .. sLen - 1)) && \valid_read(tag + (0 .. tagLen - 1)) && \valid(pos);
requires 0 < tagLen <= 16 && sLen <= 0x7FFFFFFF;
requires \separated(pos, s + (0 .. sLen - 1), tag + (0 .. tagLen - 1));
terminates \true;
assigns *pos;
ensures found: \result == NO_ERROR ==> *pos + tagLen <= sLen;
ensures partial: \result == ERROR_PARTIAL_MATCH ==> *pos <= sLen;
exits \false;
@@ loop ssiSearchTag 0
loop invariant 0 <= i <= sLen + 1;
loop assigns i, j, *pos;
loop variant sLen + 1 - i;
@@ loop ssiSearchTag 1
loop invariant 0 <= j <= tagLen && i + j <= sLen;
loop assigns j;
loop variant tagLen - j;
@@ loop ssiExecuteScript 0
loop invariant inside: pos <= HTTP_SERVER_BUFFER_SIZE && length <= HTTP_SERVER_BUFFER_SIZE && pos + length <= HTTP_SERVER_BUFFER_SIZE;
loop invariant refill: more ==> pos == 0;
loop invariant \valid(buffer + (0 .. HTTP_SERVER_BUFFER_SIZE - 1));
loop assigns more, n, pos, length, error, buffer[0 .. HTTP_SERVER_BUFFER_SIZE - 1], *connection;
@@ model ssiExecuteScript Typed+Cast
