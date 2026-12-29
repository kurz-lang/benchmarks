# Multiplies two matrices of 400 x 400 decimals.
N = 400


def made(factor):
    return [[(row * factor + column * 7) % 10 / 4 for column in range(N)] for row in range(N)]


def times(a, b):
    columns = list(zip(*b))
    return [[sum(x * y for x, y in zip(row, column)) for column in columns] for row in a]


a = made(3)
b = made(5)
c = times(times(a, b), b)
print(f"{c[0][0]:.1f} {c[17][331]:.1f} {c[399][399]:.1f}")
print(f"sum {sum(map(sum, c)):.1f}")
