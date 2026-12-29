// 250 half transparent balls of 32 x 32 fly over a picture of 320 x 240, for 80 pictures.
#include <stdint.h>
#include <stdio.h>

enum { WIDTH = 320, HEIGHT = 240, SIZE = 32, SPRITES = 250 };

typedef struct { int x, y, dx, dy, look; } Sprite;

static int64_t seed = 77;
static int next(int limit) {
    seed = seed * 16807 % 2147483647;
    return (int)(seed % limit);
}

static uint32_t looks[6][SIZE][SIZE], screen[HEIGHT][WIDTH];
static Sprite sprites[SPRITES];

static void draw(const Sprite *sprite) {
    int left = sprite->x - 16, top = sprite->y - 16;
    int first = left < 0 ? -left : 0, last = WIDTH - left < SIZE ? WIDTH - left : SIZE;
    int end = HEIGHT - top < SIZE ? HEIGHT - top : SIZE;
    for (int row = top < 0 ? -top : 0; row < end; row++) {
        const uint32_t *look = looks[sprite->look][row];
        for (int column = first; column < last; column++) {
            uint32_t color = look[column], solid = color >> 24;
            if (solid) {
                uint32_t *place = &screen[top + row][left + column], old = *place;
                uint32_t red_blue = ((color & 0xFF00FF) * solid + (old & 0xFF00FF) * (256 - solid)) >> 8 & 0xFF00FF;
                uint32_t green = ((color & 0x00FF00) * solid + (old & 0x00FF00) * (256 - solid)) >> 8 & 0x00FF00;
                *place = red_blue | green;
            }
        }
    }
}

int main(void) {
    // Each point holds how solid it is (0 to 255) in front of its color
    for (int look = 0; look < 6; look++) {
        uint32_t color = (uint32_t)next(0x1000000);
        for (int i = 0; i < SIZE * SIZE; i++) {
            int x = i % SIZE - 16, y = i / SIZE - 16, far = x * x + y * y;
            looks[look][i / SIZE][i % SIZE] = far < 256 ? (uint32_t)(255 - far * 3 / 4) << 24 | color : 0;
        }
    }
    for (int i = 0; i < SPRITES; i++) {
        Sprite *sprite = &sprites[i];
        sprite->x = next(WIDTH);
        sprite->y = next(HEIGHT);
        sprite->dx = next(7) - 3;
        sprite->dy = next(7) - 3;
        sprite->look = next(6);
    }
    int64_t sum = 0;
    for (int picture = 0; picture < 80; picture++) {
        for (int y = 0; y < HEIGHT; y++) {
            for (int x = 0; x < WIDTH; x++) screen[y][x] = (uint32_t)(y / 2 * 0x000101);
        }
        for (int i = 0; i < SPRITES; i++) {
            Sprite *sprite = &sprites[i];
            draw(sprite);
            sprite->x += sprite->dx;
            sprite->y += sprite->dy;
            if (sprite->x < 0 || sprite->x >= WIDTH) sprite->dx = -sprite->dx;
            if (sprite->y < 0 || sprite->y >= HEIGHT) sprite->dy = -sprite->dy;
        }
        for (int i = 0; i < WIDTH * HEIGHT; i += 97) sum = (sum * 31 + screen[i / WIDTH][i % WIDTH]) % 1000000007;
    }
    printf("check %lld\n", (long long)sum);
}
