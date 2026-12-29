# Merges the meetings of each person, and finds times when a whole group is free.
seed = 99
DAYS = 60


def next_random(limit):
    global seed
    seed = seed * 16807 % 2147483647
    return seed % limit


def merged(times):
    result = []
    for start, end in sorted(times):
        if result and start <= result[-1][1]:
            result[-1] = (result[-1][0], max(result[-1][1], end))
        else:
            result.append((start, end))
    return result


def clock(minute):
    return f"{minute // 60:02}:{minute % 60:02}"


def main():
    people = []
    for _ in range(3000):
        times = []
        for _ in range(200):
            start = next_random(DAYS * 1440)
            times.append((start, start + 15 + next_random(6) * 15))
        people.append(merged(times))
    print("busy minutes", sum(end - start for person in people for start, end in person))

    slots = minutes = 0
    for first in range(0, len(people), 5):
        busy = merged([time for person in people[first:first + 5] for time in person])
        i = 0
        for day in range(DAYS):
            free_from = day * 1440 + 540
            closing = day * 1440 + 1020
            while i < len(busy) and busy[i][1] <= free_from:
                i += 1
            while free_from < closing:
                until = min(busy[i][0], closing) if i < len(busy) else closing
                if until - free_from >= 30:
                    slots += 1
                    minutes += until - free_from
                    if first == 0 and day < 4:
                        print(f"day {day + 1}: {clock(free_from % 1440)}-{clock(until % 1440)}")
                if i == len(busy) or busy[i][0] >= closing:
                    break
                free_from = max(free_from, busy[i][1])
                i += 1
            # the last meeting can go on until the next day
            if i > 0:
                i -= 1
    print("free", slots, "times,", minutes, "minutes")


main()
