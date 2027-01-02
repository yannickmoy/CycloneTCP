@@ contract httpReadStream
requires \valid(connection) && \valid(received) && \valid((char *) data + (0 .. size - 1)) && \object_pointer((char *) data);
requires \initialized(&connection->request.chunkedEncoding) && \initialized(&connection->request.byteCount) && \initialized(&connection->request.lastChunk);
requires \separated(connection, received, (char *) data + (0 .. size - 1));
requires size <= 0x7FFFFFFF;
terminates \true;
@@ loop httpReadStream 0
loop invariant position: 0 <= *received <= size && p == (char_t *) data + *received;
loop assigns error, n, p, *received, ((char *) data)[0 .. size - 1], connection->request.byteCount, connection->request.firstChunk, connection->request.lastChunk;
loop variant size - *received;
