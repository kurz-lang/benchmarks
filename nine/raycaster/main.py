# A walk through a maze in 3D: 300 pictures of 320 x 200, drawn into memory.
from math import sqrt

WIDTH, HEIGHT, SIZE = 320, 200, 16
seed = 3


def next_random(limit):
    global seed
    seed = seed * 16807 % 2147483647
    return seed % limit


def made_maze():
    maze = []
    for i in range(SIZE * SIZE):
        if i % SIZE in (0, SIZE - 1) or i // SIZE in (0, SIZE - 1):
            maze.append(1)
        else:
            maze.append(1 + next_random(4) if next_random(100) < 20 else 0)
    for y in range(7, 10):
        for x in range(7, 10):
            maze[y * SIZE + x] = 0
    return maze


def draw(screen, maze, textures, column, x, y, dx, dy):
    side = 1.32 * (column - WIDTH / 2) / WIDTH
    rx = dx - dy * side
    ry = dy + dx * side
    step_x = 1e30 if rx == 0 else abs(1 / rx)
    step_y = 1e30 if ry == 0 else abs(1 / ry)
    map_x = int(x)
    map_y = int(y)
    to_x = (x - map_x) * step_x if rx < 0 else (map_x + 1 - x) * step_x
    to_y = (y - map_y) * step_y if ry < 0 else (map_y + 1 - y) * step_y
    way_x = -1 if rx < 0 else 1
    way_y = -1 if ry < 0 else 1
    kind = 0
    while kind == 0:
        dark = to_y < to_x
        if dark:
            far = to_y
            to_y += step_y
            map_y += way_y
        else:
            far = to_x
            to_x += step_x
            map_x += way_x
        kind = maze[map_y * SIZE + map_x]
    place = x + far * rx if dark else y + far * ry
    texture = textures[kind - 1]
    texture_x = int((place - int(place)) * 64)
    height = int(HEIGHT / max(far, 0.01)) // 2 * 2
    top = max(0, (HEIGHT - height) // 2)
    bottom = min(HEIGHT, (HEIGHT + height) // 2)
    for row in range(top):
        screen[row * WIDTH + column] = 0x303840
    for row in range(top, bottom):
        color = texture[(2 * row - HEIGHT + height) * 64 // (2 * height) * 64 + texture_x]
        screen[row * WIDTH + column] = color >> 1 & 0x7F7F7F if dark else color
    for row in range(bottom, HEIGHT):
        screen[row * WIDTH + column] = 0x605040


def main():
    textures = [
        [(i % 64 ^ i // 64) * 4 * (0x010000 >> kind * 8 | 0x000100) | kind * 24 for i in range(4096)]
        for kind in range(4)
    ]
    maze = made_maze()
    screen = [0] * (WIDTH * HEIGHT)
    x, y, dx, dy = 8.5, 8.5, 1.0, 0.0
    checksum = 0
    for _ in range(300):
        for column in range(WIDTH):
            draw(screen, maze, textures, column, x, y, dx, dy)
        for pixel in screen[::97]:
            checksum = (checksum * 31 + pixel) % 1000000007
        free = maze[int(y + dy * 0.3) * SIZE + int(x + dx * 0.3)] == 0
        if free:
            x += dx * 0.05
            y += dy * 0.05
        turn = 0.02 if free else 0.1
        turned_x = dx - dy * turn
        turned_y = dy + dx * turn
        length = sqrt(turned_x * turned_x + turned_y * turned_y)
        dx = turned_x / length
        dy = turned_y / length
    print(f"at {x:.4f} {y:.4f} check {checksum}")


main()
