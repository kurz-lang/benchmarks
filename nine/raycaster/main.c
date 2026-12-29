// A walk through a maze in 3D: 300 pictures of 320 x 200, drawn into memory.
#include <math.h>
#include <stdbool.h>
#include <stdint.h>
#include <stdio.h>

enum { WIDTH = 320, HEIGHT = 200, SIZE = 16 };

static int64_t seed = 3;
static int next(int limit) {
    seed = seed * 16807 % 2147483647;
    return (int)(seed % limit);
}

static uint32_t textures[4][64][64], screen[HEIGHT][WIDTH];
static uint8_t maze[SIZE][SIZE];

static void draw(int column, double x, double y, double dx, double dy) {
    double side = 1.32 * (column - WIDTH / 2) / WIDTH;
    double rx = dx - dy * side, ry = dy + dx * side;
    double step_x = rx == 0 ? 1e30 : fabs(1 / rx), step_y = ry == 0 ? 1e30 : fabs(1 / ry);
    int map_x = (int)x, map_y = (int)y;
    double to_x = rx < 0 ? (x - map_x) * step_x : (map_x + 1 - x) * step_x;
    double to_y = ry < 0 ? (y - map_y) * step_y : (map_y + 1 - y) * step_y;
    int way_x = rx < 0 ? -1 : 1, way_y = ry < 0 ? -1 : 1;
    double far = 0;
    bool dark = false;
    int kind = 0;
    while (kind == 0) {
        dark = to_y < to_x;
        if (dark) {
            far = to_y;
            to_y += step_y;
            map_y += way_y;
        } else {
            far = to_x;
            to_x += step_x;
            map_x += way_x;
        }
        kind = maze[map_y][map_x];
    }
    double place = dark ? x + far * rx : y + far * ry;
    int texture_x = (int)((place - (int)place) * 64);
    int height = (int)(HEIGHT / fmax(far, 0.01)) / 2 * 2;
    int top = height < HEIGHT ? (HEIGHT - height) / 2 : 0;
    int bottom = height < HEIGHT ? (HEIGHT + height) / 2 : HEIGHT;
    for (int row = 0; row < top; row++) screen[row][column] = 0x303840;
    for (int row = top; row < bottom; row++) {
        uint32_t color = textures[kind - 1][(2 * row - HEIGHT + height) * 64 / (2 * height)][texture_x];
        screen[row][column] = dark ? color >> 1 & 0x7F7F7F : color;
    }
    for (int row = bottom; row < HEIGHT; row++) screen[row][column] = 0x605040;
}

int main(void) {
    for (int kind = 0; kind < 4; kind++) {
        for (int i = 0; i < 4096; i++) {
            textures[kind][i / 64][i % 64] = (uint32_t)((i % 64 ^ i / 64) * 4 * (0x010000 >> kind * 8 | 0x000100) | kind * 24);
        }
    }
    for (int i = 0; i < SIZE * SIZE; i++) {
        int x = i % SIZE, y = i / SIZE;
        bool edge = x == 0 || x == SIZE - 1 || y == 0 || y == SIZE - 1;
        maze[y][x] = (uint8_t)(edge ? 1 : next(100) < 20 ? 1 + next(4) : 0);
    }
    for (int y = 7; y < 10; y++) {
        for (int x = 7; x < 10; x++) maze[y][x] = 0;
    }
    double x = 8.5, y = 8.5, dx = 1, dy = 0;
    int64_t sum = 0;
    for (int picture = 0; picture < 300; picture++) {
        for (int column = 0; column < WIDTH; column++) draw(column, x, y, dx, dy);
        for (int i = 0; i < WIDTH * HEIGHT; i += 97) sum = (sum * 31 + screen[i / WIDTH][i % WIDTH]) % 1000000007;
        bool free = maze[(int)(y + dy * 0.3)][(int)(x + dx * 0.3)] == 0;
        if (free) {
            x += dx * 0.05;
            y += dy * 0.05;
        }
        double turn = free ? 0.02 : 0.1;
        double turned_x = dx - dy * turn, turned_y = dy + dx * turn;
        double length = sqrt(turned_x * turned_x + turned_y * turned_y);
        dx = turned_x / length;
        dy = turned_y / length;
    }
    printf("at %.4f %.4f check %lld\n", x, y, (long long)sum);
}
