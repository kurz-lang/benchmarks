# A chess tournament by the Swiss system: players with equal points meet, and nobody meets the same player twice.
class Player:
    def __init__(self, id, rating):
        self.id = id
        self.rating = rating
        self.points = 0
        self.met = []
        self.strength = 0


seed = 42


def next_random(limit):
    global seed
    seed = seed * 16807 % 2147483647
    return seed % limit


def play(a, b):
    chance = (a.rating - b.rating + 2000) // 4
    result = next_random(1000)
    if result < chance - 100:
        a.points += 2
    elif result < chance + 100:
        a.points += 1
        b.points += 1
    else:
        b.points += 2
    a.met.append(b.id)
    b.met.append(a.id)


def main():
    players = [Player(i, 1000 + next_random(1500)) for i in range(3000)]
    for _ in range(40):
        order = sorted(players, key=lambda p: (-p.points, -p.rating, p.id))
        paired = [False] * len(players)
        for i, a in enumerate(order):
            if paired[i]:
                continue
            j = i + 1
            while j < len(order) and (paired[j] or order[j].id in a.met):
                j += 1
            if j == len(order):
                a.points += 2
            else:
                paired[j] = True
                play(a, order[j])
    for player in players:
        player.strength = sum(players[i].points for i in player.met)
    table = sorted(players, key=lambda p: (-p.points, -p.strength, p.id))
    for i, p in enumerate(table[:8]):
        print(f"{i + 1:>2}. player {p.id:>4}  rating {p.rating}  points {p.points / 2:.1f}  strength {p.strength / 2:.1f}")
    print("check", sum((i + 1) * p.id for i, p in enumerate(table)) % 1000003)


main()
