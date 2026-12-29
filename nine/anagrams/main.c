// Words with the same letters belong together.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

enum { TRIES = 200000, SLOTS = 1 << 19 };

typedef struct {
    char key[8];
    char (*words)[8];
    int count, room;
} Group;

static int64_t seed = 7;
static int next(int limit) {
    seed = seed * 16807 % 2147483647;
    return (int)(seed % limit);
}

static uint32_t hash(const char *text) {
    uint32_t h = 2166136261u;
    for (; *text; text++) h = (h ^ (unsigned char)*text) * 16777619u;
    return h;
}

static int by_letter(const void *a, const void *b) { return *(const char *)a - *(const char *)b; }
static int by_word(const void *a, const void *b) { return strcmp(a, b); }
static int by_size(const void *x, const void *y) {
    const Group *a = *(Group *const *)x, *b = *(Group *const *)y;
    return a->count != b->count ? b->count - a->count : strcmp(a->key, b->key);
}

int main(void) {
    static char seen[SLOTS][8];
    static int slots[SLOTS];
    Group *groups = NULL;
    int word_count = 0, group_count = 0, group_room = 0;
    for (int i = 0; i < TRIES; i++) {
        char word[8] = {0}, key[8];
        int length = 3 + next(4);
        for (int j = 0; j < length; j++) word[j] = "aeinorst"[next(8)];
        uint32_t place = hash(word) % SLOTS;
        while (seen[place][0] && strcmp(seen[place], word)) place = (place + 1) % SLOTS;
        if (seen[place][0]) continue;
        memcpy(seen[place], word, 8);
        word_count++;
        memcpy(key, word, 8);
        qsort(key, (size_t)length, 1, by_letter);
        place = hash(key) % SLOTS;
        while (slots[place] && strcmp(groups[slots[place] - 1].key, key)) place = (place + 1) % SLOTS;
        if (!slots[place]) {
            if (group_count == group_room) {
                group_room = group_room ? group_room * 2 : 256;
                groups = realloc(groups, (size_t)group_room * sizeof *groups);
            }
            Group new = {0};
            memcpy(new.key, key, 8);
            groups[group_count++] = new;
            slots[place] = group_count;
        }
        Group *group = &groups[slots[place] - 1];
        if (group->count == group->room) {
            group->room = group->room ? group->room * 2 : 4;
            group->words = realloc(group->words, (size_t)group->room * 8);
        }
        memcpy(group->words[group->count++], word, 8);
    }
    Group **found = malloc((size_t)group_count * sizeof *found);
    int found_count = 0;
    for (int i = 0; i < group_count; i++) {
        if (groups[i].count > 1) found[found_count++] = &groups[i];
    }
    printf("%d words, %d groups, %d with more than one word\n", word_count, group_count, found_count);
    qsort(found, (size_t)found_count, sizeof *found, by_size);
    for (int i = 0; i < 10; i++) {
        Group *group = found[i];
        qsort(group->words, (size_t)group->count, 8, by_word);
        printf("%s %d", group->key, group->count);
        for (int j = 0; j < 4 && j < group->count; j++) printf(" %s", group->words[j]);
        printf("\n");
    }
    for (int i = 0; i < group_count; i++) free(groups[i].words);
    free(groups);
    free(found);
}
