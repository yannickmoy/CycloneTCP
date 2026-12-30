/* SPDX-License-Identifier: Apache-2.0 */
#include <assert.h>
#include <stdio.h>
#include "repro.c"

int main(void)
{
    uint8_t input[130];
    Connection connection;
    unsigned cases = 0;
    for (unsigned header = 0; header < 256; ++header) {
        if ((header & 31) == 31) continue;
        for (unsigned length = 0; length <= sizeof input; ++length) {
            for (unsigned payload = 0; payload < 128; ++payload) {
                memset(input, 0x5a, sizeof input);
                input[0] = header;
                input[1] = payload;
                memset(&connection, 0x35, sizeof connection);
                int expected = length < 2 || payload > length - 2 ? 239 :
                    header & 32 ? 247 : header & 192 ? 242 :
                    (header & 31) != 12 ? 240 : 0;
                int result = reproduce(&connection, input, length);
                assert(result == expected);
                if (!result && payload <= 32) {
                    assert(memcmp(connection.role, input + 2, payload) == 0);
                    assert(connection.role[payload] == 0);
                    for (unsigned i = payload + 1; i < sizeof connection.role; ++i)
                        assert(connection.role[i] == 0x35);
                } else {
                    for (unsigned i = 0; i < sizeof connection.role; ++i)
                        assert(connection.role[i] == 0x35);
                }
                ++cases;
            }
        }
    }
    assert(reproduce(NULL, NULL, 0) == 239);
    printf("%u cases plus null/zero case passed\n", cases);
    return 0;
}
