// Packs 2 MB with LZ77: a part that was there before becomes its distance and length. Then unpacks it.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

enum { SIZE = 2000000 };

static int64_t seed = 11;
static int next(int limit) {
    seed = seed * 16807 % 2147483647;
    return (int)(seed % limit);
}

static uint8_t *made(void) {
    static uint8_t words[500][16];
    int lengths[500];
    for (int i = 0; i < 500; i++) {
        lengths[i] = 2 + next(8);
        for (int j = 0; j < lengths[i]; j++) words[i][j] = (uint8_t)(97 + next(26));
    }
    uint8_t *data = malloc(SIZE + 16);
    for (int size = 0; size < SIZE;) {
        int word = next(500);
        memcpy(data + size, words[word], (size_t)lengths[word]);
        size += lengths[word];
        data[size++] = 32;
    }
    return data;
}

static uint32_t place_of(const uint8_t *p) {
    return ((uint32_t)(p[0] | p[1] << 8 | p[2] << 16) * 506832829u) >> 17;
}

// A bit in front of each group of 8 parts tells whether it is a byte, or two bytes of distance and one of length.
static int pack(const uint8_t *data, int size, uint8_t *out) {
    int32_t *last = calloc(32768, sizeof *last); // the position + 1
    uint8_t *flags = out;
    int used = 0, parts = 0, i = 0;
    while (i < size) {
        if (parts % 8 == 0) {
            flags = out + used++;
            *flags = 0;
        }
        const uint8_t *here = data + i;
        int length = 0, distance = 0;
        if (i + 3 <= size) {
            uint32_t place = place_of(here);
            distance = i + 1 - last[place];
            if (last[place] && distance < 65536) {
                const uint8_t *before = here - distance;
                int most = size - i < 255 ? size - i : 255;
                while (length < most && before[length] == here[length]) length++;
            }
            last[place] = i + 1;
        }
        if (length >= 4) {
            *flags |= (uint8_t)(1 << parts % 8);
            uint16_t small = (uint16_t)distance;
            memcpy(out + used, &small, 2);
            out[used + 2] = (uint8_t)length;
            used += 3;
            i += length;
        } else {
            out[used++] = *here;
            i++;
        }
        parts++;
    }
    free(last);
    return used;
}

static int unpack(const uint8_t *packed, int size, uint8_t *out) {
    int used = 0, i = 0;
    while (i < size) {
        int flags = packed[i++];
        for (int bit = 0; bit < 8 && i < size; bit++) {
            if (flags >> bit & 1) {
                uint16_t distance;
                memcpy(&distance, packed + i, 2);
                for (int end = used + packed[i + 2]; used < end; used++) out[used] = out[used - distance];
                i += 3;
            } else {
                out[used++] = packed[i++];
            }
        }
    }
    return used;
}

int main(void) {
    uint8_t *data = made(), *packed = malloc(SIZE * 9 / 8 + 16), *back = malloc(SIZE);
    int size = 0;
    for (int round = 0; round < 5; round++) {
        size = pack(data, SIZE, packed);
        if (unpack(packed, size, back) != SIZE) return 1;
    }
    int64_t sum = 0;
    for (int i = 0; i < size; i++) sum = (sum * 31 + packed[i]) % 1000000007;
    printf("%d bytes became %d check %lld %s\n", SIZE, size, (long long)sum, memcmp(back, data, SIZE) ? "false" : "true");
    free(data);
    free(packed);
    free(back);
}
