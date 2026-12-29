// A chess tournament by the Swiss system: players with equal points meet, and nobody meets the same player twice.
#include <stdbool.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

enum { PLAYERS = 3000, ROUNDS = 40 };

typedef struct {
    int id, rating, points, strength, met_count;
    int met[ROUNDS];
} Player;

static int64_t seed = 42;
static int next(int limit) {
    seed = seed * 16807 % 2147483647;
    return (int)(seed % limit);
}

static void play(Player *a, Player *b) {
    int chance = (a->rating - b->rating + 2000) / 4;
    int result = next(1000);
    if (result < chance - 100) {
        a->points += 2;
    } else if (result < chance + 100) {
        a->points += 1;
        b->points += 1;
    } else {
        b->points += 2;
    }
    a->met[a->met_count++] = b->id;
    b->met[b->met_count++] = a->id;
}

static bool has_met(const Player *a, int id) {
    for (int i = 0; i < a->met_count; i++) {
        if (a->met[i] == id) return true;
    }
    return false;
}

static int by_rating(const void *x, const void *y) {
    const Player *a = *(Player *const *)x, *b = *(Player *const *)y;
    if (a->points != b->points) return b->points - a->points;
    if (a->rating != b->rating) return b->rating - a->rating;
    return a->id - b->id;
}

static int by_strength(const void *x, const void *y) {
    const Player *a = *(Player *const *)x, *b = *(Player *const *)y;
    if (a->points != b->points) return b->points - a->points;
    if (a->strength != b->strength) return b->strength - a->strength;
    return a->id - b->id;
}

int main(void) {
    Player *players = calloc(PLAYERS, sizeof *players);
    Player **order = malloc(PLAYERS * sizeof *order);
    bool *paired = malloc(PLAYERS);
    for (int i = 0; i < PLAYERS; i++) {
        players[i].id = i;
        players[i].rating = 1000 + next(1500);
        order[i] = &players[i];
    }
    for (int round = 0; round < ROUNDS; round++) {
        qsort(order, PLAYERS, sizeof *order, by_rating);
        memset(paired, 0, PLAYERS);
        for (int i = 0; i < PLAYERS; i++) {
            if (paired[i]) continue;
            Player *a = order[i];
            int j = i + 1;
            while (j < PLAYERS && (paired[j] || has_met(a, order[j]->id))) j++;
            if (j == PLAYERS) {
                a->points += 2;
            } else {
                paired[j] = true;
                play(a, order[j]);
            }
        }
    }
    for (int i = 0; i < PLAYERS; i++) {
        for (int j = 0; j < players[i].met_count; j++) players[i].strength += players[players[i].met[j]].points;
    }
    qsort(order, PLAYERS, sizeof *order, by_strength);
    for (int i = 0; i < 8; i++) {
        Player *p = order[i];
        printf("%2d. player %4d  rating %d  points %.1f  strength %.1f\n", i + 1, p->id, p->rating, p->points / 2.0, p->strength / 2.0);
    }
    int64_t sum = 0;
    for (int i = 0; i < PLAYERS; i++) sum += (int64_t)(i + 1) * order[i]->id;
    printf("check %lld\n", (long long)(sum % 1000003));
    free(paired);
    free(order);
    free(players);
}
