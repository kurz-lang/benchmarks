# Words with the same letters belong together.
seed = 7
LETTERS = "aeinorst"


def next_random(limit):
    global seed
    seed = seed * 16807 % 2147483647
    return seed % limit


def word():
    return "".join(LETTERS[next_random(8)] for _ in range(3 + next_random(4)))


words = list(dict.fromkeys(word() for _ in range(200000)))
groups = {}
for each in words:
    groups.setdefault("".join(sorted(each)), []).append(each)

found = [key for key in groups if len(groups[key]) > 1]
print(len(words), "words,", len(groups), "groups,", len(found), "with more than one word")
for key in sorted(found, key=lambda k: (-len(groups[k]), k))[:10]:
    members = sorted(groups[key])
    print(key, len(members), " ".join(members[:4]))
