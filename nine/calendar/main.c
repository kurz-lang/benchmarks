// Merges the meetings of each person, and finds times when a whole group is free.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

enum { DAYS = 60, PEOPLE = 3000, MEETINGS = 200 };

typedef struct { int start, end; } Time;
typedef struct { Time *times; int count; } Person;

static int64_t seed = 99;
static int next(int limit) {
    seed = seed * 16807 % 2147483647;
    return (int)(seed % limit);
}

static int by_time(const void *x, const void *y) {
    const Time *a = x, *b = y;
    return a->start != b->start ? a->start - b->start : a->end - b->end;
}

// Merges in place, and gives how many are left
static int merge(Time *times, int count) {
    qsort(times, (size_t)count, sizeof *times, by_time);
    int left = 0;
    for (int i = 0; i < count; i++) {
        if (left && times[i].start <= times[left - 1].end) {
            if (times[i].end > times[left - 1].end) times[left - 1].end = times[i].end;
        } else {
            times[left++] = times[i];
        }
    }
    return left;
}

int main(void) {
    Person *people = malloc(PEOPLE * sizeof *people);
    int64_t total = 0, minutes = 0;
    int slots = 0;
    for (int i = 0; i < PEOPLE; i++) {
        Time *times = malloc(MEETINGS * sizeof *times);
        for (int j = 0; j < MEETINGS; j++) {
            times[j].start = next(DAYS * 1440);
            times[j].end = times[j].start + 15 + next(6) * 15;
        }
        people[i] = (Person){times, merge(times, MEETINGS)};
        for (int j = 0; j < people[i].count; j++) total += times[j].end - times[j].start;
    }
    printf("busy minutes %lld\n", (long long)total);

    Time *busy = malloc(5 * MEETINGS * sizeof *busy);
    for (int first = 0; first < PEOPLE; first += 5) {
        int count = 0, i = 0;
        for (int j = first; j < first + 5; j++) {
            memcpy(busy + count, people[j].times, (size_t)people[j].count * sizeof *busy);
            count += people[j].count;
        }
        count = merge(busy, count);
        for (int day = 0; day < DAYS; day++) {
            int free_from = day * 1440 + 540, closing = day * 1440 + 1020;
            while (i < count && busy[i].end <= free_from) i++;
            while (free_from < closing) {
                int until = i < count && busy[i].start < closing ? busy[i].start : closing;
                if (until - free_from >= 30) {
                    slots++;
                    minutes += until - free_from;
                    if (first == 0 && day < 4) {
                        int a = free_from % 1440, b = until % 1440;
                        printf("day %d: %02d:%02d-%02d:%02d\n", day + 1, a / 60, a % 60, b / 60, b % 60);
                    }
                }
                if (i == count || busy[i].start >= closing) break;
                if (busy[i].end > free_from) free_from = busy[i].end;
                i++;
            }
            // the last meeting can go on until the next day
            if (i > 0) i--;
        }
    }
    printf("free %d times, %lld minutes\n", slots, (long long)minutes);
    for (int i = 0; i < PEOPLE; i++) free(people[i].times);
    free(people);
    free(busy);
}
