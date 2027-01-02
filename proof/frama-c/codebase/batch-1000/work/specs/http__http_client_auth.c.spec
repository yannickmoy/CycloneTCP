@@ contract httpClientParseQopParam
requires \valid_read(param) && \valid(authHeader);
requires \valid_read(param->value + (0 .. param->valueLen - 1));
requires \initialized(param->value + (0 .. param->valueLen - 1));
requires param->valueLen < 0x7FFFFFFF;
requires \separated(authHeader, param, param->value + (0 .. param->valueLen - 1));
terminates \true;
@@ loop httpClientParseQopParam 0
loop invariant 0 <= i <= param->valueLen + 1;
loop assigns i, n, *authHeader;
loop variant param->valueLen + 1 - i;
@@ loop httpClientParseQopParam 1
loop invariant i <= param->valueLen && 0 <= n <= param->valueLen - i;
loop assigns n;
loop variant param->valueLen - i - n;
