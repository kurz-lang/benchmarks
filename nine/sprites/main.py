# 250 half transparent balls of 32 x 32 fly over a picture of 320 x 240, for 80 pictures.
WIDTH, HEIGHT, SIZE = 320, 240, 32
seed = 77


class Sprite:
    def __init__(self, x, y, dx, dy, look):
        self.x = x
        self.y = y
        self.dx = dx
        self.dy = dy
        self.look = look


def next_random(limit):
    global seed
    seed = seed * 16807 % 2147483647
    return seed % limit


# Each point holds how solid it is (0 to 255) in front of its color
def made(color):
    look = []
    for i in range(SIZE * SIZE):
        far = (i % SIZE - 16) ** 2 + (i // SIZE - 16) ** 2
        look.append(255 - far * 3 // 4 << 24 | color if far < 256 else 0)
    return look


def draw(screen, look, left, top):
    for row in range(max(0, -top), min(SIZE, HEIGHT - top)):
        for column in range(max(0, -left), min(SIZE, WIDTH - left)):
            color = look[row * SIZE + column]
            solid = color >> 24
            if solid:
                place = (top + row) * WIDTH + left + column
                old = screen[place]
                red_blue = ((color & 0xFF00FF) * solid + (old & 0xFF00FF) * (256 - solid)) >> 8 & 0xFF00FF
                green = ((color & 0x00FF00) * solid + (old & 0x00FF00) * (256 - solid)) >> 8 & 0x00FF00
                screen[place] = red_blue | green


def main():
    looks = [made(next_random(0x1000000)) for _ in range(6)]
    sprites = [
        Sprite(next_random(WIDTH), next_random(HEIGHT), next_random(7) - 3, next_random(7) - 3, next_random(6))
        for _ in range(250)
    ]
    checksum = 0
    for _ in range(80):
        screen = [i // WIDTH // 2 * 0x000101 for i in range(WIDTH * HEIGHT)]
        for sprite in sprites:
            draw(screen, looks[sprite.look], sprite.x - 16, sprite.y - 16)
            sprite.x += sprite.dx
            sprite.y += sprite.dy
            if not 0 <= sprite.x < WIDTH:
                sprite.dx = -sprite.dx
            if not 0 <= sprite.y < HEIGHT:
                sprite.dy = -sprite.dy
        for pixel in screen[::97]:
            checksum = (checksum * 31 + pixel) % 1000000007
    print("check", checksum)


main()
